"""Headless main loop for the installed Blender MCP 1.8 addon (no changes to the user's app)."""
import bpy, os, sys, time, threading, socket, importlib.util, traceback, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
assert bpy.app.background and bpy.data.filepath=="", "Factory background session required"
addonpath=Path(os.environ["APPDATA"])/"Blender Foundation/Blender"/bpy.app.version_string.split()[0].rsplit(".",1)[0]/"scripts/addons/blender_mcp.py"
spec=importlib.util.spec_from_file_location("blender_mcp",addonpath)
addon=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=addon
spec.loader.exec_module(addon)
addon.register()
server=addon.BlenderMCPServer(host="127.0.0.1",port=0)
# Background mode has no window event loop for addon timers. Drain its actual
# command queue on this main thread instead, using its unmodified IPC handlers.
server.socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.socket.bind((server.host,0)); server.port=server.socket.getsockname()[1]
server.socket.listen(1)
server.running=True
server.server_thread=threading.Thread(target=server._server_loop,daemon=True)
server.server_thread.start()
token=Path(sys.argv[-1]); end=token.with_suffix('.stop')
token.write_text(str(server.port))
print("HEADLESS MCP READY",bpy.app.version_string, server.port,flush=True)
deadline=time.monotonic()+120
try:
    while not end.exists() and time.monotonic()<deadline:
        if not server.command_queue.empty():deadline=time.monotonic()+600
        server._drain_command_queue()
        time.sleep(.008)
finally:
    server.stop()
    token.unlink(missing_ok=True);end.unlink(missing_ok=True)
    print("HEADLESS MCP FINISHED",flush=True)
