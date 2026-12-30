"""python check.py = weight and balance; python check.py hit = collisions and steering sweep"""
from common import *
if 'hit' in sys.argv:
    ok={('pulley_motor','motor'),('pulley_motor','belt'),('pulley_prop','belt'),('bearings','shaft'),('drive_dog','prop'),('prop','shaft'),('pulley_prop','shaft'),('drive_dog','shaft')}
    n=0; ks=list(A)
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            if (a,b) in ok or (b,a) in ok: continue
            v=hitv(A[a],A[b])
            if v>1: print('HIT',a,b,round(v,1)); n+=1
    print('outboard collisions, straight ahead:',n)
    for dz in(-7,0,7):
        lim={}
        for s in(-1,1):
            for d in range(0,121,5) if dz==0 else range(0,46,5):
                T=R(math.radians(s*d),[0,0,1],[XP,0,0]); T2=trimesh.transformations.translation_matrix([0,0,dz]); bad=[]
                for k in MOVE:
                    m=A[k].copy(); m.apply_transform(T2@T)
                    for f in('bracket','pivot_bolt'):
                        q=A[f].copy(); q.apply_transform(T2)
                        if hitv(m,q)>1: bad.append((k,f))
                    for f,q in B.items():
                        if hitv(m,q)>1: bad.append((k,f))
                if bad: lim[s]=(d,bad[:3]); break
        print('height',dz,'first contact when steering (deg):',lim)
    for f in FIX: 
        for k,q in B.items():
            v=hitv(A[f],q)
            if v>1: print('  boat',f,k,round(v,1))
    sys.exit()
PET=1.27; I=[]
def add(n,m,c): I.append((n,m,np.array(c,float)))
def pm(m,solid=.15): v=m.volume/1000; s=min(v,m.area/100*.126); return PET*(s+solid*(v-s))
for k,m in M.items(): add('ob_'+k,pm(m,.4),m.center_mass)
g={'motor':180,'pulley_motor':12,'pulley_prop':12,'belt':5,'shaft':9,'bearings':10,'drive_dog':5,'prop':20,'pivot_bolt':12,'mount_bolts':20}
for k,m in K.items(): add('ob_'+k,g[k],m.bounds.mean(0))
add('ob_screws, sealant, hose',35,(-85,0,40))
ob=sum(i[1] for i in I); print(f'outboard {ob:.0f} g, of which printed {sum(i[1] for i in I if i[0][3:] in M):.0f} g; centre x{sum(i[1]*i[2] for i in I)[0]/ob:.0f}')
for k,m in H['parts'].items():
    if k.startswith(SKIP): continue
    add(k,pm(m),m.center_mass)
hk={'battery':500,'servo_horn':3,'servo':55,'esc':120,'receiver':15,'wheel':2}
for k,m in H['kit'].items():
    if k.startswith('outboard') or k in('prop','bolts'): continue
    add(k,next((w for p,w in hk.items() if k.startswith(p)),5),m.bounds.mean(0))
add('glue, wiring, hoses, paint',200,(260,0,45))
W=sum(i[1] for i in I); G=sum(i[1]*i[2] for i in I)/W
for tag in('outer','dry'):
    h=H[tag].copy(); h.vertices-=G; O=man(h)
    def cen(m): q=m.to_mesh(); return trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts,process=False).center_mass
    def fl(t,he):
        r=O.rotate([he,-t,0]); lo,hi=-60,60
        for _ in range(22):
            z=(lo+hi)/2; v=r.trim_by_plane([0,0,-1],-z).volume()/1000; lo,hi=(z,hi) if v<W else (lo,z)
        return z,cen(r.trim_by_plane([0,0,-1],-z))
    def bal(he):
        lo,hi=-8,8
        for _ in range(14): t=(lo+hi)/2; z,c=fl(t,he); lo,hi=(t,hi) if c[0]>0 else (lo,t)
        return t,z,c
    t,z,c=bal(0); w=z+G[2]+G[0]*math.tan(math.radians(t))
    print({'outer':'cockpit wet','dry':'cockpit dry'}[tag],f'total {W:.0f} g balance x{G[0]:.0f} ({G[0]/7.4:.1f}% from stern) bow up {t:.1f} deg, water at stern {w:.1f} mm, floor {H["sole"]}, notch {H["notch"]}; righting arm mm',{a:round(-bal(a)[2][1],1) for a in(10,30,60)})
