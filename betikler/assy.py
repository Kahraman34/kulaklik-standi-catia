import os
from lib import *
from finish import exp
import lib; lib.PAUSE=.2
S="C:/Kulaklik_Standi/".replace("/",chr(92))
def mul(A,B):
    r=lambda M,i,k:M[3*k+i]   # sutun oncelikli
    R=[sum(r(A,i,m)*r(B,m,k) for m in range(3)) for k in range(3) for i in range(3)]
    return R+[sum(r(A,i,m)*B[9+m] for m in range(3))+A[9+i] for i in range(3)]
def tilt(t): s,c=math.sin(math.radians(t)),math.cos(math.radians(t)); return [1,0,0, 0,s,-c, 0,c,s, 0,0,70]
def don(f): s,c=math.sin(math.radians(f)),math.cos(math.radians(f)); return [c,s,0,-s,c,0,0,0,1,0,0,0]
def jr(p): return [1,0,0,0,1,0,0,0,1,p-41,0,0]
def jl(p): return [-1,0,0,0,1,0,0,0,-1,41-p,0,156]
I=[1,0,0,0,1,0,0,0,1,0,0,0]
def add(prod,f,name,m):
    n=prod.Products.Count; prod.Products.AddComponentsFromFiles([S+f],"All")
    c=prod.Products.Item(n+1); c.Name=name; c.Position.SetComponents([float(x) for x in m]); return c
# temsili cihazlar
def ref(name,col,fn):
    p=P(name); fn(p); p.color(*col); save(p.doc,S+name+".CATPart"); p.doc.Close()
ref("Ref_Telefon",(40,40,45),lambda p:p.prism('+',"Govde",'zx',-38,-24,[rect(-42.5,10,42.5,180,10)]))
ref("Ref_Kutu",(250,250,250),lambda p:p.prism('+',"Govde",'xy',3,29.5,[rect(-28.9,42.65,28.9,94.35,14)]))
def hs(p):
    c=160.; t=math.asin(66/70); A=lambda r,a,b:('A',0,c,r,a,b); H=math.pi/2
    # ic yaricap 70 bant, dis 80; kupalar asagida (temsili)
    p.prism('+',"Bant",'zx',126,166,[[A(80,0,math.pi),('L',(-80,c)),('L',(-80,105)),('L',(-70,105)),('L',(-70,c)),A(70,math.pi,0),('L',(70,c)),('L',(70,105)),('L',(80,105)),('L',(80,c))]])
    for s,n in((-1,"Sol"),(1,"Sag")):
        a,b=sorted((s*48,s*90)); sk=p.prism('+',"Kupa_"+n,'yz',a,b,[rect(106,45,186,135,35)])
ref("Ref_Kulaklik",(200,196,188),hs)
def montaj(name,phi,t,p):
    d=app.Documents.Add("Product"); d.Product.PartNumber=name
    B=mul(don(phi),tilt(t))
    L=[("Taban","Taban.1",I),("Direk","Direk.1",I),("Kule","Kule.1",don(phi)),("Besik","Besik.1",B),("Tutucu","Tutucu.Sag",mul(B,jr(p))),("Tutucu","Tutucu.Sol",mul(B,jl(p)))]
    if name=="Kullanim_Gosterimi": L+=[("Ref_Telefon","Telefon.1",B),("Ref_Kutu","Kutu.1",I),("Ref_Kulaklik","Kulaklik.1",I)]
    for f,n,m in L: add(d.Product,f+".CATPart",n,m)
    d.Product.Update()
    k=d.Product.Connections("CATIAConstraints")
    for f,n,m in L: k.AddMonoEltCst(0,d.Product.CreateReferenceFromName(f"{name}/{n}/!{name}/{n}/"))
    d.Product.Update(); save(d,S+name+".CATProduct"); return d
d=montaj("Kulaklik_Standi",0,60,44)
q=S+"Kulaklik_Standi.stp"
if os.path.exists(q): os.remove(q)
d.ExportData(q,"stp")
montaj("Kullanim_Gosterimi",-30,60,44); print("montaj tamam")
