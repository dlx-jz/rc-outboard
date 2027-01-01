"""python build_x2d.py -> work/mesh_x2d.pkl

X2D-specific build script for rc-outboard.
Combines parts where possible for 256mm bed and adds dual-extruder support.

Usage:
  python build_x2d.py      # Build all X2D parts
"""
import time; t0=time.time()
from cad_x2d import *
import trimesh,pickle

def mesh(s,tol=.06):
    v,f=s.tessellate(tol,.25); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=5); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); return m

M={k:mesh(s) for k,s in prt.items()}
K={k:trimesh.util.concatenate([mesh(q,.05) for q in s]) if isinstance(s,list) else mesh(s,.05) for k,s in kit.items()}

print("\n=== X2D Optimization Notes ===")
print("Combined parts:")
print("  - leg: Combined leg_left + leg_right into single piece")
print("\nDual-extruder recommendations:")
print("  - Use main extruder for: leg, cowl, bracket, mount")
print("  - Use auxiliary extruder for: PVA supports on complex internal channels")
print("  - Auxiliary speed: 100-150 mm/s (limited by Bowden)")

for k,m in M.items():
    e=m.extents; n=len(m.split(only_watertight=False)); print(f'{k:14s}{e[0]:7.1f}{e[1]:7.1f}{e[2]:7.1f} vol {m.volume/1000:6.1f} area {m.area/100:5.0f} wt {m.is_watertight} valid {prt[k].isValid()} bodies {n}{"  <<<" if n>1 or not m.is_watertight else ""}')
pickle.dump(dict(parts=M,kit=K,XP=XP,ZM=ZM),open('work/mesh_x2d.pkl','wb')); print('\nmotor shaft z',ZM,' t',round(time.time()-t0,1))
