"""用已安装的 MCP，在独立后台 Blender 合并，不占用桌面场景。"""
from pathlib import Path
import datetime, os, sys, asyncio, subprocess, uuid
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'checks'/'district-final'
DIR.mkdir(exist_ok=True,parents=True)
MODE=sys.argv[1] if len(sys.argv)>1 else 'final'
assert MODE in ('preview','final')
BLENDER=r'C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe'
SERVER=Path.home()/'.local/bin/mcp-for-blender.exe'
async def go():
    portfile=DIR/(uuid.uuid4().hex+'.port')
    logfiles=[(DIR/f'{MODE}-{n}.log').open('w',encoding='utf-8') for n in ('blender','mcp')]
    try:
        p=subprocess.Popen([BLENDER,'-b','--factory-startup','--disable-autoexec','-t','10','--python-exit-code','2','-P',str(ROOT/'src/mcp_headless.py'),'--',str(portfile)],
                            cwd=ROOT,stdout=logfiles[0],stderr=logfiles[0])
        try:
            for _ in range(300):
                if portfile.exists() and portfile.stat().st_size:break
                if p.poll() is not None:raise RuntimeError(f'Blender {p.pid} quit: see {logfiles[0].name}')
                await asyncio.sleep(.10)
            else:raise RuntimeError(f'MCP startup timed out: {logfiles[0].name}')
            port=int(portfile.read_text()); assert port!=9876
            env=os.environ.copy();env.update(DISABLE_TELEMETRY='true',PYTHONUTF8='1')
            srv=StdioServerParameters(command=str(SERVER),args=['--host','127.0.0.1','--port',str(port)],env=env)
            async with stdio_client(srv,errlog=logfiles[1]) as (reader,writer):
                async with ClientSession(reader,writer) as ses:
                    handshake=await ses.initialize()
                    toolset={v.name for v in (await ses.list_tools()).tools}
                    assert 'execute_blender_code' in toolset
                    print('MCP handshake',handshake.serverInfo,'PID',p.pid,flush=True)
                    code=('import bpy, os, sys; assert bpy.app.background and not bpy.data.filepath and os.getpid()=='+str(p.pid)
                          +'; sys.path.insert(0,'+repr(str(ROOT/'src/district-final'))+'); import assemble; assemble.run('+repr(MODE)+')')
                    res=await ses.call_tool('execute_blender_code',{'code':code},read_timeout_seconds=datetime.timedelta(minutes=9))
                    data='\n'.join(c.text for c in res.content if c.type=='text')
                    (DIR/f'{MODE}-mcp-result.txt').write_text(data,encoding='utf-8')
                    print(data[-15000:])
                    if res.isError or 'DISTRICT ASSEMBLY COMPLETE' not in data:raise RuntimeError('Scene write was not confirmed')
        finally:
            if p.poll() is None:portfile.with_suffix('.stop').touch()
            p.wait(timeout=65)
    finally:
        for f in logfiles:f.close()
asyncio.run(go())
