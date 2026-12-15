"""Run in factory-isolated Blender through the project MCP client."""
import time,traceback,json,sys
from pathlib import Path
assert (ROOT/'assets/print/keys.png').is_file()
(ROOT/'checks/progress.log').write_text('LAYER 09 / SCENE BUILD\n',encoding='utf-8')
start_at=time.monotonic()
for component in ['workshop','materials','apartment','exterior','neighborhood','hardware','studio','cooling','sleep','friends','details','finishing_pass','lighting','finish']:
    path=ROOT/'src'/(component+'.py')
    if not path.is_file():
        raise FileNotFoundError("Required scene module not found: "+str(path))
    try:
        exec(compile(path.read_text(encoding='utf-8'),str(path),'exec'),globals())
    except Exception:
        with open(ROOT/'checks/progress.log','a',encoding='utf-8') as f:f.write(traceback.format_exc()+'\n')
        raise
    if 'progress' in globals():progress('Built: '+component)
print('BUILD COMPLETE / %.1fs'%(time.monotonic()-start_at))
