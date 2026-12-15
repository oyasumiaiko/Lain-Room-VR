"""让当前已配置的 mcp-for-blender 连接新的后台 Blender 会话。"""
from pathlib import Path
import os,sys,subprocess,asyncio,uuid,datetime
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
CHECKS=ROOT/'checks'/'studies';CHECKS.mkdir(exist_ok=True,parents=True)
METHOD=sys.argv[1] if len(sys.argv)>1 else 'probe'
assert METHOD in ('probe','candidate','final')
BLENDER=os.environ.get('LAIN_BLENDER',r'C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe')
MCP=Path.home()/'.local/bin/mcp-for-blender.exe'
os.environ.update(DISABLE_TELEMETRY='true',PYTHONUTF8='1')
async def main():
    token=CHECKS/(uuid.uuid4().hex+'.port')
    with (CHECKS/(METHOD+'-blender.log')).open('w',encoding='utf-8') as lg,(CHECKS/(METHOD+'-mcp.log')).open('w',encoding='utf-8') as er:
        p=subprocess.Popen([BLENDER,'-b','--factory-startup','--disable-autoexec','-t','16','--python-exit-code','2','-P',str(ROOT/'src/mcp_headless.py'),'--',str(token)],cwd=ROOT,stdout=lg,stderr=lg)
        try:
            for _ in range(400):
                if token.exists() and token.stat().st_size:break
                if p.poll() is not None:raise RuntimeError('Blender exited; see '+lg.name)
                await asyncio.sleep(.2)
            port=int(token.read_text())
            assert p.poll() is None and port!=9876
            print('Study Blender MCP',p.pid,'port',port,flush=True)
            params=StdioServerParameters(command=str(MCP),args=['--host','127.0.0.1','--port',str(port)],env=os.environ.copy())
            async with stdio_client(params,errlog=er) as (inp,out):
                async with ClientSession(inp,out) as session:
                    meta=await session.initialize()
                    names={t.name for t in (await session.list_tools()).tools}
                    assert 'execute_blender_code' in names,names
                    print(meta.serverInfo,'authenticated server method verified',flush=True)
                    code="import bpy,sys,os; from pathlib import Path; assert bpy.app.background and os.getpid()=="+str(p.pid)+" and not bpy.data.filepath; print('Verified isolated Blender',bpy.app.version_string,os.getpid()); ROOT=Path("+repr(str(ROOT))+"); sys.path.insert(0,str(ROOT/'src/studies')); import roomstudy\n"
                    if METHOD!='probe':
                        o=CHECKS/'candidate.blend' if METHOD=='candidate' else ROOT/'Lain Room - Scene Studies.blend'
                        code+="import assemble_studies; assemble_studies.run(Path("+repr(str(o))+"))"
                    else: code+="assert (roomstudy.hashfile(roomstudy.REFINED),roomstudy.hashfile(roomstudy.BASE_VERSION))==(roomstudy.REFINED_SHA,roomstudy.BASE_SHA); print('Two prior scenes match verified snapshots')"
                    ans=await session.call_tool('execute_blender_code',{'code':code},read_timeout_seconds=datetime.timedelta(minutes=7))
                    t='\n'.join(i.text for i in ans.content if getattr(i,'type','')=='text')
                    (CHECKS/(METHOD+'-mcp-result.txt')).write_text(t,encoding='utf-8')
                    print(t[-16000:],flush=True)
                    assert not ans.isError and 'Verified isolated Blender' in t and (METHOD=='probe' or 'SCENE STUDIES COMPLETE' in t)
        finally:
            if p.poll() is None:token.with_suffix('.stop').touch()
            p.wait(timeout=60)
            assert p.returncode==0,p.returncode
if __name__=='__main__':asyncio.run(main())
