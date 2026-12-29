import sys,os
from lib import *
OUT="C:/Kulaklik_Standi".replace("/",chr(92))
VB='''Function F(doc)
Dim s, spa, i, m, c(8), t
Set s = doc.Selection
s.Clear
s.Add doc.Part.MainBody
s.Search "Topology.CGMEdge,sel"
Set spa = doc.GetWorkbench("SPAWorkbench")
t = ""
For i = 1 To s.Count
On Error Resume Next
Set m = spa.GetMeasurable(s.Item(i).Reference)
m.GetPointsOnCurve c
t = t & i & ";" & c(0) & ";" & c(1) & ";" & c(2) & ";" & c(3) & ";" & c(4) & ";" & c(5) & ";" & c(6) & ";" & c(7) & ";" & c(8) & "|"
Next
F = t
End Function'''
def edges(doc):
    t=app.SystemService.Evaluate(VB,1,"F",[doc]); out=[]
    for r in t.split("|"):
        if r:
            v=[float(x.replace(",",".")) for x in r.split(";")]; out.append((int(v[0]),v[1:4],v[4:7],v[7:10]))
    return out
def finish(doc,name,kind,size,pred):
    part=doc.Part; sf=part.ShapeFactory; part.InWorkObject=part.MainBody
    es=[e for e in edges(doc) if all(pred(p) for p in e[1:])]
    print(name,"aday",len(es))
    if not es: return False
    sel=doc.Selection; refs=[sel.Item(e[0]).Reference for e in es]
    ft=None
    try:
        if kind=='f':
            ft=sf.AddNewSolidEdgeFilletWithConstantRadius(refs[0],1,float(size))
            for r in refs[1:]: ft.AddObjectToFillet(r)
        else:
            ft=sf.AddNewChamfer(refs[0],1,1,0,float(size),45.)
            for r in refs[1:]: ft.AddElementToChamfer(r)
        ft.Name=name; sel.Clear()
        part.Update(); print("  ok")
    except Exception as x:
        print("  GERI ALINDI",str(x)[:90]); sel.Clear()
        if ft is not None: sel.Add(ft); sel.Delete()
        part.Update(); return False
    app.ActiveWindow.ActiveViewer.Update(); time.sleep(PAUSE); return True
near=lambda a,b,t=.02:abs(a-b)<t
def exp(doc,n):
    save(doc,OUT+chr(92)+n+".CATPart")
    for e in("stp","stl"):
        q=OUT+chr(92)+n+"."+e
        if os.path.exists(q): os.remove(q)
        doc.ExportData(q,e)
AXZ=70
if __name__=="__main__":
    D={}
    for i in range(1,app.Documents.Count+1):
        d=app.Documents.Item(i); D[d.Name]=d
    n=sys.argv[1]; d=D[n+".CATPart"]; d.Activate()
    if n=="Taban":
        out=lambda p:near(abs(p[0]),70) or near(p[1],-38) or near(p[1],174) or (abs(p[0])>50 and (p[1]<-18 or p[1]>154))
        foot=lambda p:min(math.hypot(abs(p[0])-57,p[1]+20),math.hypot(abs(p[0])-57,p[1]-158))<6.1
        finish(d,"Plaka_Ust_Yuvarlatma",'f',2.5,lambda p:near(p[2],8) and out(p))
        finish(d,"Pim_Pah","c",1,lambda p:near(p[2],37) and math.hypot(p[0],p[1])<12.1)
        finish(d,"Cerceve_Ust_Yuvarlatma",'f',1.2,lambda p:near(p[2],14) and 37<p[1]<100)
        finish(d,"Soket_Ust_Yuvarlatma",'f',2,lambda p:near(p[2],35) and (abs(p[0])>17.2 or near(p[1],107) or near(p[1],145.5)))
    if n=="Kule":
        finish(d,"Kule_Yan_Yuvarlatma","f",2.5,lambda p:near(abs(p[0]),47.5) and p[2]>AXZ-24)
    if n=="Direk":
        finish(d,"Govde_Pah",'c',2.5,lambda p:near(abs(p[0]),15) and 34.9<=p[2]<=165 and (near(p[1],115) or near(p[1],137)))
    if n=="Besik":
        finish(d,"Yan_Pah",'c',1.5,lambda p:near(abs(p[0]),42) and p[2]>11 and near(p[1],-24))
    exp(d,n)
