Cabinet diagnostics for the v2 Layer 09 room
============================================
These notes concern the v2 local cabinet patch, not all room objects.

src/refine/cabinet.py is applied by the integrated isolated Blender MCP build.
The local equivalent opens the unchanged v1 blend and calls:
  blender -b --factory-startup --disable-autoexec "Layer 09 - Lain.blend" -t 8 --python-exit-code 2 -P src/refine/local_check.py -- cabinet --save
A successful command prints LOCAL REFINEMENT PASS and writes a separate proof scene plus notes.json. (Some Blender command-line builds may return shell 0 even when an exception is printed; check the pass marker and notes.)

06.png and 08.png are matched v1 camera local drafts of the principal changes, not final frames. Both were rendered on the RTX 3070 through OptiX in isolated background Blender and inspected. The v1 equivalents are views/06.png and views/08.png. The original v1 blend and views are not written by these checks.

Interpret the metrics with care:
- Fan / tower through-hole tests are component-level rays, not a simulated airflow solver.
- Old drain BVH overlap counts are candidate triangle-pair counts, not millimetres or the number of visible artifact spots. Each rerouted drain reports no candidate surface intersections against the five rail meshes.
- Intentional nested joints (mounting screw / rail, O-ring / fitting, seated cable / sleeve) remain. The known coplanar door/casting rear faces were separated by 3 mm, and all five shelf-nose/vertical extrusion lip pairs have clear reveals.
- The editor scene still contains intentionally overlapping geometry at other mechanical joints; no assertion claims every pair in the room was disjoint.