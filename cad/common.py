"""Collisions, steering sweep and boat balance. Needs ../speedboat/mesh.pkl (the hull)."""
import pickle,numpy as np,trimesh,math,sys,os
import manifold3d as mf
from trimesh.transformations import rotation_matrix as R
D=pickle.load(open('mesh.pkl','rb')); M,K,XP=D['parts'],D['kit'],D['XP']; A={**M,**K}
H=pickle.load(open(os.environ.get('HULL','../speedboat/mesh.pkl'),'rb'))
man=lambda m:mf.Manifold(mf.Mesh(np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.uint32)))
def hitv(a,b):
    x,y=a.bounds,b.bounds
    if (x[0]>y[1]).any() or (y[0]>x[1]).any(): return 0
    return trimesh.boolean.intersection([a,b],engine='manifold').volume
FIX=['bracket','mount_bolts','pivot_bolt']; MOVE=[k for k in A if k not in FIX]
SKIP=('stand','outboard')
B={k:m for k,m in {**H['parts'],**H['kit']}.items() if not k.startswith(SKIP) and k not in('prop','bolts','pushrod')}
