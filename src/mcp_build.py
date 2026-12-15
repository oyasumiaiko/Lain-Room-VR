"""Invoke an isolated stock MCP server and Blender add-on to build an editable scene."""
from pathlib import Path
import os,sys,json,asyncio,subprocess,uuid,time,datetime
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
LOG=ROOT/'checks';LOG.mkdir(exist_ok=True)
os.environ['DISABLE_TELEMETRY']='true'
B=os.environ.get('LAIN_BLENDER',r'C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe')
M=Path.home()/'.local/bin/mcp-for-blender.exe'
os.environ['PYTHONUTF8']='1'
async def run(action):
    token=LOG/(uuid.uuid4().hex+'.port')
    with open(LOG/('blender_'+action+'.log'),'w',encoding='utf-8') as log,open(LOG/('server_'+action+'.log'),'w',encoding='utf-8') as err:
        p=subprocess.Popen([B,'--factory-startup','-b','-t','16','--python-exit-code','2','--python',str(ROOT/'src/mcp_headless.py'),'--',str(token)],stdout=log,stderr=log)
        try:
            for i in range(300):
                if token.exists() and token.stat().st_size:break
                if p.poll()!=None:raise RuntimeError('See checks/blender_'+action+'.log')
                await asyncio.sleep(.2)
            port=int(token.read_text())
            print('Blender MCP',port, 'pid', p.pid,flush=True)
            params=StdioServerParameters(command=str(M),args=['--host','127.0.0.1','--port',str(port)],env={**os.environ,'DISABLE_TELEMETRY':'true'})
            async with stdio_client(params,errlog=err) as (reader,writer):
                async with ClientSession(reader,writer) as session:
                    init=await session.initialize()
                    tools=[t.name for t in (await session.list_tools()).tools]
                    print(init.serverInfo,tools[:8],flush=True)
                    assert 'execute_blender_code' in tools
                    code="import os,bpy,sys; from pathlib import Path; ROOT=Path("+repr(str(ROOT))+"); os.chdir(ROOT); sys.path.insert(0,str(ROOT/'src')); assert bpy.app.background and os.getpid()=="+str(p.pid)+" and not bpy.data.filepath; print('Verified isolated Blender',bpy.app.version_string,os.getpid())\n"
                    if action=='probe':code+="print('Camera',bpy.context.scene.camera);print('xr',bpy.app.build_options.xr_openxr);print('EEVEE', [s for s in dir(bpy.context.scene.eevee) if 'ray' in s]);print([z for z in dir(bpy.context.window_manager) if 'xr' in z]);print('addons',bpy.utils.script_paths(subdir='addons'))\n"
                    else:
                        assert action=='build', 'Use probe or build'
                        code+="exec(compile((ROOT/'src/"+action+".py').read_text(encoding='utf-8'),str(ROOT/'src/"+action+".py'),'exec'),globals())"
                    out=await session.call_tool('execute_blender_code',{'code':code},read_timeout_seconds=datetime.timedelta(minutes=6))
                    txt='\n'.join(t.text for t in out.content if hasattr(t,'text'))
                    (LOG/('result_'+action+'.txt')).write_text(txt,encoding='utf-8')
                    print(txt[-5000:],flush=True)
                    if out.isError or 'Verified isolated Blender' not in txt or (action=='build' and 'BUILD COMPLETE' not in txt):raise ValueError('MCP execution failure')
                    if action=='probe':
                        obs=await session.call_tool('get_scene_info',{})
                        print(str(obs.content[0])[:750],flush=True)
        finally:
            if p.poll() is None:token.with_suffix('.stop').touch()
            p.wait(timeout=180)
            assert p.returncode==0,p.returncode
if __name__=='__main__':asyncio.run(run(sys.argv[1] if len(sys.argv)>1 else 'probe'))
