import sys
from lib import *
OUT=r"C:\Kulaklik_Standi"
import os; os.makedirs(OUT,exist_ok=True)
AX=70.; R=24.; RS=24.3; which=sys.argv[1:]
rad=math.radians
def taban():
    p=P("Taban")
    p.prism('+',"Taban_Plakasi",'xy',0,8,[rect(-70,-38,70,174,20)])
    p.prism('+',"Donme_Pimi",'xy',6,37,[[('C',0,0,12)]])
    p.prism('+',"Donme_Disleri",'xy',6,11,[rect(21,-1.7,32,1.7),rect(-32,-1.7,-21,1.7)])
    p.prism('+',"Kutu_Cercevesi",'xy',6,14,[rect(-33.7,37.85,33.7,99.15,9)])
    p.prism('-',"Kutu_Yuvasi",'xy',3,20,[rect(-29.7,41.85,29.7,95.15,5)])
    p.prism('-',"Parmak_Boslugu",'zx',55.5,81.5,[rect(-40,8,40,20)])
    p.prism('+',"Direk_Soketi",'xy',6,35,[rect(-23,107,23,145.5,6)])
    k=math.hypot(3,32)/32*.15
    b=p.part.Bodies.Add(); b.Name="Soket_Boslugu"; main=p.body; p.body=b
    p.prism('+',"Soket_X",'zx',115-.15,145,[rp([(-(15+k-3),3),(15+k-3,3),(15+k+.09375,36),(-(15+k+.09375),36)])])
    p.prism('-',"Soket_Arka_Egim",'yz',-30,30,[rp([(137+k-3,3),(150,3),(150,36.5),(137+k+.140625,36.5)])])
    p.body=main; p.part.InWorkObject=main
    p.done(p.sf.AddNewRemove(b),"Soket_Cikar")
    p.prism('-',"Tabla_Yariklari",'xy',-1,9,[rect(s*50-6,48,s*50+6,132,6) for s in(-1,1)])
    p.prism('-',"Ayak_Yuvalari",'xy',0,1,[[('C',x,y,6)] for x in(-57,57) for y in(-20,158)])
    return p,(.23,.27,.32)
def donel(p,name,prof):
    """Z ekseni etrafinda kesme"""
    s=p.sketch('yz',0,[rp(prof)],name); g=p.sf.AddNewGroove(s)
    g.RevoluteAxis=p.part.CreateReferenceFromObject(s.GeometricElements.Item("AbsoluteAxis").GetItem("VDirection"))
    p.doc.Selection.Clear(); p.doc.Selection.Add(s); p.doc.Selection.VisProperties.SetShow(1); p.doc.Selection.Clear()
    return p.done(g,name)
def yuva(cx,cy,r,w,front):
    """onden acik, agzi dar kablo yuvasi"""
    h=w/2; d=math.sqrt(r*r-h*h); a=math.asin(h/r)
    A0=-math.pi/2+a; A1=1.5*math.pi-a
    return [('A',cx,cy,r,A0,A1),('L',(cx-h,cy-d)),('L',(cx-h,front+1.5)),('L',(cx-h-1.5,front)),('L',(cx-h-1.5,front-1)),('L',(cx+h+1.5,front-1)),('L',(cx+h+1.5,front)),('L',(cx+h,front+1.5))]
def kule():
    p=P("Kule")
    p.prism('+',"Kule_Govdesi",'yz',-47.5,47.5,[rp([(-33,8),(33,8),(33,34),(30,46,15),(30,AX+3,1.5),(18,AX+3),(11,AX-2),(-30,AX-2),(-30,46,15),(-33,34)])])
    donel(p,"Bel_Kesimi",[(34,7),(90,7),(90,88),(34,32,6)])
    p.prism('-',"Mentese_Yatagi",'yz',-42.5,42.5,[[('C',0,AX,RS)]])
    p.prism('-',"Yatak_Arka_Duvar",'yz',-42.5,42.5,[rect(0,AX,RS,85)])
    p.prism('+',"Sabit_Dis",'yz',-43,43,[rp([(-1,44),(1,44),(1,48.4),(.4,49.2),(-.4,49.2),(-1,48.4)])])
    p.prism('-',"Pim_Deligi",'xy',8,37.8,[[('C',0,0,12.2)]])
    donel(p,"Pim_Deligi_Koni",[(-12.2,37.5),(-12.2,37.8),(-8,42),(-.0,42),(0,37.5)])
    p.prism('-',"Kablo_Kanali",'xy',38,85,[rp([(-18,-40),(18,-40),(18,-18,6),(-18,-18,6)])])
    p.prism('-',"Kablo_Cikisi",'yz',-13,13,[rp([(-40,7),(-19,7),(-19,12),(-40,33)])])
    p.prism('-',"Kablo_Yuvalari",'xy',10,40,[yuva(-7,-27,2.6,3.6,-33),yuva(7,-27,1.9,2.6,-33)])
    L=[]
    for t in(-45,-30,-15,0,15,30,45):
        for s in(0,180):
            c,n=math.cos(rad(t+s)),math.sin(rad(t+s)); f=lambda r,q:(c*r-n*q,n*r+c*q)
            L.append(rp([f(20,-2),f(40,-2),f(40,2),f(20,2)]))
    p.L=L
    # oluklar merkeze yakin ayri; dis tarafta da ayrik kalir
    for k,l in enumerate(L): p.prism('-',"Donus_Olugu_%d"%(k+1),'xy',5,11.4,[l])
    return p,(.23,.27,.32)
def tutucu():
    """sag tutucu, ic yuz X=41; Besik ekseninde. Z 66.25..89.75"""
    p=P("Tutucu"); q=41.
    ya,yb=-24.25,-17.75
    p.prism('+',"Tutucu",'xy',66.25,89.75,[rp([(q,-35,2),(q+5,-35,2),(q+5,-28.25,1),(q+14.5,-28.25,3),(q+14.5,-14.75,2),(q-14,-14.75),(q-14,-15.55),(q-31.5,-15.55),(q-31.5,-17.05),(q-30.8,yb),(q-30.65,yb),(q-30,-18.4),(q-29.35,yb),(q+10.5,yb,1),(q+10.5,ya,1),(q,ya)])])
    return p,(.93,.45,.13)
def inset(tri,ds,r):
    """ucgen: kenar i (i->i+1) ice ds[i] kadar"""
    A=sum(tri[i][0]*tri[(i+1)%3][1]-tri[(i+1)%3][0]*tri[i][1] for i in range(3))
    if A<0: tri=tri[::-1]; ds=[ds[1],ds[0],ds[2]]
    ln=[]
    for i in range(3):
        a,b=tri[i],tri[(i+1)%3]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); n=(-dy/l,dx/l)
        ln.append((n,n[0]*a[0]+n[1]*a[1]+ds[i]))
    out=[]
    for i in range(3):
        (n1,c1),(n2,c2)=ln[i-1],ln[i]; D=n1[0]*n2[1]-n1[1]*n2[0]
        out.append(((c1*n2[1]-c2*n1[1])/D,(n1[0]*c2-n2[0]*c1)/D,r))
    return rp(out)
def direk():
    p=P("Direk"); c=160.
    # kavisli boyun: (35,212)->(15,180)->(15,165)
    zt=c+math.sqrt(76**2-35**2); NECK=rp([(-35,zt),(-35,212,6),(-15,176,60),(-15,140),(15,140),(15,176,60),(35,212,6),(35,zt)])[:-1]
    def arc(r,h): t=math.asin(h/r); return ('A',0,c,r,math.pi/2-t,math.pi/2+t)
    head=[arc(76,35),*NECK]
    p.prism('+',"Aski_Basi",'zx',115,177,[head])
    s=p.sketch('yz',0,[rp([(119,76.5),(118.5,76.5),(125,70),(167,70),(173.5,76.5)][1:])],"Aski_Olugu",origin=(0,0,c))
    g=p.sf.AddNewGroove(s); g.RevoluteAxis=p.part.CreateReferenceFromObject(s.GeometricElements.Item("AbsoluteAxis").GetItem("HDirection"))
    p.done(g,"Aski_Olugu")
    p.prism('+',"Direk_Govdesi",'zx',115,137,[rp([(-15,35),(-(15-29*3/32),6),(15-29*3/32,6),(15,35),(15,190),(-15,190)])])
    p.prism('-',"Gecme_Arka_Egim",'yz',-20,20,[rp([(137,35),(137-29*3/32,6),(137-29*3/32,5),(140,5),(140,35)])])
    N=[((-9 if k%2 else 9),44+22*k) for k in range(7)]
    T=[]
    for k in range(5):
        t=[N[k],N[k+1],N[k+2]]      # kenarlar: capraz, capraz, ray
        T.append(inset(t,[2.,2.,0.],1.5))
    T.append(inset([(-9,44),(9,44),(-9,66)],[0.,2.,0.],1.5))
    p.prism('-',"Boyun_Arka_Egim",'yz',-40,40,[rp([(137,120),(137,163,14),(177,203),(185,203),(185,120)])])
    p.prism('-',"Kafes_Bosluklari",'zx',110,180,T)
    p.prism('-',"Aski_Bosluklari",'zx',110,180,[rp([(-9,186,3),(9,186,3),(26,211,4),(19,217,4),(0,221,30),(-19,217,4),(-26,211,4)])])
    return p,(.23,.27,.32)
def besik():
    p=P("Besik")   # Y=-v (ekran yonu -Y), Z=u
    p.prism('+',"Mentese_Silindiri",'yz',-42,42,[[('C',0,0,R)]])
    pl=[(-18,0),(-18,110,2.9),(-24,110,2.9)]
    for u in(95,80,65,50,35): pl+=[(-24,u+1),(-23.2,u),(-24,u-1)]
    pl+=[(-24,10),(-39,10),(-39,18,1.5),(-43,18,1.5),(-43,4,2),(-24,4),(-24,0)]
    p.prism('+',"Sirt_ve_Tepsi",'yz',-42,42,[rp(pl)])
    a=rad(20)
    p.prism('+',"Sirt_Destegi",'yz',-42,42,[rp([(-19,0),(5,5),(R*math.sin(a),R*math.cos(a)),(-18.5,62),(-19,62)])])
    loops=[]
    for t in(36,48,60,72,84):
        d=(math.cos(rad(t)),-math.sin(rad(t))); n=(-d[1],d[0])
        f=lambda r,s:(d[0]*r+n[0]*s,d[1]*r+n[1]*s)
        loops.append(rp([f(20.3,-1.3),f(26,-1.3),f(26,1.3),f(20.3,1.3)]))
    p.prism('-',"Aci_Oluklari",'yz',-43,43,loops)
    p.prism('-',"Hafifletme_Tunelleri",'yz',-43,43,[[('C',0,0,12)],rp([(-13,27,2),(0,27,2),(-13,46,2)])])
    p.prism('-',"Kablo_Acikligi",'xy',2,12,[rect(-16,-39,16,-24,2)])
    p.prism('-',"Dudak_Acikligi",'zx',-45,-38.5,[rp([(-20,10),(20,10),(30,20),(-30,20)])])
    t=[rp([(s*x-1,10.01),(s*x,9),(s*x+1,10.01)]) for s in(-1,1) for x in(21,26,31,36)]
    p.prism('-',"Tepsi_Disleri",'zx',-39,-24,t)
    p.prism('+',"Tutucu_Rayi",'yz',-42,42,[rp([(-19,60),(-18,60),(-12,66),(-12,68.5),(-14.5,68.5),(-14.5,66),(-19,66)]),rp([(-19,90),(-14.5,90),(-14.5,87.5),(-12,87.5),(-12,94,2),(-19,94)])])
    p.prism('-',"Tutucu_Disleri",'xy',66,90,[rp([(s*x-.8,-17.9),(s*x-.7,-18),(s*x,-18.7),(s*x+.7,-18),(s*x+.8,-17.9)]) for s in(-1,1) for x in(2,5,8,11,14)])
    p.prism('-',"Ust_Kose_Pahlari",'zx',-26,-16,[rp([(s*42.5,95.5),(s*42.5,111),(s*27,111)]) for s in(-1,1)])
    return p,(.93,.45,.13)
for n in which:
    try: p,c=globals()[n]()
    except Exception:
        print('HATA'); raise
    p.color(*[int(x*255) for x in c]); p.part.Update()
    f=OUT+"\\"+{'taban':'Taban','direk':'Direk','besik':'Besik','kule':'Kule','tutucu':'Tutucu'}[n]
    save(p.doc,f+".CATPart")
    for e in("stp","stl"):
        q=f+"."+e
        if os.path.exists(q): os.remove(q)
        p.doc.ExportData(q,e)
    print("kaydedildi",f)
