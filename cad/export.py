import pickle,trimesh,numpy as np,os,glob,zipfile
from trimesh.transformations import rotation_matrix as R
D=pickle.load(open('mesh.pkl','rb'));M=D['parts'];H=np.pi/2
os.makedirs('out/print-parts',exist_ok=True)
for f in glob.glob('out/print-parts/*.stl'): os.remove(f)
O={'leg_left':R(H,[1,0,0]),'leg_right':R(-H,[1,0,0]),'cowl':R(np.pi,[1,0,0]),'bracket':R(np.pi,[1,0,0]),'motor_mount':R(-H,[0,1,0]),'spacer_front':R(-H,[0,1,0]),'spacer_rear':R(-H,[0,1,0])}
tot={}
for k,m in sorted(M.items()):
    q=m.copy(); q.apply_transform(O[k]); q.apply_translation(-q.bounds[0]); e=q.extents; n=q.face_normals[:,2]; z=q.triangles_center[:,2]; a=q.area_faces; bad=(n<-.77)&(z>.4)
    c='grey' if k.startswith(('leg','motor')) else 'copper'; v=m.volume/1000; s=min(v,m.area/100*.126); g=1.27*(s+.4*(v-s)); tot[c]=tot.get(c,0)+g
    f=f'out/print-parts/PETG_{c}__outboard_{k}.stl'; q.export(f); r=trimesh.load(f)
    print(f'{k:13s}{e[0]:6.1f}{e[1]:7.1f}{e[2]:7.1f} base {a[(n<-.99)&(z<.05)].sum()/100:5.1f}cm2 steep {a[bad].sum()/100:5.1f}cm2 {g:4.0f} g sealed {r.is_watertight} {"" if max(e)<=212 else "NOFIT"}')
print('PETG grams',{k:round(v) for k,v in tot.items()})
trimesh.util.concatenate(list(M.values())+list(D['kit'].values())).export('out/rc-outboard-rev-A-complete.stl')
h=pickle.load(open('../speedboat/mesh.pkl','rb')); b=[m for k,m in {**h['parts'],**h['kit']}.items() if not k.startswith(('stand','outboard')) and k not in('prop','bolts','pushrod')]
trimesh.util.concatenate(b+list(M.values())+list(D['kit'].values())).export('out/rc-speedboat-with-outboard-complete.stl')
