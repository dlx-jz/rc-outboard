import vtk,pickle,numpy as np,sys,os
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
D=pickle.load(open('mesh.pkl','rb'));M,K=D['parts'],D['kit']
GREY=(.60,.63,.66);COP=(.80,.43,.23);ST=(.78,.79,.82)
C={'leg_left':GREY,'leg_right':GREY,'motor_mount':(.45,.47,.5),'cowl':COP,'bracket':COP,'spacer_front':COP,'spacer_rear':COP,'motor':(.2,.21,.24),'belt':(.08,.08,.08),'bearings':(.85,.85,.6),'prop':(.83,.70,.35)}
def act(m,c,o=1,sh=(0,0,0)):
    pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.asarray(m.vertices)+sh,deep=1));pd.SetPoints(p)
    f=np.hstack([np.full((len(m.faces),1),3),m.faces]).astype(np.int64).ravel();ca=vtk.vtkCellArray();ca.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(f,deep=1));pd.SetPolys(ca)
    n=vtk.vtkPolyDataNormals();n.SetInputData(pd);n.SetFeatureAngle(28);n.SplittingOn();q=vtk.vtkPolyDataMapper();q.SetInputConnection(n.GetOutputPort());a=vtk.vtkActor();a.SetMapper(q);r=a.GetProperty();r.SetColor(*c);r.SetOpacity(o);r.SetSpecular(.3);r.SetSpecularPower(30);r.SetAmbient(.22);r.SetDiffuse(.8);return a
def shot(fn,it,pos,foc,par=None,size=(1400,1100),ang=22):
    r=vtk.vtkRenderer();r.SetBackground(.93,.95,.97);r.SetBackground2(.62,.72,.8);r.GradientBackgroundOn();[r.AddActor(a) for a in it]
    w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetMultiSamples(0);w.SetAlphaBitPlanes(1);r.SetMaximumNumberOfPeels(40);r.SetUseDepthPeeling(1);r.UseFXAAOn();w.SetSize(*size);w.AddRenderer(r);c=r.GetActiveCamera();c.SetPosition(*pos);c.SetFocalPoint(*foc);c.SetViewUp(0,0,1)
    if par: c.ParallelProjectionOn();c.SetParallelScale(par)
    else: c.SetViewAngle(ang)
    h=vtk.vtkLight();h.SetLightTypeToHeadlight();h.SetIntensity(.6);r.AddLight(h)
    for q,i in(((300,-1200,1600),.6),((-1200,1200,900),.3)):
        l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*q);l.SetFocalPoint(-60,0,40);l.SetPositional(0);l.SetIntensity(i);r.AddLight(l)
    r.ResetCameraClippingRange();w.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();x=vtk.vtkPNGWriter();x.SetFileName('out/'+fn);x.SetInputConnection(g.GetOutputPort());x.Write()
A={**M,**K}; al=lambda skip=(),sh={}:[act(m,C.get(k,ST),1,sh.get(k,(0,0,0))) for k,m in A.items() if k not in skip]
F=(-70,0,45)
def boat():
    H=pickle.load(open('../speedboat/mesh.pkl','rb')); L=(.80,.82,.84); it=al(('mount_bolts',))
    for k,m in {**H['parts'],**H['kit']}.items():
        if k.startswith(('stand','outboard')) or k in('prop','bolts','pushrod'): continue
        it.append(act(m,(.66,.69,.72) if k.startswith(('hull','bow')) else (.25,.3,.35) if k=='windscreen' else L if k.startswith(('console','seat','hatch','servo_c')) else (.15,.15,.17)))
    return it
V={'view-outboard':lambda n:shot(n,al(),(-620,-560,260),F),
'view-inside':lambda n:shot(n,al(('leg_right','cowl')),(-420,-760,190),F),
'view-section':lambda n:shot(n,al(('leg_right','cowl')),(-70,-900,45),(-70,0,50),par=135),
'view-front':lambda n:shot(n,al(('mount_bolts',)),(560,-560,240),F),
'view-below':lambda n:shot(n,al(),(-600,-500,-330),F),
'view-exploded':lambda n:shot(n,al((),{'cowl':(0,0,95),'motor_mount':(0,0,38),'motor':(75,0,38),'pulley_motor':(0,0,38),'leg_right':(0,-75,0),'leg_left':(0,75,0),'bracket':(85,0,0),'mount_bolts':(85,0,0),'pivot_bolt':(0,0,0),'prop':(-45,0,0),'drive_dog':(-22,0,0)}),(-900,-980,480),(-55,0,72),ang=17.5),
'view-on-boat':lambda n:shot(n,boat(),(-900,-1000,560),(180,0,30),size=(1600,1000),ang=24)}
for v in sys.argv[1:]: V[v](v+'.png')
