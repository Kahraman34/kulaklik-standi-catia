import math,time,win32com.client,pythoncom
app=win32com.client.GetActiveObject("CATIA.Application"); app.Visible=True
PAUSE=0.1
class P:
    def __init__(s,name):
        s.doc=app.Documents.Add("Part"); s.doc.Product.PartNumber=name
        s.part=s.doc.Part; s.sf=s.part.ShapeFactory; s.hsf=s.part.HybridShapeFactory
        s.body=s.part.MainBody; s.gs=s.part.HybridBodies.Add(); s.gs.Name="Duzlemler"; s.first=True
    def plane(s,k,off):
        o=s.part.OriginElements
        b={'yz':o.PlaneYZ,'zx':o.PlaneZX,'xy':o.PlaneXY}[k]
        r=s.part.CreateReferenceFromObject(b)
        if abs(off)<1e-9: return r
        p=s.hsf.AddNewPlaneOffset(r,off,False); s.gs.AppendHybridShape(p); s.part.UpdateObject(p)
        s.doc.Selection.Clear(); s.doc.Selection.Add(p); s.doc.Selection.VisProperties.SetShow(1); s.doc.Selection.Clear()
        return s.part.CreateReferenceFromObject(p)
    def sketch(s,k,off,loops,name,origin=(0,0,0)):
        """k: yz -> (h=Y,v=Z), zx -> (h=X,v=Z), xy -> (h=X,v=Y)"""
        s.part.InWorkObject=s.body
        sk=s.body.Sketches.Add(s.plane(k,off))
        ax={'yz':((off,0,0),(0,1,0),(0,0,1)),'zx':((0,off,0),(1,0,0),(0,0,1)),'xy':((0,0,off),(1,0,0),(0,1,0))}[k]
        o=[a+b for a,b in zip(ax[0],origin)]
        sk.SetAbsoluteAxisData([float(x) for x in (*o,*ax[1],*ax[2])])
        f=sk.OpenEdition()
        for lp in loops:
            if lp[0][0]=='C': f.CreateClosedCircle(*map(float,lp[0][1:])); continue
            pts=[g[1] if g[0]=='L' else (g[1]+g[3]*math.cos(g[4]),g[2]+g[3]*math.sin(g[4])) for g in lp]
            P2=[f.CreatePoint(*map(float,p)) for p in pts]
            n=len(lp)
            for i,g in enumerate(lp):
                a,b=P2[i],P2[(i+1)%n]; pa,pb=pts[i],pts[(i+1)%n]
                if g[0]=='L':
                    e=f.CreateLine(*map(float,(*pa,*pb))); e.StartPoint=a; e.EndPoint=b
                else:
                    _,cx,cy,r,a0,a1=g
                    if a1>a0: e=f.CreateCircle(float(cx),float(cy),float(r),a0,a1); e.StartPoint=a; e.EndPoint=b
                    else: e=f.CreateCircle(float(cx),float(cy),float(r),a1,a0); e.StartPoint=b; e.EndPoint=a
        sk.CloseEdition(); sk.Name="Eskiz_"+name; s.part.UpdateObject(sk)
        return sk
    def done(s,feat,name):
        feat.Name=name; s.part.Update()
        app.ActiveWindow.ActiveViewer.Reframe(); app.ActiveWindow.ActiveViewer.Update(); print("ok",name,flush=True); time.sleep(PAUSE)
        return feat
    def prism(s,op,name,k,lo,hi,loops):
        mid=(lo+hi)/2; h=(hi-lo)/2
        sk=s.sketch(k,mid,loops,name)
        ft=s.sf.AddNewPad(sk,h) if op=='+' else s.sf.AddNewPocket(sk,h)
        ft.IsSymmetric=True
        s.doc.Selection.Clear(); s.doc.Selection.Add(sk); s.doc.Selection.VisProperties.SetShow(1); s.doc.Selection.Clear()
        return s.done(ft,name)
    def color(s,r,g,b):
        s.doc.Selection.Clear(); s.doc.Selection.Add(s.body); s.doc.Selection.VisProperties.SetRealColor(r,g,b,1); s.doc.Selection.Clear()
def rp(pts):
    """yuvarlatilmis cokgen: (x,y[,r])"""
    out=[];n=len(pts)
    for i in range(n):
        x,y,*r=pts[i]; r=r[0] if r else 0
        if not r: out.append(('L',(x,y))); continue
        a=pts[i-1]; b=pts[(i+1)%n]
        u=(a[0]-x,a[1]-y); w=(b[0]-x,b[1]-y); lu=math.hypot(*u); lw=math.hypot(*w)
        u=(u[0]/lu,u[1]/lu); w=(w[0]/lw,w[1]/lw)
        half=math.acos(u[0]*w[0]+u[1]*w[1])/2; t=r/math.tan(half)
        assert t<min(lu,lw)+1e-6,(pts[i],t)
        bis=(u[0]+w[0],u[1]+w[1]); lb=math.hypot(*bis); d=r/math.sin(half)
        c=(x+bis[0]/lb*d,y+bis[1]/lb*d)
        p=(x+u[0]*t,y+u[1]*t); q=(x+w[0]*t,y+w[1]*t)
        a0=math.atan2(p[1]-c[1],p[0]-c[0]); a1=math.atan2(q[1]-c[1],q[0]-c[0])
        while a1-a0>math.pi:a1-=2*math.pi
        while a1-a0<-math.pi:a1+=2*math.pi
        out.append(('A',c[0],c[1],r,a0,a1)); out.append(('L',q))
    return out
def rect(x0,y0,x1,y1,r=0): return rp([(x0,y0,r),(x1,y0,r),(x1,y1,r),(x0,y1,r)])
def save(doc,path):
    import os
    app.DisplayFileAlerts=False
    if os.path.exists(path): os.remove(path)
    doc.SaveAs(path); app.DisplayFileAlerts=True
