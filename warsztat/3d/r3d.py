import sys,time,os
from ujecia import *
import cv2,numpy as np
from bpy_extras.object_utils import world_to_camera_view as wcv
CZ={'s1':(0,2.86),'s2':(2.86,5.46),'s3':(5.46,8.98),'s4':(8.98,11.67),'s5':(11.67,15.0),'s6':(15.0,20.41),'s7':(20.41,23.8)};FPS=24
R=S.render;R.engine='CYCLES';c=S.cycles;c.device='CPU';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transmission_bounces=0;c.caustics_reflective=False;c.caustics_refractive=False
c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.adaptive_min_samples=6;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST';c.denoising_quality='BALANCED';c.seed=1;c.use_animated_seed=False;c.sample_clamp_indirect=4;c.debug_bvh_type='STATIC_BVH' if os.environ.get('SB') else 'DYNAMIC_BVH';c.light_sampling_threshold=.03
R.use_persistent_data=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.compression=5;R.resolution_x=1080;R.resolution_y=1920
S.view_settings.view_transform=os.environ.get('VT','Khronos PBR Neutral');S.view_settings.exposure=float(os.environ.get('EX','.35'))
def zlacz(upd,dur):   # łączy części, które nie ruszają się względem siebie, w jedną siatkę (dużo szybszy render)
    O=[o for o in D.objects if o.type in('MESH','FONT','EMPTY')];ts=[dur*x for x in(.013,.11,.23,.31,.47,.52,.68,.77,.91,.985)];K_={}
    for t in ts:
        upd(t);bpy.context.view_layer.update()
        for o in O:K_.setdefault(o.name,[]).append(o.matrix_basis.copy())
    mov={n for n,m in K_.items() if any((m[0][i]-q[i]).length>1e-5 for q in m[1:] for i in range(4))}
    upd(ts[4]);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();G_={}
    for o in O:
        if o.type=='EMPTY' or 'dyn' in o:continue
        if o.name in mov and not o.children:continue
        a=o
        while a and a.name not in mov:a=a.parent
        G_.setdefault(a.name if a else '',[]).append(o)
    kill=[]
    for an,L in G_.items():
        A=D.objects.get(an) if an else None;inv=A.matrix_world.inverted() if A else Matrix();N=[]
        if len(L)<2 and an:continue
        for o in L:
            me=D.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);me.transform(inv@o.matrix_world);N.append(add(me,'z'))
        with bpy.context.temp_override(active_object=N[0],object=N[0],selected_objects=N,selected_editable_objects=N):bpy.ops.object.join()
        if A:N[0].parent=A;N[0].matrix_parent_inverse=Matrix()
        kill+=L
    kn={o.name for o in kill}
    for o in kill:
        if any(ch.name not in kn for ch in o.children_recursive):o.hide_render=True;continue
        D.objects.remove(o)
    print('obiektów po złączeniu',sum(o.type=='MESH' and not o.hide_render for o in D.objects),flush=True)
def prostokat(L,az):   # prostokąt na ekranie z tym, co się rusza, i z cieniem na ziemi
    X=[];Y=[];sd=Vector(az)
    for o in L:
        if o.hide_render or max(abs(v) for v in o.matrix_world.to_scale())<.01:continue
        for q in o.bound_box:
            p=o.matrix_world@Vector(q);P_=[p]
            if p.z>.1:k=min(p.z,7)/sd.z;P_.append(p-sd*k)
            for w in P_:
                c_=wcv(S,CAM,w)
                if c_.z>.1:X.append(c_.x);Y.append(c_.y)
    return X,Y
def film(s,upd,mv,pct,sp,a,b,out):
    W,H=round(1080*pct/100),round(1920*pct/100);SUN=[o for o in D.objects if o.type=='LIGHT' and o.data.type=='SUN'][0];az=SUN.matrix_world.to_quaternion()@Vector((0,0,1))
    A,B=CZ[s];fr=[n for n in range(math.ceil(A*FPS-1e-6),math.ceil(B*FPS-1e-6))];os.makedirs(out,exist_ok=True);prev=None;plate=None
    if mv=='auto':
        MB=[]
        def st():return {o.name:o.matrix_world.copy() for o in D.objects if o.type in('MESH','FONT')}
    M0=None
    for j,n in enumerate(fr):
        fn=f'{out}/{n:04d}.jpg';t=n/FPS-A
        if j%b!=a and 0:continue
        if os.path.exists(fn) and mv!='auto':continue
        upd(t);bpy.context.view_layer.update();t0=time.time()
        if mv!='auto':
            R.use_border=False;go('p/_%s.png'%s,pct,sp);im=cv2.imread('p/_%s.png'%s);cv2.imwrite(fn,im,[1,95])
        else:
            cur=st();bod={o.name:o.data.body for o in D.objects if o.type=='FONT'};em=[round(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value,2) for m in D.materials if m.node_tree and 'Principled BSDF' in m.node_tree.nodes]+[round(o.data.energy) for o in D.objects if o.type=='LIGHT']
            if os.path.exists(fn):
                plate=cv2.imread(fn);prev=(cur,bod,em,prostokat([D.objects[k] for k in cur],az) if 0 else None);BP={k:prostokat([D.objects[k]],az) for k in cur if k in MV_} if j else {k:prostokat([D.objects[k]],az) for k in cur};continue
            if prev is None or prev[2]!=em:box_=None
            else:
                ch=[k for k in cur if k not in prev[0] or any((cur[k][i]-prev[0][k][i]).length>1e-4 for i in range(4)) or bod.get(k)!=prev[1].get(k)]
                X=[];Y=[]
                for k in ch:
                    if k in BP:X+=BP[k][0];Y+=BP[k][1]
                    MV_.add(k);BP[k]=prostokat([D.objects[k]],az);X+=BP[k][0];Y+=BP[k][1]
                if not X:cv2.imwrite(fn,plate,[1,95]);prev=(cur,bod,em,None);continue
                m_=.03;box_=(max(0,min(X)-m_),max(0,min(Y)-m_*.6),min(1,max(X)+m_),min(1,max(Y)+m_*.6))
                if box_[2]<=box_[0] or box_[3]<=box_[1] or (box_[2]-box_[0])*(box_[3]-box_[1])>.85:box_=None
            if box_ is None:
                R.use_border=False;go('p/_%s.png'%s,pct,sp);plate=cv2.imread('p/_%s.png'%s);BP={k:prostokat([D.objects[k]],az) for k in cur}
            else:
                R.use_border=True;R.use_crop_to_border=False;R.border_min_x,R.border_min_y,R.border_max_x,R.border_max_y=box_;go('p/_%s.png'%s,pct,sp);im=cv2.imread('p/_%s.png'%s)
                x0,x1=int(box_[0]*W)+2,int(box_[2]*W)-2;y0,y1=int((1-box_[3])*H)+2,int((1-box_[1])*H)-2
                a_=np.zeros((H,W),np.float32);a_[y0:y1,x0:x1]=1;e=9;a_=cv2.blur(a_,(e,e));a_=np.clip((a_-.5)*2,0,1)
                for (c0,c1,ax) in((x0,x1,1),(y0,y1,0)):   # przy krawędzi kadru bez zanikania
                    pass
                if x0<=3:a_[y0+e:y1-e,:x0+e]=1
                if x1>=W-3:a_[y0+e:y1-e,x1-e:]=1
                if y0<=3:a_[:y0+e,x0+e:x1-e]=1
                if y1>=H-3:a_[y1-e:,x0+e:x1-e]=1
                plate=(plate*(1-a_[...,None])+im*a_[...,None]+.5).astype(np.uint8)
            cv2.imwrite(fn,plate,[1,95]);prev=(cur,bod,em,None)
        print(s,n,round(time.time()-t0,1),flush=True)
MV_=set()
def go(path,pct=100,sp=12):
    R.resolution_percentage=pct;c.samples=sp;R.filepath=path;t=time.time();bpy.ops.render.render(write_still=True);return time.time()-t
if __name__=='__main__':
    M_,s=sys.argv[1:3];t0=time.time();upd,mv=globals()[s]();zlacz(upd,CZ[s][1]-CZ[s][0]) if os.environ.get('Z','1')=='1' else 0;print('budowa',round(time.time()-t0,1),len(D.objects))
    if M_=='p':
        for i,t in enumerate(sys.argv[5:]):upd(float(t));bpy.context.view_layer.update();print(s,t,round(go(f'p/{s}_{i}.png',int(sys.argv[3]),int(sys.argv[4])),1),flush=True)

    if M_=='b':   # pomiar
        pct,sp=int(sys.argv[3]),int(sys.argv[4])
        for i in range(3):upd(1+i/24);print(s,pct,sp,round(go(f'p/b_{s}_{pct}_{sp}.png',pct,sp),1),flush=True)

    if M_=='f':film(s,upd,mv,int(sys.argv[3]),int(sys.argv[4]),0,1,sys.argv[5])
