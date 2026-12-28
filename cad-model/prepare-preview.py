"""Reconstruit l'aperçu à partir du même STL que le fichier imprimable."""
from pathlib import Path
import base64,json,shutil
import trimesh
root=Path(__file__).resolve().parent
outdir=root/'output'
mesh=trimesh.load_mesh(outdir/'levier-prototype.stl')
packed={
 'vertices':base64.b64encode(mesh.vertices.astype('<f4').tobytes()).decode(),
 'faces':base64.b64encode(mesh.faces.astype('<u4').tobytes()).decode()
}
fragment=(root/'preview/source-view.html').read_text().replace('MESH_PLACEHOLDER',json.dumps(packed,separators=(',',':')))
(root/'preview/preview-local.html').write_text(fragment)
for ext in ['stl','step']:shutil.copyfile(outdir/f'levier-prototype.{ext}',outdir/f'levier-v3.{ext}')
print(root/'preview/preview-local.html')
