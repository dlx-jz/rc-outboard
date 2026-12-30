from cad import *
G=cq.Color(.6,.63,.66);C=cq.Color(.8,.43,.23);S=cq.Color(.2,.2,.23); a=cq.Assembly(name='rc_outboard_rev_A')
for k,s in prt.items(): a.add(cq.Workplane(obj=s),name=k,color=G if k.startswith(('leg','motor')) else C)
for k,s in kit.items(): a.add(cq.Workplane(obj=cq.Compound.makeCompound(s) if isinstance(s,list) else s),name='BUY_'+k,color=S)
a.export('out/rc-outboard-rev-A.step'); print('step solids',len(cq.importers.importStep('out/rc-outboard-rev-A.step').solids().vals()))
