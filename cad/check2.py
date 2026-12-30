"""Steering rod clearance, largest motor fit, wall thickness of the leg."""
import os,sys; from common import *
ZM=pickle.load(open('mesh.pkl','rb'))['ZM']
if 'rod' in sys.argv:
    T=lambda d:R(math.radians(d),[0,0,1],[XP,0,0]); L=None; n=0
    for dz in(0,-7,7):
        L=None
        for d in(0,-30,-15,15,30):
            b=T(d)@np.array([XP,22,84+dz,1]); 
            if L is None: a=np.array([64,16,91.]); L=np.linalg.norm(a-b[:3])
            else:
                f=lambda t:np.array([64-16*math.sin(t),16*math.cos(t),91.]); ts=np.linspace(-1.4,1.4,5601); e=[abs(np.linalg.norm(f(t)-b[:3])-L) for t in ts]; i=int(np.argmin(e)); a=f(ts[i])
                if dz==0: print(f'  motor turned {d}: servo arm {math.degrees(ts[i]):.0f} deg, error {e[i]:.3f} mm')
            rod=trimesh.creation.cylinder(1.2,segment=[a,b[:3]]); tt=trimesh.transformations.translation_matrix([0,0,dz])
            for k,m in list(A.items())+list(B.items()):
                if k.startswith('servo') and k!='servo_cover': continue
                q=m.copy()
                if k in A: q.apply_transform(tt@(np.eye(4) if k in FIX else T(d)))
                v=hitv(rod,q)
                if v>.5: print('ROD HIT',dz,d,k,round(v,1)); n+=1
    print('steering rod contacts',n)
if 'big' in sys.argv:
    n=0
    for r,l in((18,50),(21,60),(22,60)):
        for dz in(-5,0,5):
            c=trimesh.creation.cylinder(r,segment=[[-75.9,0,ZM+dz],[-76+l,0,ZM+dz]],sections=64); h=[(k,round(hitv(c,A[k]))) for k in('cowl','motor_mount','leg_left','leg_right') if hitv(c,A[k])>1]
            if h: print('motor',2*r,'x',l,'moved',dz,h); n+=1
    for dz in(-5,5):
        p=A['pulley_motor'].copy(); p.apply_translation([0,0,dz]); h=[k for k in('cowl','motor_mount') if hitv(p,A[k])>1]; print('pulley moved',dz,h)
    print('motor size contacts',n)
if 'wall' in sys.argv:
    for k in('leg_left','cowl','bracket','motor_mount'):
        m=M[k]; np.random.seed(1); p,f=trimesh.sample.sample_surface(m,2500); d=-m.face_normals[f]; o=p+d*1e-3
        loc,ir,_=m.ray.intersects_location(o,d,multiple_hits=True); t=np.full(len(p),np.inf); np.minimum.at(t,ir,np.linalg.norm(loc-o[ir],axis=1))
        q=t[np.isfinite(t)&(t>.01)]; thin=p[(t<1.2)&(t>.01)]; print(f'{k}: thickness 1% {np.percentile(q,1):.2f} 5% {np.percentile(q,5):.2f} median {np.median(q):.1f}; share under 1.2 mm {100*len(thin)/len(p):.1f}%',thin[:6].round(0).tolist())
