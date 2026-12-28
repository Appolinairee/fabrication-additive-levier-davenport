"""Reconstruit l'aperçu à partir du même STL que le fichier imprimable."""
from pathlib import Path
import base64,json,shutil
import numpy as np
import trimesh
root=Path(__file__).resolve().parent
mesh=trimesh.load_mesh(root/'levier-prototype.stl')
packed={
 'vertices':base64.b64encode(mesh.vertices.astype('<f4').tobytes()).decode(),
 'faces':base64.b64encode(mesh.faces.astype('<u4').tobytes()).decode()
}
fragment=(root/'source-view.html').read_text().replace('MESH_PLACEHOLDER',json.dumps(packed,separators=(',',':')))
out=Path('/home/appolinaire/.codex/visualizations/2026/10/23/01a1664f-2814-79b1-94f3-ee380bdd00d1/levier-3d-v3.html')
out.write_text(fragment)
assert out.stat().st_size<1_000_000
for ext in ['stl','step']:shutil.copyfile(root/f'levier-prototype.{ext}',root/f'levier-v3.{ext}')
print(out, out.stat().st_size)
