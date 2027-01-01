"""Belt-drive RC outboard, rev A X2D-optimized. x=0 transom face, +x forward, y port, z up from keel line. mm.

X2D OPTIMIZATION: Combined parts for 256mm bed, dual-extruder support."""
import cadquery as cq, math
V=cq.Vector
XP=-46.; XB=-94.; ZP=-30.; BELT=357.; TEETH=15; PITCH=3.      # steering axis, belt plane, prop shaft height, belt
ZM=ZP+(BELT-TEETH*PITCH)/2                                    # motor shaft height for equal pulleys
D0,D1=90.,94.                                                 # deck
XF=-76.                                                       # motor mounting face
def box(x0,x1,y0,y1,z0,z1): return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cyl(p,d,r,h): return cq.Solid.makeCylinder(r,h,V(*p),V(*d))
def xz(p,y0,y1): return cq.Workplane('XZ',origin=(0,y1,0)).polyline(p).close().extrude(y1-y0).val()
def sym(h): return h+[(x,-y) for x,y in h[::-1]]
def wire(p,z): return cq.Wire.makePolygon([V(x,y,z) for x,y in sym(p)],close=True)
def loft(S): return cq.Solid.makeLoft([wire(p,z) for z,p in S],True)
def plan(h,z0,z1): return cq.Workplane('XY',origin=(0,0,z0)).polyline(sym(h)).close().extrude(z1-z0).val()
def tube(P_,r):                                               # round channel through points, ball at each corner
    s=None
    for a,b in zip(P_[:-1],P_[1:]):
        a,b=V(*a),V(*b); q=cq.Solid.makeCylinder(r,(b-a).Length,a,b-a); s=q if s is None else s.fuse(q)
    for p in P_[1:-1]: s=s.fuse(cq.Workplane(origin=p).sphere(r+.06).val())
    return s
def rev(P_):                                                  # solid of revolution about the prop shaft, (x,r) points
    return cq.Workplane('XY').polyline([(P_[0][0],0)]+P_+[(P_[-1][0],0)]).close().revolve(360,(0,0,0),(1,0,0)).val().translate(V(0,0,ZP))
# ---- leg ----
def sec(le,te,w=11.2,n=1.): return [(le,1.),(le-4,5.2*n),(-74,8.6),(-85,w),(-102,w),(-113,7.4),(te,1.)]
def up(te,f=0): return [(-59,3.5),(-62,7.),(-74,9.),(-85,11.2+f),(-102,11.2+f),(-113,7.6+f),(te,2.+f)]
leg=loft([(-34,sec(-68,-120,10.8)),(-18,sec(-67,-123)),(2,sec(-65,-129)),(12,up(-129)),(70,up(-120)),(D0,up(-119,17))])
pod=rev([(-50,.6),(-52,4.2),(-57,7.4),(-64,9.8),(-74,11.4),(-106,11.4),(-120.5,8.6)])
skeg=xz([(-74,-36),(-117,-36),(-121,-58),(-102,-58)],-1.5,1.5)
plate=plan([(-58,3),(-66,12),(-84,19),(-128,19),(-138,12)],0,2.8).fuse(plan([(-60,3),(-70,11),(-86,15.5),(-120,15.5),(-128,8)],12,14.4))
DECK=[(-10,20),(-20,31),(-108,31),(-120,20)]
deck=plan(DECK,D0,D1).fuse(box(-16.4,-12.4,-17,17,D1-1,D1+8)).fuse(box(-117.6,-113.6,-17,17,D1-1,D1+8))
barrel=cyl((XP,0,30),(0,0,1),9.5,39.5).fuse(box(-64,XP,-6.5,6.5,30,69.5))
body=leg.fuse(pod).fuse(skeg).fuse(plate).fuse(deck).fuse(barrel)
# ---- hollows ----
S0,S1=XB-6.5,XB+6.5
body=body.cut(box(S0,S1,-9.2,9.2,ZP,D1+1)).cut(rev([(-100.5,9.4),(-80.4,9.4)]))          # belt slot, pulley chamber
body=body.cut(rev([(-107.1,6.55),(-102.,6.55)])).cut(rev([(-119.1,6.55),(-114,6.55)])).cut(rev([(-114.5,5.2),(-106.5,5.2)]))   # two rear bearings, grease space
body=body.cut(rev([(-79.05,6.55),(-73.95,6.55)])).cut(rev([(-81,4.6),(-69,4.6)])).cut(rev([(-103,4.6),(-100,4.6)])).cut(rev([(-122,4.),(-119,4.)]))
body=body.cut(cyl((XP,0,20),(0,0,1),2.65,60))                                             # M5 steering bolt
body=body.cut(tube([(-50,0,-9),(-74,0,-9),(-74,0,62),(-64,0,D1+2)],2.1))                  # cooling water
body=body.cut(box(-17,-12,-10,10,D1,D1+9))                                                # motor wires out
body=body.cut(xz([(-9,D0-.1),(-9,D0+2),(-22,D0-.1)],-40,40))                                    # relief for the steering rod at the lowest height
SC=[(-66,22),(-66,48),(-107,-9),(-107,23),(-107,45),(-107,63),(-64,ZP)]                   # clamshell screws M3x16
hexn=lambda x,z,y0,h:cq.Workplane('XZ',origin=(x,y0,z)).polygon(6,6.7).extrude(h).val()
for x,z in SC:
    body=body.cut(cyl((x,-40,z),(0,1,0),1.65,80)).cut(cyl((x,6,z),(0,1,0),3.2,34)).cut(hexn(x,z,-6,34))
MS=[(-70,16),(-36,16)]                                                                    # motor mount screws
for x,y in MS:
    for s in(1,-1): body=body.cut(cyl((x,s*y,D0-9),(0,0,1),1.65,20)).cut(cyl((x,s*y,D0-12),(0,0,1),4.,12))
ARM=22.
for s in(1,-1): body=body.cut(cyl((XP,s*ARM,D0-1),(0,0,1),1.35,8))                        # steering link hole
for y in(-13.5,13.5): body=body.cut(cyl((-9,y,D1+4.5),(-1,0,0),1.25,8.5)).cut(cyl((-121,y,D1+4.5),(1,0,0),1.25,8.5))
prt={};kit={}  # X2D: Parts dictionary
# X2D: Combine leg into single piece (fits on 256mm bed)
prt['leg']=body.intersect(box(-200,20,-60,60,-80,140))  # Combined left+right
# ---- motor mount: slots give belt tension (up/down) and belt alignment (fore/aft) ----
mm=box(XF-5,XF,-27,27,D1+.1,ZM+19).fuse(box(XF-1,-30,-27,27,D1+.1,D1+4))
for s in(-1,1): mm=mm.fuse(xz([(XF-1,D1+3),(-34,D1+3),(-34,D1+7),(XF-1,ZM+12)],min(s*23.6,s*27),max(s*23.6,s*27)))
slotz=lambda y,r,h:box(XF-6,XF+1,y-r,y+r,ZM-h,ZM+h).fuse(cyl((XF-6,y,ZM-h),(1,0,0),r,7)).fuse(cyl((XF-6,y,ZM+h),(1,0,0),r,7))
mm=mm.cut(slotz(0,7,5)).cut(slotz(12.5,1.7,5)).cut(slotz(-12.5,1.7,5)).cut(box(XF-6,-29,-5.5,5.5,D1-1,D1+6))
for x,y in MS:
    for s in(1,-1): mm=mm.cut(box(x-2.5,x+2.5,s*y-1.7,s*y+1.7,D1-1,D1+6)).cut(cyl((x-2.5,s*y,D1-1),(0,0,1),1.7,8)).cut(cyl((x+2.5,s*y,D1-1),(0,0,1),1.7,8))
prt['motor_mount']=mm
# ---- cowl ----
def cs(f,r,w,c): return [(f,w-c),(f-c*.55,w-c*.35),(f-c,w),(r+c,w),(r+c*.55,w-c*.35),(r,w-c)]
def cw(o): return loft([(D1+.3-(1 if o else 0),cs(-9.5-o,-120.5+o,31-o,13)),(124,cs(-6-o,-124+o,34-o,13)),(152-o*.4,cs(-10-o,-119+o,31-o,13)),(170-o,cs(-30-o*.4,-104+o*.4,14.5-o*.4,6))])
cowl=cw(0).cut(cw(1.8)).cut(box(-20,0,-10,10,D1-1,D1+9))
for i in range(4):
    z=106+i*6.5
    cowl=cowl.cut(xz([(-103,z),(-117,z+5),(-117,z+7.6),(-103,z+2.6)],-60,60))                # slanted air slots
for y in(-13.5,13.5): cowl=cowl.cut(cyl((0,y,D1+4.5),(-1,0,0),1.7,13)).cut(cyl((-126,y,D1+4.5),(1,0,0),1.7,13))
cowl=cowl.cut(cyl((-126,0,D1+5),(1,0,0),2.6,13)) ; prt['cowl']=cowl                         # cooling water out
# ---- transom bracket, replaces outboard_plate ----
br=box(-8,0,-42,42,14.5,80)
br=br.fuse(cyl((XP,0,70.5),(0,0,1),10.5,9.5)).fuse(plan([(XP,10.5),(-30,17.5),(-7,17.5)],70.5,80)).fuse(plan([(-53,8),(-49,17.5),(-7,17.5)],19,29))
for s in(-1,1): br=br.fuse(xz([(-7,28),(-50,28),(-50,29.5),(-8.5,71),(-7,71)],min(s*12.5,s*17.5),max(s*12.5,s*17.5)))
br=br.cut(cyl((XP,0,10),(0,0,1),2.65,80))
for y in(-34,34):
    for z in(26,50): br=br.cut(box(-9,1,y-2.2,y+2.2,z-7,z+7)).cut(cyl((-9,y,z-7),(1,0,0),2.2,11)).cut(cyl((-9,y,z+7),(1,0,0),2.2,11))
prt['bracket']=br
spc=lambda x0,x1:cyl((x0,0,ZP),(1,0,0),3.2,x1-x0).cut(cyl((x0-1,0,ZP),(1,0,0),2.1,9)); prt['spacer_front']=spc(-81.45,-79.05); prt['spacer_rear']=spc(-101.95,-98.05)
# ---- bought parts, simplified ----
kit['motor']=cyl((XF,0,ZM),(1,0,0),18,50).fuse(cyl((XF-3,0,ZM),(1,0,0),6.5,3)).fuse(cyl((XF-15,0,ZM),(1,0,0),1.6,15)).fuse(cyl((XF+50,0,ZM),(1,0,0),5,3))
def pul(z,s):
    c=XB-s*4.; a=lambda x0,x1,r:cyl((min(c+s*x0,c+s*x1),0,z),(1,0,0),r,abs(x1-x0))
    return a(0,1.,8.75).fuse(a(1,7.5,6.8)).fuse(a(7.5,8.5,8.75)).fuse(a(8.5,16.5,6.5)).cut(cyl((-130,0,z),(1,0,0),1.7 if z>0 else 2.,60))
kit['pulley_motor']=pul(ZM,1); kit['pulley_prop']=pul(ZP,1)
def lp(r,e): return cq.Workplane('YZ',origin=(XB-3+.2+e,0,0)).center(0,(ZM+ZP)/2).slot2D(ZM-ZP+2*r,2*r,90).extrude(5.6-2*e).val()
kit['belt']=lp(8.2,0).cut(lp(6.85,-1))
kit['shaft']=cyl((-147,0,ZP),(1,0,0),2.,76)
kit['bearings']=[cyl((x,0,ZP),(1,0,0),6.5,5).cut(cyl((x-1,0,ZP),(1,0,0),2.05,7)) for x in(-79,-107,-119)]
kit['drive_dog']=cyl((-127.5,0,ZP),(1,0,0),4.,6).cut(cyl((-129,0,ZP),(1,0,0),2.05,9))
def blade(k,R=20):
    ws=[]
    for r,c,tw in((3,10,62),(9,16,50),(15,17,40),(R,7,33)):
        a=math.radians(tw); ws.append(cq.Wire.makePolygon([V(p*math.sin(a)+q*math.cos(a),p*math.cos(a)-q*math.sin(a),r) for p,q in((-c/2,0),(0,.9),(c/2,0),(0,-.5))],close=True))
    return cq.Solid.makeLoft(ws,True).rotate(V(0,0,0),V(1,0,0),120*k)
pr=cyl((-7,0,0),(1,0,0),4.5,14)
for k in range(3): pr=pr.fuse(blade(k))
kit['prop']=pr.cut(cyl((-9,0,0),(1,0,0),2.05,18)).translate(V(-135,0,ZP))
kit['pivot_bolt']=cyl((XP,0,18),(0,0,1),2.5,70).fuse(cyl((XP,0,13),(0,0,1),4.5,5)).fuse(cyl((XP,0,80.1),(0,0,1),4.6,5))
kit['mount_bolts']=[cyl((-11,y,z),(1,0,0),2,26).fuse(cyl((-11,y,z),(1,0,0),4.4,2.9)) for y in(-34,34) for z in(26,50)]
