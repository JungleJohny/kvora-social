import bpy,math,random,os
from mathutils import Vector,Matrix,Euler
from math import pi,sin,cos,radians as rd
S=bpy.context.scene
D=bpy.data
for o in list(D.objects):D.objects.remove(o)
COL=S.collection
C=dict(p='#733CD6',pd='#4A2099',ink='#1C0B38',am='#F2AE3C',al='#FFD79A',w='#FFFFFF',rd='#E4475F',bl='#4C8DF5',sk='#F0C09A',gr='#22A74A',cr='#FFF3D6')
def lin(h):
    h=C.get(h,h);v=[int(h[i:i+2],16)/255 for i in(1,3,5)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
_m={}
def M(c,r=.45,em=0,met=0,coat=0):
    k=(c,r,em,met,coat)
    if k in _m:return _m[k]
    m=D.materials.new(str(k));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=met
    b.inputs['Coat Weight'].default_value=coat
    if em:b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=em
    if r>.5 and not em:mat_(m,lin(c))
    _m[k]=m;return m
def mat_(m,c):   # matowe: prosty materiał liczy się dużo szybciej
    N=m.node_tree;d=N.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=c;o=[n for n in N.nodes if n.type=='OUTPUT_MATERIAL'][0];N.links.new(d.outputs[0],o.inputs[0])
def snow():
    k='snow'
    if k in _m:return _m[k]
    m=D.materials.new(k);m.use_nodes=True;mat_(m,(.86,.9,1,1));_m[k]=m;return m
def add(me,name,par=None,loc=(0,0,0),rot=(0,0,0),sc=1):
    o=D.objects.new(name,me);COL.objects.link(o)
    if par:o.parent=par
    o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc;return o
def E(par=None,loc=(0,0,0),rot=(0,0,0),sc=1):return add(None,'e',par,loc,rot,sc)
def fin(me,mat,ang=38):
    if mat:me.materials.append(mat)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=rd(ang));me.update();return me
def mesh(v,f,mat,ang=38):
    me=D.meshes.new('m');me.from_pydata(v,[],f);me.validate();return fin(me,mat,ang)
def box(sz,loc=(0,0,0),mat=None,par=None,b=.06,rot=(0,0,0),seg=3):
    x,y,z=[q/2 for q in sz];v=[(a*x,c*y,e*z) for a in(-1,1) for c in(-1,1) for e in(-1,1)]
    me=D.meshes.new('b');me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.polygons.foreach_set('use_smooth',[True]*6)
    if mat:me.materials.append(mat)
    o=add(me,'box',par,loc,rot)
    if b:
        q=o.modifiers.new('b','BEVEL');q.width=min(b,x*.98,y*.98,z*.98);q.segments=seg;q.limit_method='NONE';q.harden_normals=True
    return o
def lathe(pr,mat,loc=(0,0,0),par=None,rot=(0,0,0),n=32,sc=1,ang=38):
    v=[];f=[];k=len(pr)
    for i in range(n):
        a=2*pi*i/n;v+=[(r*cos(a),r*sin(a),z) for r,z in pr]
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1):f.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=D.meshes.new('l');me.from_pydata(v,[],f);import bmesh;B=bmesh.new();B.from_mesh(me);bmesh.ops.remove_doubles(B,verts=B.verts,dist=1e-4);bmesh.ops.recalc_face_normals(B,faces=B.faces);B.to_mesh(me);B.free()
    return add(fin(me,mat,ang),'lathe',par,loc,rot,sc)
def arc(cx,cz,r,a0,a1,n=6):return[(cx+r*cos(rd(a0+(a1-a0)*i/n)),cz+r*sin(rd(a0+(a1-a0)*i/n))) for i in range(n+1)]
def cyl(r,h,loc,mat,par=None,rot=(0,0,0),b=.03,n=28,r2=None):
    r2=r if r2 is None else r2;b=min(b,h/2.01,r*.9)
    return lathe([(0,-h/2)]+arc(r-b,-h/2+b,b,-90,0,3)+arc(max(r2-b,0),h/2-b,b,0,90,3)+[(0,h/2)],mat,loc,par,rot,n)
def cap(r,h,loc,mat,par=None,rot=(0,0,0),r2=None,n=24):   # kapsuła: h między środkami, od z=0 w górę
    r2=r2 or r;return lathe(arc(0,0,r,-90,0,7)+arc(0,h,r2,0,90,7),mat,loc,par,rot,n)
_sp={}
def sph(r,loc,mat,par=None,sc=(1,1,1),n=28,rot=(0,0,0)):
    k=(mat.name,n)
    if k not in _sp:
        o=lathe(arc(0,0,1,-90,90,n//2),mat,n=n);_sp[k]=o.data;D.objects.remove(o)
    return add(_sp[k],'s',par,loc,rot,[r*q for q in sc])
def tor(R_,r,loc,mat,par=None,rot=(0,0,0),n=32,sc=1):
    pr=[(R_+r*cos(2*pi*i/14),r*sin(2*pi*i/14)) for i in range(15)];return lathe(pr,mat,loc,par,rot,n,sc)
def arcbox(r0,r1,w,a0,a1,mat,loc=(0,0,0),par=None,rot=(0,0,0),n=14,b=.02):   # łuk wokół osi Y
    v=[];f=[]
    for i in range(n+1):
        a=rd(a0+(a1-a0)*i/n);v+=[(r*cos(a),y,r*sin(a)) for r in(r0,r1) for y in(-w/2,w/2)]
    for i in range(n):
        q=i*4;f+=[(q,q+1,q+5,q+4),(q+2,q+6,q+7,q+3),(q,q+4,q+6,q+2),(q+1,q+3,q+7,q+5)]
    f+=[(0,2,3,1),(n*4,n*4+1,n*4+3,n*4+2)];me=mesh(v,f,mat);import bmesh;B=bmesh.new();B.from_mesh(me);bmesh.ops.recalc_face_normals(B,faces=B.faces);B.to_mesh(me);B.free()
    o=add(me,'arc',par,loc,rot);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=2;q.limit_method='ANGLE';q.angle_limit=rd(50);q.harden_normals=True;return o
_f={}
def text(s,z,loc,mat,par=None,rot=(pi/2,0,0),ex=.12,bv=.025,f='s9',al='CENTER',side=None):
    if f not in _f:_f[f]=D.fonts.load(os.path.abspath(f'fonts/{f}.ttf'))
    c=D.curves.new('t','FONT');c.body=s;c.font=_f[f];c.size=z;c.extrude=ex;c.bevel_depth=bv;c.bevel_resolution=2;c.align_x=al;c.align_y='BOTTOM_BASELINE';c.space_character=.96;c.materials.append(mat);c.resolution_u=6
    return add(c,'txt',par,loc,rot)
# --- światło, niebo, kamera
def world(top='#2A1466',mid='#7C4BC4',hor='#FFB27A',amb='#8E86E8',st=.75):
    w=D.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree;N.nodes.clear();o=N.nodes.new('ShaderNodeOutputWorld');mx=N.nodes.new('ShaderNodeMixShader');lp=N.nodes.new('ShaderNodeLightPath');a=N.nodes.new('ShaderNodeBackground');b=N.nodes.new('ShaderNodeBackground')
    a.inputs[0].default_value=lin(amb);a.inputs[1].default_value=st;b.inputs[1].default_value=1
    tc=N.nodes.new('ShaderNodeTexCoord');sx=N.nodes.new('ShaderNodeSeparateXYZ');cr=N.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=0;e[0].color=lin(hor);e[1].position=.62;e[1].color=lin(top);q=e.new(.2);q.color=lin(mid)
    N.links.new(tc.outputs['Generated'],sx.inputs[0]);N.links.new(sx.outputs[2],cr.inputs[0]);N.links.new(cr.outputs[0],b.inputs[0]);N.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);N.links.new(a.outputs[0],mx.inputs[1]);N.links.new(b.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],o.inputs[0])
def sun(az,el,e=3.6,c='#FFC58A',ang=5):
    l=D.lights.new('sun','SUN');l.energy=e;l.color=lin(c)[:3];l.angle=rd(ang);o=add(l,'sun');v=Vector((cos(rd(az))*cos(rd(el)),sin(rd(az))*cos(rd(el)),sin(rd(el))));o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
def pt(loc,e,c='#FFC070',r=.25,par=None):
    l=D.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;return add(l,'pt',par,loc)
def spot(loc,to,e,c='#FFE6B0',a=50,par=None,r=.12):
    l=D.lights.new('s','SPOT');l.energy=e;l.color=lin(c)[:3];l.spot_size=rd(a);l.spot_blend=.6;l.shadow_soft_size=r;o=add(l,'sp',par,loc);o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
cd=D.cameras.new('cam');CAM=add(cd,'cam');S.camera=CAM;cd.lens=35;cd.sensor_width=36;cd.clip_end=400
def cam(p,to,lens=35,roll=0,f=None,dist=None):
    p=Vector(p);to=Vector(to);CAM.location=p;q=(to-p).to_track_quat('-Z','Y').to_euler();CAM.rotation_euler=q
    if roll:CAM.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler()
    cd.lens=lens
    if f:cd.dof.use_dof=True;cd.dof.aperture_fstop=f;cd.dof.focus_distance=dist or (to-p).length
# --- modele
def wheel(R_,w,par,loc,rim='#F28C28'):
    e=E(par,loc);r=(pi/2,0,0);b=min(.13,w*.35)
    lathe([(R_*.6,-w/2+.02)]+arc(R_-b,-w/2+b,b,-90,0,5)+arc(R_-b,w/2-b,b,0,90,5)+[(R_*.6,w/2-.02)],M('#262230',.8),par=e,rot=r,n=40)
    cyl(R_*.62,w*.72,(0,0,0),M(rim,.35,coat=.4),e,r,.04,32);cyl(R_*.24,w*.92,(0,0,0),M('#FFE0A8',.35),e,r,.04,20)
    n=16 if R_>.7 else 12
    for i in range(n):
        for s in(-1,1):
            a=2*pi*(i+(.5 if s>0 else 0))/n;box((.1,w*.5,.14),(cos(a)*R_*1.0,s*w*.24,sin(a)*R_*1.0),M('#1B1824',.85),e,.025,(0,-a+pi/2,0),2)
    for i in range(5):
        a=2*pi*i/5;cyl(R_*.07,w*.8,(cos(a)*R_*.42,0,sin(a)*R_*.42),M('#8A4A10',.5),e,r,.01,10)
    return e
def plow(par,w=2.9,c='am'):
    e=E(par,(2.68,0,.02),(0,0,rd(-18)))
    arcbox(.78,.86,w,125,238,M('#FFC93A',.4,coat=.3),(.78*.55,0,.72),e,n=16,b=.02)
    n=8
    for i in range(n):box((.1,w/n-.01,.13),(-.03,-w/2+w/n*(i+.5),1.38),M('rd' if i%2 else 'w',.45),e,.02,(0,rd(-25),0),2)
    for y in(-.5,.5):box((1.1,.13,.16),(-1.13,y,.55),M('ink',.5),e,.03)
    box((.1,1.4,.14),(-.6,0,.62),M('ink',.5),e,.03);return e
def dsk(r,w,mat,par,top=None):   # uśmiech: półkole (albo jego górny pasek = zęby)
    p=[(r*cos(a*pi/14),-r*sin(a*pi/14)*1.0) for a in range(15)]
    if top:p=[(r*cos(a*pi/14),max(-r*sin(a*pi/14),-top)) for a in range(15)]
    n=len(p);v=[(x,y,z) for x in(-w/2,w/2) for y,z in p];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];me=mesh(v,f,mat)
    import bmesh;B=bmesh.new();B.from_mesh(me);bmesh.ops.recalc_face_normals(B,faces=B.faces);B.to_mesh(me);B.free();return add(me,'usm',par)
def head(par,z=0,hat='helm',look=0,skin='sk'):
    h=E(par,(0,0,z));K=M(skin,.55);sph(.43,(0,0,0),K,h,(1,.98,.97));I=M('#17122A',.2,coat=.6)
    ey=E(h)
    for s in(-1,1):
        q=E(ey,(.355,s*.165,.015));sph(.125,(0,0,0),M('w',.25,coat=.5),q,(.62,1,1.12));sph(.062,(.065,-s*.012,.0),I,q,(.5,1,1.1));sph(.02,(.098,-s*.012+.022,.03),M('w',.2,em=1),q);sph(.1,(-.05,s*.44-s*.165,-.1),K,h,(.6,.6,1))
        box((.05,.15,.04),(.385,s*.185,.215),M('#5A3420',.7),h,.018,(-s*rd(12),0,0),2)
    sph(.065,(.445,0,-.07),M('#E8A27C',.5),h);m=E(h,(.345,0,-.155),(0,rd(16),0));dsk(.165,.12,M('#6E1530',.5),m);dsk(.15,.135,M('w',.4),m,.045);sph(.075,(.045,0,-.115),M('#F07A86',.5),m,(.35,1.1,.5))
    if hat=='helm':
        W_=M('#F6F3FF',.28,coat=.6);lathe([(.5,0)]+arc(0,0,.485,3,90,12),W_,(-.02,0,.18),h,n=40);lathe([(.44,-.02),(.6,-.03),(.62,0),(.6,.03),(.46,.05)],W_,(.01,0,.2),h,n=40,sc=(1.0,.95,1))
        for y in(-.15,0,.15):arcbox(.47,.535 if y==0 else .515,.07,12,168,M('#B79CF0' if y else 'p',.35),(-.02,y,.18),h,n=18,b=.012)
    elif hat=='cap':
        B=M('#7A3FA8' ,.8);lathe([(.46,0),(.475,.1)]+arc(0,.12,.46,10,90,10),B,(-.03,0,.17),h,n=36);tor(.45,.075,(-.03,0,.2),M('al',.9),h);sph(.11,(-.03,0,.72),M('al',.9),h)
    return h,ey,m
def man(par=None,loc=(0,0,0),rz=0,jac='#F6BB2C',hat='helm',sc=1,pants='#2A2050',scarf='p',bands=True):
    r=E(par,loc,(0,0,rz),sc);b=E(r);J=M(jac,.6);sk=M('sk',.55);P_=M(pants,.7)
    for s in(-1,1):cap(.135,.3,(0,s*.17,.22),P_,r);sph(.18,(.06,s*.18,.1),M('#1C1530',.6),r,(1.25,.85,.7))
    lathe([(0,0)]+arc(.27,.13,.13,-90,0,5)+[(.42,.35)]+arc(.2,.62,.17,0,90,6)+[(0,.8)],J,(0,0,.45),b,n=36)
    if bands:
        for z,q in((.66,.412),(.86,.415)):lathe([(q-.02,-.045),(q+.012,-.04),(q+.012,.04),(q-.02,.045)],M('#FFF6D8',.3,em=.25),(0,0,z),b,n=36)
    tor(.25,.1,(0,0,1.24),M(scarf,.9),b,sc=(1,1,.9));box((.09,.2,.42),(.3,.13,1.0),M(scarf,.9),b,.04,(0,rd(-8),rd(12)))
    A=[]
    for s in(-1,1):
        a=E(b,(0,s*.36,1.08));cap(.125,.42,(0,0,0),J,a,(pi,0,0),r2=.12);sph(.14,(0,0,-.5),M(scarf,.8),a);A.append(a)
    h,ey,m=head(b,1.66,hat);return dict(r=r,b=b,h=h,ey=ey,m=m,al=A[1],ar=A[0])
def tractor(par=None,loc=(0,0,0),rz=0,c='gr',pl=True,drv=True,rim='#F28C28',lights=0,hat='cap'):
    r=E(par,loc,(0,0,rz));b=E(r);G=M(c,.32,coat=.5);K=M('ink',.5);W_=[]
    for s in(-1,1):W_.append((wheel(.9,.52,r,(-.8,s*.92,.9),rim),.9));W_.append((wheel(.52,.38,r,(1.2,s*.78,.52),rim),.52))
    box((2.7,.62,.4),(.25,0,.85),K,b,.06);box((1.9,.92,.78),(1.0,0,1.36),G,b,.16,seg=5);box((.12,.74,.5),(1.94,0,1.33),K,b,.05)
    for z in(1.2,1.33,1.46):box((.05,.6,.04),(2.0,0,z),M('#8A86A0',.4),b,.01)
    for s in(-1,1):
        cyl(.13,.1,(2.0,s*.3,1.56),M('#FFF1C4',.2,em=1.5),b,(0,pi/2,0),.02,20);box((1.2,.03,.1),(1.05,s*.465,1.42),M('al',.4),b,.01)
        arcbox(.98,1.06,.62,20,165,G,(-.8,s*.92,.9),b,n=16,b=.03)
    box((1.25,1.2,.5),(-.72,0,1.3),G,b,.1);box((.9,.8,.12),(-.72,0,1.6),K,b,.04);box((.14,.8,.7),(-1.18,0,1.9),K,b,.06)
    for x in(-1.28,-.08):
        for s in(-1,1):box((.09,.09,1.25),(x,s*.56,2.08),G,b,.03)
    box((1.55,1.4,.17),(-.68,0,2.76),G,b,.08);sph(.1,(-.68,0,2.98),M('#FF8A1E',.3,em=1.2),b,(1,1,1.1));cyl(.13,.06,(-.68,0,2.88),K,b)
    box((1.4,1.25,.1),(-.68,0,2.88),snow(),b,.05) if 0 else None
    cyl(.07,.9,(.62,-.28,2.1),M('#5B5670',.35,met=.6),b);cyl(.09,.3,(.62,-.28,2.3),K,b)
    tor(.2,.03,(-.2,0,1.98),K,b,(0,rd(-60),0));d=None
    if drv:
        d=man(b,(-.72,0,.95),0,jac='#3E7BE0' if hat=='cap' else '#F6BB2C',hat=hat,sc=.82,bands=hat!='cap',scarf='rd' if hat=='cap' else 'p')
        d['al'].rotation_euler=d['ar'].rotation_euler=(0,rd(-70),0)
    p=plow(b) if pl else None
    L=[spot((2.1,s*.3,1.56),(7,s*.9,0),lights,par=b,a=46) for s in(-1,1)] if lights else []
    return dict(r=r,b=b,w=W_,d=d,pl=p,L=L)
def roll(T_,dist):
    for w,R_ in T_['w']:w.rotation_euler=(0,dist/R_,0)
def robot(par=None,loc=(0,0,0),rz=0,sc=1):   # przód +X
    r=E(par,loc,(0,0,rz),sc);K=M('ink',.4,coat=.3);box((.92,2.9,2.05),(0,0,0),K,r,.3,seg=6);box((.92,2.62,1.78),(.075,0,0),M('#FFD65A',.36,coat=.5),r,.24,seg=6)
    ey=E(r,(.5,0,.02));P_=[]
    for s in(-1,1):
        q=E(ey,(0,s*.6,0));sph(.44,(0,0,0),M('p',.12,coat=1),q,(.35,1,1),40);sph(.13,(.13,-.14,.15),M('w',.2,em=1.0),q,(.4,1,1));sph(.06,(.145,.16,-.15),M('#D9C6FF',.2,em=1),q,(.4,1,1));P_.append(q)
    cyl(.05,.5,(0,0,1.22),K,r);b=sph(.16,(0,0,1.52),M('#FFF2D0',.3,em=1.3),r)
    for s in(-1,1):cyl(.2,.2,(0,s*1.5,0),M('p',.4),r,(pi/2,0,0),.05)
    return dict(r=r,ey=ey,e=P_,an=b)
def house(loc,rz=0,c='#E9A15B',w=2.6,d=2.2,h=1.9,par=None,lit=1):
    r=E(par,loc,(0,0,rz));box((w,d,h),(0,0,h/2),M(c,.7),r,.06);y=d/2;hh=1.25
    def prism(w,d,z0,hh,mat,b=.05,x=0):
        v=[(x-w/2,-d/2,z0),(x-w/2,d/2,z0),(x-w/2,0,z0+hh),(x+w/2,-d/2,z0),(x+w/2,d/2,z0),(x+w/2,0,z0+hh)];me=mesh(v,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat);o=add(me,'pr',r)
        if b:q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=3;q.harden_normals=True;q.limit_method='NONE'
        return o
    prism(w,d,h-.02,hh,M(c,.7),0);a=math.atan2(hh,y);L=math.hypot(hh,y)+.32
    for s in(-1,1):
        cx=s*(L/2-.02)*cos(a);cz=h+hh-(L/2-.05)*sin(a)
        box((w+.4,L,.1),(0,cx,cz+.05),M('#7A3B52',.7),r,.03,(-s*a,0,0));box((w+.5,L+.06,.24),(0,cx+s*.06,cz+.2),snow(),r,.115,(-s*a,0,0),4)
    box((.4,.4,.9),(w*.25,.45,h+hh+.05),M('#A65B4A',.8),r,.03);box((.52,.52,.2),(w*.25,.45,h+hh+.56),snow(),r,.09)
    W_=M('#FFC765',.4,em=1.35*lit) if lit else M('#8FB6E8',.2)
    for s in(-1,1):
        for x in(-.62,.62):
            if s<0 and x>0 and 0:continue
            box((.58,.08,.66),(x*w/2.6,s*(y+.01),1.1),M('w',.6),r,.02);box((.46,.1,.54),(x*w/2.6,s*(y+.02),1.1),W_,r,.01);box((.04,.13,.54),(x*w/2.6,s*(y+.02),1.1),M('w',.6),r,.01);box((.66,.2,.09),(x*w/2.6,s*(y+.06),.76),snow(),r,.04)
        box((.08,.5,1.05),(s*(w/2+.01),0,.55),M('#5B2D7A',.6),r,.02);cyl(.24,.1,(s*(w/2),0,h+.35),W_,r,(0,pi/2,0),.02)
    return r
def pine(loc,s=1,par=None,sn=True):
    r=E(par,loc,(0,0,random.random()*6),s);cyl(.13,.5,(0,0,.25),M('#6B4030',.8),r)
    for i,(z,R_,h) in enumerate(((.4,.95,1.0),(.95,.76,.92),(1.45,.54,.9))):
        lathe([(0,.1),(R_*.6,.04)]+arc(R_-.08,.08,.08,-80,40,4)+[(R_*.45,h*.55),(.05,h),(0,h+.02)],M('#1F6B55',.75),(0,0,z),r,n=14,ang=60)
        if sn:lathe([(R_*.86,.2),(R_*.9,.26),(R_*.5,h*.55+.07),(.09,h+.06),(0,h+.09)],snow(),(0,0,z),r,n=14,ang=60)
    return r
def lamp(loc,rz=0,e=60):
    r=E(None,loc,(0,0,rz));cyl(.06,3.2,(0,0,1.6),M('ink',.5),r);box((.9,.08,.08),(.4,0,3.2),M('ink',.5),r,.02);lathe([(0,.18),(.12,.16),(.3,-.05),(.28,-.08),(0,-.08)],M('ink',.5),(.8,0,3.1),r);sph(.15,(.8,0,3.0),M('#FFE2A0',.3,em=1.6),r)
    if e:pt((.8,0,2.7),e,par=r,r=.2)
    return r
def env(par=None,loc=(0,0,0),rot=(0,0,0),sc=1):   # koperta leży w płaszczyźnie XY
    r=E(par,loc,rot,sc);box((1.3,.9,.1),(0,0,0),M('#FFF8EA',.55),r,.045)
    me=mesh([(-.62,.42,.055),(.62,.42,.055),(0,-.08,.055),(-.62,.42,.085),(.62,.42,.085),(0,-.08,.1)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],M('#EBDCC2',.6));add(me,'fl',r)
    cyl(.15,.07,(0,-.06,.1),M('rd',.4,coat=.4),r,n=24);return r
def coin(par=None,loc=(0,0,0),rot=(0,0,0),r_=.32):
    r=E(par,loc,rot);G=M('#FFD34A',.28,met=.55,coat=.4);cyl(r_,.1,(0,0,0),G,r,b=.03);
    for s in(-1,1):cyl(r_*.74,.02,(0,0,s*.05),M('#FFD37A',.3,met=.5),r,b=.008)
    return r
def ground(hf=None,sx=60,sy=60,n=120,cx=0,cy=0):
    f=hf or (lambda x,y:0);v=[(cx-sx/2+sx*i/n,cy-sy/2+sy*j/n,0) for j in range(n+1) for i in range(n+1)];v=[(x,y,f(x,y)) for x,y,_ in v];q=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    return add(mesh(v,q,snow(),180),'gr')
def nz(x,y,s=0):
    from mathutils import noise;return noise.noise(Vector((x,y,s*7.3)))
def hills(y=38,x0=-60,x1=60,seed=3):
    R=random.Random(seed)
    for i in range(12):
        x=x0+(x1-x0)*(i+R.random())/12;sph(1,(x,y+R.random()*16,-3),snow(),None,(9+R.random()*8,7,6+R.random()*7),36)
def road(x0,x1,w=4.2,y=0):
    box((x1-x0,w,.08),((x0+x1)/2,y,.02),M('#4B4766',.85),None,.0)
    x=x0
    while x<x1:box((1.1,.16,.02),(x,y,.07),M('#E9E2FF',.7),None,0);x+=2.4
def berm(x0,x1,y,s=1,seed=1,h=.55):
    R=random.Random(seed);x=x0
    while x<x1:
        q=.45+R.random()*.35;sph(1,(x,y+(R.random()-.5)*.3,.05),snow(),None,(q*1.35*s,q*1.05*s,(h*.75+R.random()*h*.5)*s),18);x+=q*.95*s
class Spray:   # śnieg spod pługa: stałe ziarno, tor paraboliczny
    def __init__(s,n,seed=1,life=.75,r=(.05,.16)):
        R=random.Random(seed);s.P=[(sph(1,(0,0,-9),snow(),None,n=10),R.random()*life,R.random(),R.random(),R.random(),r[0]+(r[1]-r[0])*R.random()**2) for _ in range(n)];s.life=life
    def upd(s,t,src,vel=(1.6,-3.2,3.2)):   # src(t)->punkt i kąt
        for o,t0,a,b,c,r in s.P:
            k=(t-t0)%s.life;t1=t-k;p,ang=src(t1,a);v=Vector((vel[0]*(.4+b),vel[1]*(.35+.9*c),vel[2]*(.5+.7*a)));v.rotate(Euler((0,0,ang)));q=Vector(p)+v*k+Vector((0,0,-4.9*k*k*1.3));q.z=max(q.z,.05);o.location=q;o.scale=(r*(1.15-k/s.life*.5),)*3
u=lambda t,s,d=.5:max(0,min(1,(t-s)/d))
eo=lambda k:1-(1-max(0,min(1,k)))**4
eio=lambda k:(lambda k:4*k**3 if k<.5 else 1-(-2*k+2)**3/2)(max(0,min(1,k)))
bk=lambda k:(lambda k:1+2.9*(k-1)**3+1.9*(k-1)**2)(max(0,min(1,k)))
def bnc(k):
    k=max(0,min(1,k))
    if k<1/2.75:return 7.5625*k*k
    if k<2/2.75:k-=1.5/2.75;return 7.5625*k*k+.75
    if k<2.5/2.75:k-=2.25/2.75;return 7.5625*k*k+.9375
    k-=2.625/2.75;return 7.5625*k*k+.984375
