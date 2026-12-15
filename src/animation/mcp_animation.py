"""经原本配置的 mcp-for-blender 调用；端口隔离，关闭用户启动配置。"""
from pathlib import Path
import os,sys,asyncio,subprocess,uuid,datetime
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
CHECKS=ROOT/'checks'/'animation'
CHECKS.mkdir(exist_ok=True,parents=True)
MODE=sys.argv[1] if len(sys.argv)>=2 else 'sketch'
assert MODE in ('sketch','candidate','final','probe')
BLENDER=os.environ.get('LAIN_BLENDER',r'C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe')
SERVER=Path.home()/'.local/bin/mcp-for-blender.exe'
os.environ.update(DISABLE_TELEMETRY='true',PYTHONUTF8='1')
async def go():
    token=CHECKS/(uuid.uuid4().hex+'.port')
    with (CHECKS/f'{MODE}-blender.log').open('w',encoding='utf8') as b,(CHECKS/f'{MODE}-mcp.log').open('w',encoding='utf8') as m:
        p=subprocess.Popen([BLENDER,'-b','--factory-startup','--disable-autoexec','-t','14','--python-exit-code','2','-P',str(ROOT/'src/mcp_headless.py'),'--',str(token)],cwd=ROOT,stdout=b,stderr=b)
        try:
            for j in range(300):
                if token.exists() and token.stat().st_size:break
                if p.poll() is not None:raise RuntimeError('Blender exited; see '+b.name)
                await asyncio.sleep(.2)
            port=int(token.read_text())
            assert port!=9876 and p.poll() is None
            print('Animation Blender MCP isolated',p.pid,'port',port,flush=True)
            cfg=StdioServerParameters(command=str(SERVER),args=['--host','127.0.0.1','--port',str(port)],env=os.environ.copy())
            async with stdio_client(cfg,errlog=m) as (reader,writer):
                async with ClientSession(reader,writer) as sess:
                    info=await sess.initialize()
                    assert 'execute_blender_code' in {v.name for v in (await sess.list_tools()).tools}
                    print(info.serverInfo,flush=True)
                    code=("import bpy,sys,os; from pathlib import Path; assert bpy.app.background and os.getpid()=="+str(p.pid)
                       +" and not bpy.data.filepath; print('Verified isolated Blender',bpy.app.version_string,os.getpid()); ROOT=Path("
                       +repr(str(ROOT))+"); sys.path.insert(0,str(ROOT/'src/animation')); import atelier\n")
                    if MODE=='probe':
                        code+="assert all(atelier.sha(p)==v for p,v in atelier.BOUND.items()); print('Three previous versions match snapshots')"
                    else:
                        out={'sketch':CHECKS/'value-sketch.blend','candidate':CHECKS/'candidate.blend','final':ROOT/'Lain Room - Animation Art Direction.blend'}[MODE]
                        code+="import build_animation; build_animation.run(Path("+repr(str(out))+"),rough="+str(MODE=='sketch')+")"
                    r=await sess.call_tool('execute_blender_code',{'code':code},read_timeout_seconds=datetime.timedelta(minutes=7))
                    t='\n'.join(c.text for c in r.content if getattr(c,'type','')=='text')
                    (CHECKS/f'{MODE}-mcp-result.txt').write_text(t,encoding='utf-8')
                    print(t[-16000:],flush=True)
                    assert not r.isError and 'Verified isolated Blender' in t and (MODE=='probe' or 'ANIMATION BUILD COMPLETE' in t)
        finally:
            if p.poll() is None:token.with_suffix('.stop').touch()
            p.wait(timeout=60)
            assert p.returncode==0,p.returncode
asyncio.run(go())
