from swiat import *
import numpy as np,wave
_w=wave.open('m11m.wav');_a=np.frombuffer(_w.readframes(_w.getnframes()),np.int16)/32768;_sr=_w.getframerate()
def amp(t,w=.05):
    i=int((t-w)*_sr);z=_a[max(0,i):int((t+w)*_sr)];return float(min(1,np.sqrt(np.mean(z**2)+1e-9)*5)) if len(z) else 0
def wies(seed=1,ys=(6,9.5),x0=-24,x1=40,step=5.2,cols=('#E9A15B','#D9707A','#8D7BD8','#EBC46A','#6FB3C8')):
    R=random.Random(seed);random.seed(seed);x=x0;i=0
    while x<x1:
        y=ys[0]+R.random()*(ys[1]-ys[0]);house((x,y,-.02),rd(R.choice((-8,6,90,0))),cols[i%len(cols)],h=1.8+R.random()*.7);
        pine((x+step*.5,y-.6+R.random()*2.5,0),.95+R.random()*.7);pine((x+step*.42,y+4+R.random()*2,0),1.5+R.random()*.8);x+=step*(.92+R.random()*.25);i+=1
def blink(e,t,ph=0):
    k=(t+ph)%2.6;z=.12 if k<.1 else 1
    e.scale=(1,1,z)
def gest(m,t,ph=0,b=.02):
    m['b'].scale=(1,1,1+b*sin(t*7+ph));m['h'].rotation_euler=(rd(4)*sin(t*3.1+ph),0,rd(6)*sin(t*2.3+ph));blink(m['ey'],t,ph)

def s1():
    world();sun(205,24,4.2);ground(lambda x,y:max(0,(abs(y)-3.2))*.05*(1+nz(x*.2,y*.2))+(.35*nz(x*.35,y*.35)+.25)*u(abs(y),2.6,2),100,60,150,10,8);hills(40,-50,90)
    road(-30,70);berm(-26,60,2.45,.9,4,.6);berm(-26,60,-2.4,.8,9,.42);wies(5,(6.2,9),-22,56)
    for x in(-9,1.5,12,23):lamp((x,3.1,0),-pi/2,90)
    T_=tractor(lights=260);sl=box((60,3.9,.34),(33,0,.17),snow(),None,.1);L=E();R=random.Random(4)
    for i in range(26):sph(.16+R.random()*.2,(2.75+R.random()*.7-(.5*0),-1.5+3*R.random(),.2+R.random()*.35),snow(),L,(1,1,.85),16)
    sp=Spray(200,2,r=(.03,.12));v=3.4
    def upd(t):
        x=-3+v*t;T_['r'].location.x=x;T_['b'].location.z=.03*sin(t*23);T_['b'].rotation_euler=(rd(.7)*sin(t*17),rd(.6)*sin(t*13),0);roll(T_,v*t);sl.location.x=x+2.9+30;L.location.x=x
        gest(T_['d'],t);sp.upd(t+1,lambda q,a:((-3+v*(q-1)+2.7,-1.7+2.6*a,.4),0),(2.2,-4.2,3.6))
        k=eio(t/2.86);an=rd(-38-22*k);d=11.4-.9*k;cam((x+.9+d*cos(an),d*sin(an),3.5-.7*k),(x+.75,.2,1.75-.1*k),35,0,3.2,d)
    return upd,None

def s2():
    world('#35189A','#35189A','#5A2FC4',st=1.0);sun(232,40,3.8,ang=6)
    P_=['110 tys. zł','264 tys. zł','365 tys. zł'];EN=[];IT=[];Z=[3.35,1.68,0];Y=[2.5,1.25,0];random.seed(3);G=M('#FFD34A',.3,em=.25,coat=.4)
    for i in range(3):
        r=E(None,(0,Y[i],Z[i]));IT.append(r);box((4.9,2.3,1.06),(0,0,-.55),M('#5B2BC0',.5,coat=.3),r,.16,seg=4);box((4.98,2.38,.3),(0,0,.02),snow(),r,.145,seg=4)
        box((4.7,.5,.04),(0,.3,.16),M('#4B4766',.85),r,0)
        for x in(-1.6,-.8,0,.8,1.6):box((.32,.05,.02),(x,.3,.19),M('#E9E2FF',.7),r,0)
        text(P_[i],.68,(2.2,-1.16,-.78),G,r,ex=.05,bv=.012,al='RIGHT');text('1 oferta',.48,(-2.2,-1.16,-.73),M('w',.35,em=.35),r,ex=.04,bv=.01,al='LEFT',f='s8')
        house((1.6,.86,.14),0,('#E9A15B','#D9707A','#6FB3C8')[i],par=r).scale=(.3,)*3
        for x,q in((.9-.25*i,.3),(1.02,.24),(2.2,.32)):pine((x,.84,.14),q,r)
        cyl(.33,.14,(-.35,-.3,.52),M('p',.35,coat=.4),r,(pi/2,0,0),.04);cyl(.05,.3,(-.35,-.3,.2),M('ink',.4),r);text(str(i+1),.44,(-.35,-.39,.36),M('w',.3,em=.5),r,ex=.03,bv=.008)
        EN.append(env(r,(-1.45,-.35,2),(rd(62),0,rd(4)),.74))
    def upd(t):
        for i,e in enumerate(EN):
            s=.05+.4*i;k=u(t,s-.2,.42);b=bnc(k);e.location=(-1.45,-.45,.5+(1-b)*3.4);e.rotation_euler=(rd(62)-(1-k)*1.6,0,rd(4)+(1-k)*.8);IT[i].location.z=Z[i]-.12*sin(pi*u(t,s,.22));e.scale=(.74 if k>0 else .001,)*3
        cam((0,-14.4,6.2),(0,.6,.68),42.5)
    return upd,'auto'

def s3():
    world('#1C0F52','#5A37B8','#C98BE0',st=.8);sun(215,34,4.4,ang=6);ground(lambda x,y:.25*nz(x*.3,y*.3)+max(0,y-1)*.03,70,60,120,0,14);hills(34,-40,40,8)
    sph(1,(0,1.4,0),snow(),None,(4.4,2.0,2.35),48);G=M('#FFD34A',.25,coat=.6,met=.3);n=text('0',2.75,(0,.6,3.3),G,ex=.26,bv=.05);n['dyn']=1;tz=text('tys. zł',1.25,(0,.2,2.18),M('#6A2BE8',.3,coat=.5),ex=.14,bv=.03)
    m=man(None,(-1.35,-2.6,0),-pi/2+.25,sc=.95);random.seed(6)
    for x,y,s in((-5,7,1.8),(5.4,6,2),(-7,12,2.4),(7.5,13,2.6),(3.6,10,1.5),(-3.4,11,1.6)):pine((x,y,0),s)
    CO=[];R=random.Random(5)
    for i in range(46):
        g=(R.random()-.5)*7.4;CO.append((coin(None,(0,0,-9),r_=.28),g,(-2.6+R.random()*1.2 if abs(g)>2.5 else 2.2+R.random()*2),R.random()*.75,R.random()*6,R.random()))
    st=[coin(None,(1.35+.02*sin(i*2),-2.3+.02*cos(i*3),.08+i*.105),(0,0,i)) for i in range(13)]+[coin(None,(2.05+.02*sin(i*2),-2.05,.08+i*.105),(0,0,i)) for i in range(8)]
    def upd(t):
        k=u(t,.05,.95);v=round(738*(1-(1-k)**2.2));n.data.body=str(v);p=1+.22*sin(pi*u(t,1.0,.3))*(1 if t>1 else 0);n.scale=(p,)*3;n.location.z=3.3-.12*(p-1)
        for i,o in enumerate(st):q=u(t,.08+.045*i,.18);o.location.z=(.08+(i if i<13 else i-13)*.105)+(1-q)*2.2;o.scale=(1 if q>0 else .001,)*3
        for o,x,y,d,r,h in CO:
            q=t-1.02-d;z=7.6-4.9*q*q if q>0 else 9;gz=.12+.25*nz(x*.3,y*.3) if y<1.5 else -9
            if z<gz:z=gz;o.rotation_euler=(rd(12)*sin(r),rd(14)*cos(r),r)
            else:o.rotation_euler=(r+q*6,r*2+q*4,0)
            o.location=(x,y,z);o.scale=(1 if q>0 else .001,)*3
        gest(m,t);j=abs(sin(max(0,t-1.0)*6.2))*.32*(t>1);m['r'].location.z=j;a=rd(150)+rd(14)*sin(t*12) if t>1 else rd(40);m['al'].rotation_euler=(a,0,0);m['ar'].rotation_euler=(-a,0,0)
        cam((-.5,-11.3,3.2),(0,0,2.75),35)
    return upd,'auto'

def s4():
    world('#24125E','#7044C0','#FFB07A');sun(-48,26,4.2);ground(lambda x,y:(.35*nz(x*.35,y*.35)+.3)*u(abs(y),3.6,2)+max(0,abs(y)-4)*.06,90,70,150,-10,0);road(-60,30,6.4)
    berm(-50,18,3.9,1,3,.7);berm(-50,18,-3.9,1,5,.6);random.seed(9);R=random.Random(9)
    for i in range(13):
        s=-1 if i%2 else 1;x=6-i*4.3;pine((x,s*(6.2+R.random()*3),.1),1.5+R.random()*.9)
        if i%3==0:house((x-3,s*(8.5+R.random()*2),.1),rd(90 if s>0 else -90),('#E9A15B','#D9707A','#8D7BD8','#EBC46A','#6FB3C8')[i%5],h=2)
    for i in range(9):sph(1,(-62-R.random()*8,-34+i*8.5,-2),snow(),None,(7,8,7+R.random()*6),32)
    A=tractor(lights=420);B=tractor(c='#D93B4C',rim='#F4D06A',lights=420,hat='helm');A['r'].location.y=-1.45;B['r'].location.y=1.5;SL=[];v=2.6
    for T_ in(A,B):SL.append(box((30,2.7,.34),(0,T_['r'].location.y,.2),snow(),None,.1))
    LU=[];
    for T_ in(A,B):
        L=E(None,(0,T_['r'].location.y,0));LU.append(L)
        for i in range(20):sph(.14+R.random()*.2,(2.7+R.random()*.7,-1.35+2.7*R.random(),.22+R.random()*.35),snow(),L,(1,1,.85),16)
    s1_,s2_=Spray(120,3,r=(.03,.13)),Spray(120,8,r=(.03,.13));X=(.2,-5.0)
    def upd(t):
        for j,(T_,L,sl) in enumerate(zip((A,B),LU,SL)):
            x=X[j]+v*t;T_['r'].location.x=x;L.location.x=x;sl.location.x=x+2.9+15;roll(T_,v*t+j);T_['b'].location.z=.03*sin(t*23+j);T_['b'].rotation_euler=(rd(.8)*sin(t*17+j),rd(.6)*sin(t*13+j),0);gest(T_['d'],t,j)
        s1_.upd(t+1,lambda q,a:((X[0]+v*(q-1)+2.7,-3+2.4*a,.4),0),(2.4,-3.2,3.4));s2_.upd(t+1,lambda q,a:((X[1]+v*(q-1)+2.7,.4+2.4*a,.4),0),(2.4,3.2,3.4))
        k=t/2.69;cam((12.2+1.9*k,-3.1-.3*k,1.5+.35*k),(-1+3*k,-.2,1.75+.1*k),35,rd(1.2)*sin(k*3),4,12-5*k)
    return upd,None

def s5():
    world('#24125E','#7C4BC4','#FFB88A',st=.7);sun(222,28,4.0);ground(lambda x,y:(.3*nz(x*.3,y*.3)+.1)*u(abs(x),2,2.5)+max(0,y-4)*.05,80,70,140,0,16);hills(36,-40,40,5)
    B=M('#B93A4B',.7);W_=M('w',.6);b=E(None,(.35,1.2,0));w,h,d=6.2,3.7,7.0;o=3.5;oh=3.35
    for s in(-1,1):box(((w-o)/2,.2,h),(s*(o/2+(w-o)/4),0,h/2),B,b,.03);box((.2,d,h),(s*(w/2-.1),d/2,h/2),B,b,.03);box((.16,.12,oh),(s*(o/2+.04),-.12,oh/2),W_,b,.03)
    box((o,.2,h-oh),(0,0,oh+(h-oh)/2),B,b,.02);box((o+.4,.12,.18),(0,-.12,oh+.06),W_,b,.03);box((w,.2,h),(0,d,h/2),M('#7A2A3A',.8),b,.02)
    hh=2.0;me=mesh([(-w/2,-.1,h-.03),(w/2,-.1,h-.03),(0,-.1,h+hh),(-w/2,.1,h-.03),(w/2,.1,h-.03),(0,.1,h+hh)],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],B);add(me,'g',b)
    a=math.atan2(hh,w/2);L=math.hypot(hh,w/2)+.6
    for s in(-1,1):
        cx=s*(L/2-.03)*cos(a);cz=h+hh-(L/2-.05)*sin(a);box((L,d+.7,.12),(cx,d/2-.1,cz+.06),M('#5A2C4E',.7),b,.03,(0,s*a,0));box((L+.1,d+.9,.36),(cx+s*.05,d/2-.1,cz+.27),snow(),b,.17,(0,s*a,0),4)
    cyl(.5,.14,(0,-.12,h+.75),W_,b,(pi/2,0,0),.03);cyl(.4,.18,(0,-.13,h+.75),M('#FFC765',.4,em=1.35),b,(pi/2,0,0),.02)
    pt((0,1.6,3.1),380,'#FFB65C',.4,b);DR=[]
    for s in(-1,1):
        e=E(b,(s*(o/2),-.12,0));q=E(e,(-s*o/4,-.06,oh/2));box((o/2-.04,.14,oh-.08),(0,0,0),B,q,.03);DR.append((e,s));lw=o/2-.2;an=math.atan2(oh-.5,lw)
        for z in(-1,1):box((o/2-.06,.08,.16),(0,-.1,z*(oh/2-.13)),W_,q,.02);box((.16,.08,oh-.1),(z*(o/4-.1),-.1,0),W_,q,.02)
        for z in(-1,1):box((math.hypot(oh-.5,lw),.07,.14),(0,-.1,0),W_,q,.02,(0,z*an,0))
    T_=tractor(None,(.35,4.8,0),-pi/2,lights=1,drv=False);f=man(None,(-2.0,-2.3,0),-pi/2+.35,jac='#3E7BE0',hat='cap',scarf='rd',bands=False,sc=1.02);random.seed(2)
    for x,y,s in((-5.2,5,2.1),(5.6,3.4,1.9),(-7.5,10,2.6),(7.6,9,2.4),(4.9,-1.2,1.0),(-4.4,1.0,1.3)):pine((x,y,.05),s)
    house((-8.4,15,.3),rd(20),'#EBC46A',h=2);house((8.6,16,.3),rd(-15),'#6FB3C8',h=2);LM=M('#FFF1C4',.2,em=1.5);LB=LM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    def upd(t):
        for e,s in DR:e.rotation_euler=(0,0,s*rd(112)*eio(u(t,.15,1.05))+s*rd(4)*sin(t*9)*(1-u(t,1.1,.7))*(t>1.1))
        on=t>1.66 and not(1.74<t<1.82);LB.default_value=1.6 if on else .15
        for l in T_['L']:l.data.energy=420 if on else 0
        k=eio(u(t,1.75,1.5));y=4.8-5.9*k;T_['r'].location.y=y;roll(T_,5.9*k);T_['b'].location.z=.025*sin(t*40)*(t>1.6)
        gest(f,t);f['al'].rotation_euler=(rd(100)+rd(10)*sin(t*8),0,0) if t<1.6 else (rd(158)+rd(18)*sin(t*11),0,0);f['ar'].rotation_euler=(-rd(22),0,0)
        cam((.9,-13,3.1),(.05,0,2.4),35)
    return upd,'auto'

def s6():
    world('#24125E','#8A4FC8','#FFB27A');sun(218,28,4.0);ground(lambda x,y:.18*nz(x*.3,y*.3)+max(0,y-5)*.05,90,70,140,0,16);hills(38,-46,46,5);wies(7,(8.5,11),-11,12,4.6)
    for x,y,s in((-4.6,4.6,1.5),(4.8,4.8,1.7)):pine((x,y,0),s)
    R_=robot(None,(0,.6,3.35),-pi/2,1.22);m=man(None,(-1.72,-2.2,0),-pi/2+.75,sc=.93);f=man(None,(1.72,-2.2,0),-pi/2-.75,jac='#3E7BE0',hat='cap',scarf='rd',bands=False,sc=.93);BA=[]
    for i in range(9):BA.append(cap(.095,.5,((i-4)*.29,-.4,1.35),M('#FFD34A' if i%2 else 'w',.35,em=.35)))
    PI=[]
    for x,y,s,c in((-.62,-1.7,2.75,'rd'),(.6,-1.3,3.0,'p'),(0,-2.6,3.35,'am'),(-2.7,1.2,3.6,'p'),(2.8,1.4,3.97,'rd')):
        e=E(None,(x,y,0));lathe([(0,0)]+[(.07,.18),(.42,.95)]+arc(0,1.12,.45,-20,90,8),M(c,.3,coat=.5),(0,0,0),e);sph(.2,(0,-.36,1.14),M('w',.4),e,(1,.6,1));e.scale=(.72,)*3 if y<0 else (1.1,)*3;PI.append((e,s))
    def upd(t):
        a=amp(15+t);z=3.35+.07*sin(t*2.4);R_['r'].location.z=z+.05*a;R_['r'].rotation_euler=(rd(2.5)*sin(t*1.9)*1,0,-pi/2+rd(7)*sin(t*1.3));R_['ey'].location=(.5,.1*sin(t*1.7),.02+.05*sin(t*1.1));
        for q in R_['e']:blink(q,t,.7)
        for i,b in enumerate(BA):h=.12+1.25*amp(15+t-abs(i-4)*.035)*(.45+.55*abs(sin(i*2.3+t*9)));b.scale=(1,1,h);b.location.z=1.42-.25*h
        for e,s in PI:k=u(t,s-.28,.5);e.location.z=(1-bnc(k))*6 if k>0 else 20
        for j,q in enumerate((m,f)):gest(q,t,j*1.3);q['h'].rotation_euler=(0,rd(-20)+rd(3)*sin(t*4+j),0)
        w=rd(150)+rd(15)*sin(t*10);m['ar'].rotation_euler=(-rd(20),0,0);m['al'].rotation_euler=(rd(20),0,0)
        if 2.7<t<4.4:m['ar'].rotation_euler=(-w,0,0)
        if t>3.9:f['al'].rotation_euler=(w,0,0)
        else:f['al'].rotation_euler=(rd(20),0,0)
        f['ar'].rotation_euler=(-rd(20),0,0);cam((0,-11.4,3.0),(0,0,2.72),35)
    return upd,'auto'

def s7():
    world('#24125E','#8A4FC8','#FFB27A');sun(218,30,4.0);ground(lambda x,y:.2*nz(x*.3,y*.3)+max(0,y-5)*.05,90,70,140,0,16);hills(38,-46,46,9);wies(11,(9,12),-11,12,4.6)
    for x,y,s in((-4.9,4.6,1.9),(4.9,4.4,1.7),(3.2,6.6,1.5)):pine((x,y,0),s)
    sg=E(None,(0,1.6,5.25));box((5.3,.5,1.62),(0,0,0),M('#FFD65A',.34,coat=.5),sg,.2,seg=5);text('kvora.pl',1.3,(0,-.27,-.34),M('ink',.35,coat=.4),sg,ex=.07,bv=.02);box((5.5,.7,.3),(0,0,.85),snow(),sg,.14,seg=4)
    for s in(-1,1):cyl(.13,5.4,(s*2.0,.1,-3.0),M('#6B4030',.8),sg);sph(1,(s*2.0,1.7,0),snow(),None,(.8,.7,.4))
    m=man(None,(-1.45,-1.9,0),-pi/2+.3,sc=1.12);R_=robot(None,(1.35,-1.0,1.55),-pi/2-.2,.74);R=random.Random(3);EN=[]
    for i in range(18):
        f=i%3==0;x=(2.7+1.3*R.random())*(1 if i%2 else -1) if f else -4.4+8.8*R.random();EN.append((env(None,sc=.5+R.random()*.3),x,(-3+R.random()*1.5) if f else 2.3+R.random()*2.2,R.random()*9,R.random()*6,.8+R.random()*.5))
    for x,y,r in((-.35,-3.2,.3),(.75,-3.0,-.5),(2.6,-2.4,.9),(-2.9,-2.7,-.8)):env(None,(x,y,.2+.2*nz(x*.3,y*.3)),(rd(8),rd(-6),r),.62)
    def upd(t):
        k=bk(u(t+.08,0,.45));sg.location.z=5.25+(1-k)*3;R_['r'].location.z=1.55+.1*sin(t*2.8);R_['r'].rotation_euler=(rd(4)*sin(t*2.2),0,-pi/2-.2+rd(9)*sin(t*1.7));R_['ey'].location=(.5,.09*sin(t*1.7),.02)
        for q in R_['e']:blink(q,t,.9)
        gest(m,t);m['al'].rotation_euler=(rd(152)+rd(20)*sin(t*10),0,0);m['ar'].rotation_euler=(-rd(18),0,0)
        for e,x,y,z0,r,v in EN:
            z=(z0-t*1.7*v)%9+.6 if 1 else 0;e.location=(x+.35*sin(t*1.8+r),y,z);e.rotation_euler=(rd(50)+.6*sin(t*2+r),.5*sin(t*1.5+r*2),r+t*.5)
        cam((0,-11.6,3.0),(0,0,2.9),35)
    return upd,'auto'
