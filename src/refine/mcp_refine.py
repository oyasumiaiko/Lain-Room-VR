"""在真实 Blender MCP 的隔离会话中执行精修。命令不会连接用户正在编辑的场景。"""
from pathlib import Path
import os,sys,json,asyncio,subprocess,uuid,datetime
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
LOG=ROOT/'checks'/'refined';LOG.mkdir(parents=True,exist_ok=True)
B=os.environ.get('LAIN_BLENDER',r'C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe')
M=Path.home()/'.local/bin/mcp-for-blender.exe'
os.environ.update(DISABLE_TELEMETRY='true',PYTHONUTF8='1')
async def run(action):
    assert action in {'probe','candidate','final','polish'}
    token=LOG/(uuid.uuid4().hex+'.port')
    with (LOG/('blender_'+action+'.log')).open('w',encoding='utf-8') as log,(LOG/('server_'+action+'.log')).open('w',encoding='utf-8') as err:
        p=subprocess.Popen([B,'--factory-startup','-b','--disable-autoexec','-t','16','--python-exit-code','2','--python',str(ROOT/'src/mcp_headless.py'),'--',str(token)],cwd=ROOT,stdout=log,stderr=log)
        try:
            for i in range(300):
                if token.exists() and token.stat().st_size:break
                if p.poll() is not None:raise RuntimeError('See '+log.name)
                await asyncio.sleep(.2)
            port=int(token.read_text())
            if port==9876:raise RuntimeError('拒绝连接正在编辑的 Blender 端口')
            print('Blender MCP',port,'pid',p.pid,flush=True)
            params=StdioServerParameters(command=str(M),args=['--host','127.0.0.1','--port',str(port)],env=os.environ.copy())
            async with stdio_client(params,errlog=err) as (reader,writer):
                async with ClientSession(reader,writer) as session:
                    init=await session.initialize()
                    tools=[t.name for t in (await session.list_tools()).tools]
                    print(init.serverInfo,tools[:8],flush=True)
                    assert 'execute_blender_code' in tools
                    code="import os,sys,bpy; from pathlib import Path; assert bpy.app.background and os.getpid()=="+str(p.pid)+" and not bpy.data.filepath; print('Verified isolated Blender',bpy.app.version_string,os.getpid()); ROOT=Path("+repr(str(ROOT))+"); sys.path.insert(0,str(ROOT/'src/refine')); import common\n"
                    if action=='polish':
                        assert len(sys.argv)==3 and len(sys.argv[2])==64
                        code+="import build_refined; build_refined.last_edit("+repr(sys.argv[2].upper())+")"
                    elif action!='probe':
                        code+="import build_refined; out=common.AUDITS/'candidate.blend' if "+repr(action)+"=='candidate' else common.FINAL; build_refined.execute(out)"
                    else:
                        code+="print('Verified input',common.BASE,common.base_hash()); assert common.base_hash()==common.SHA256"
                    result=await session.call_tool('execute_blender_code',{'code':code},read_timeout_seconds=datetime.timedelta(minutes=8))
                    txt='\n'.join(c.text for c in result.content if getattr(c,'type','')=='text')
                    (LOG/('result_'+action+'.txt')).write_text(txt,encoding='utf-8')
                    print(txt[-10000:],flush=True)
                    assert not result.isError and 'Verified isolated Blender' in txt and (action=='probe' or 'REFINEMENT COMPLETE' in txt), 'MCP scene stage failed; see '+log.name
        finally:
            if p.poll() is None:
                token.with_suffix('.stop').touch()
            p.wait(timeout=60)
            assert p.returncode==0,p.returncode
if __name__=='__main__':asyncio.run(run(sys.argv[1]))
