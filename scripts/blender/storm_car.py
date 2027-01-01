"""A small hatchback for the storm film, no brand: carved from three outlines (side, top, front), then cut into glass, doors, lamps. 1 unit = 1 m, nose at -y, wheels at z=0."""
import math
import numpy as np, bpy
from skimage import measure
D=bpy.data
def spl(P,n=10,close=True):
    P=np.array(P,float); m=len(P); o=[]
    for i in range(m if close else m-1):
        a,b,c,d=(P[(i+k)%m] if close else P[min(max(i+k,0),m-1)] for k in(-1,0,1,2))
        for t in np.arange(n)/n: o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def poly(P,X,Y):
    "signed distance from every grid point to a closed outline"
    A=P; B=np.roll(P,-1,0); q=np.full(X.shape,1e9); ins=np.zeros(X.shape,bool)
    for a,b in zip(A,B):
        e=b-a; L=max(e@e,1e-12); u=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/L,0,1); q=np.minimum(q,(X-a[0]-u*e[0])**2+(Y-a[1]-u*e[1])**2)
        c=(a[1]>Y)!=(b[1]>Y); ins^=c&(X<(b[0]-a[0])*(Y-a[1])/((b[1]-a[1]) if b[1]!=a[1] else 1e-12)+a[0])
    return np.where(ins,-1,1)*np.sqrt(q)
def smax(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.maximum(a,b)+h*h*k*.25
H=.009
x=np.arange(-.99,.99+H,H); y=np.arange(-2.12,2.12,H); z=np.arange(.10,1.60,H)
SIDE=spl([(-1.99,.30),(-2.03,.46),(-1.99,.66),(-1.86,.79),(-1.45,.885),(-1.02,.955),(-.86,1.02),(-.50,1.25),(-.12,1.435),(.25,1.485),(.85,1.475),(1.38,1.40),(1.62,1.27),(1.83,1.02),(1.93,.90),(1.97,.62),(1.95,.36),(1.80,.23),(0,.20),(-1.80,.22)])
TOP=spl([(0,-2.03),(.38,-2.01),(.64,-1.93),(.79,-1.72),(.855,-1.25),(.865,0),(.855,1.25),(.80,1.72),(.66,1.90),(.38,1.96),(0,1.97)],8,False); TOP=np.r_[TOP,(TOP*np.array([-1,1]))[::-1]]
FRONT=spl([(0,.19),(.70,.20),(.815,.30),(.862,.52),(.870,.70),(.845,.86),(.800,.955),(.735,1.15),(.655,1.35),(.545,1.455),(.30,1.495),(0,1.50)],8,False); FRONT=np.r_[FRONT,(FRONT*np.array([-1,1]))[::-1]]
def grids():
    s=poly(SIDE,*np.meshgrid(y,z,indexing='ij'))[None]; t=poly(TOP,*np.meshgrid(x,y,indexing='ij'))[:,:,None]; f=poly(FRONT,*np.meshgrid(x,z,indexing='ij'))[:,None,:]; return s,t,f
def smooth_grid(d): return d
def surf(G,name,d,mat,par,lo=(0,0,0)):
    v,f,_,_=measure.marching_cubes(d.astype(np.float32),0,spacing=(H,H,H)); v+=np.array([x[lo[0]],y[lo[1]],z[lo[2]]]); me=D.meshes.new(name); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); me.materials.append(mat); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); o=G.lnk(D.objects.new(name,me),par)
    m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=6; return o
def tail_lamp(G,body,TL,CR,n=4):
    "drawn on a grid four times finer, so its edge is a clean line"
    from scipy.ndimage import zoom,gaussian_filter
    T=[(.60,.78),(.66,.955),(.715,.945),(.752,.86),(.738,.77)]
    for sg in(-1,1):
        X0,X1=sorted((sg*.54,sg*.84)); ix=np.where((x>=X0)&(x<=X1))[0]; iy=np.where(y>=1.5)[0]; iz=np.where((z>=.70)&(z<=1.02))[0]
        B=gaussian_filter(body[ix[0]:ix[-1]+1,iy[0]:iy[-1]+1,iz[0]:iz[-1]+1],1.); fx,fy,fz=[np.linspace(a[q[0]],a[q[-1]],(len(q)-1)*n+1) for a,q in((x,ix),(y,iy),(z,iz))]; B=zoom(B,[len(fx)/B.shape[0],len(fy)/B.shape[1],len(fz)/B.shape[2]],order=1,grid_mode=False)
        t=poly(spl(T,8),*np.meshgrid(np.abs(fx),fz,indexing='ij'))[:,None,:]; d=smax(np.maximum(B-.003,-(B+.03)),t+.002,.02).astype(np.float32); d=gaussian_filter(d,1.5)
        v,f,_,_=measure.marching_cubes(d,0,spacing=[a[1]-a[0] for a in(fx,fy,fz)]); v+=np.array([fx[0],fy[0],fz[0]]); me=D.meshes.new('tail'); me.from_pydata(v.tolist(),[],f[:,::-1].tolist()); me.materials.append(TL); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); G.lnk(D.objects.new('tail',me),CR)
def build(G,CR,lights=True):
    mat,box,tube,area,E=G.mat,G.box,G.tube,G.area,G.empty; s,t,f=grids()
    PT=mat('paint',(.20,.022,.020),.32,coat=1.); PT.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.04; PT.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.35
    BLK=mat('blk',(.012,.012,.014),.55); RUB=mat('rub',(.016,.016,.017),.72); INN=mat('inn',(.03,.03,.034),.7); GL=mat('cgl',(.03,.045,.05),.02,coat=0); b=GL.node_tree.nodes['Principled BSDF'].inputs; b['Alpha'].default_value=.38; ALU=mat('alu',(.50,.52,.55),.28,1); CHR=mat('crm',(.75,.76,.78),.12,1)
    X,Y,Z=x[:,None,None],y[None,:,None],z[None,None,:]; body=smax(smax(s,t,.16),f,.10)
    # wheel arches with a small lip, a crease along the side, a sill
    for wy in(-1.24,1.24):
        r=np.sqrt((Y-wy)**2+(Z-.31)**2); body=np.maximum(body,-np.maximum(r-.365,.52-np.abs(X))); body=np.where((np.abs(X)>.6),body-.012*np.exp(-((r-.385)/.022)**2),body)
    body=body+.010*np.exp(-((Z-.60)/.045)**2)*(np.abs(X)>.6)*np.clip((1.5-np.abs(Y))/.3,0,1)
    # windows, drawn on the outlines
    def region(P,U,V): return poly(spl(P,6),U,V)
    sg=region([(-.66,1.005),(-.44,1.16),(-.12,1.355),(.12,1.395),(.70,1.392),(1.10,1.345),(1.32,1.22),(1.36,1.08),(1.18,1.02),(.30,1.0)],*np.meshgrid(y,z,indexing='ij'))[None]
    side=np.maximum(sg,.44-np.abs(X)); pill=np.minimum(np.abs(Y-.34+.10*(Z-1.0))-.035,1e9); side_g=side; side_h=np.maximum(side,-pill)
    fg=region([(-.60,1.02),(-.655,1.03),(-.52,1.33),(-.40,1.385),(0,1.40),(.40,1.385),(.52,1.33),(.655,1.03),(.60,1.02),(0,1.005)],*np.meshgrid(x,z,indexing='ij'))[:,None,:]
    wind=np.maximum(fg,Y+.18); rear=np.maximum(fg+.05,1.30-Y); hole=np.minimum(np.minimum(side_h,wind),rear); band=np.minimum(np.minimum(side_g-.012,wind-.012),rear-.012)
    # panel gaps: doors, bonnet, bumpers
    g=np.full((1,len(y),len(z)),9.); YY,ZZ=np.meshgrid(y,z,indexing='ij')
    for P in(((-.70,1.0),(-.72,.60),(-.66,.30)),((.34,1.0),(.345,.60),(.33,.30)),((1.16,1.03),(1.10,.86),(.95,.72),(.86,.52),(.80,.30)),((-.66,.30),(.80,.30)),((-1.62,.60),(-1.9,.63),(-2.05,.63)),((1.62,.62),(1.99,.62)),((-.78,.985),(-1.2,.90),(-1.6,.83))):
        for a,c in zip(P,P[1:]): a,c=np.array(a),np.array(c); e=c-a; u=np.clip(((YY-a[0])*e[0]+(ZZ-a[1])*e[1])/(e@e),0,1); g=np.minimum(g,np.sqrt((YY-a[0]-u*e[0])**2+(ZZ-a[1]-u*e[1])**2)[None])
    gap=np.where(np.abs(X)>.55,g,9.); body_g=body+.016*np.exp(-(gap/.0105)**2)
    # lamps, grille, plate recess
    lamp=region([(.44,.735),(.62,.76),(.78,.80),(.80,.72),(.72,.64),(.52,.625),(.42,.66)],*np.meshgrid(np.abs(x),z,indexing='ij'))[:,None,:]; lampf=np.maximum(lamp,Y+1.55); grl=region([(-.40,.40),(-.46,.33),(-.30,.27),(.30,.27),(.46,.33),(.40,.40),(.30,.46),(-.30,.46)],*np.meshgrid(x,z,indexing='ij'))[:,None,:]; grl=np.maximum(grl,Y+1.7); tail=np.maximum(region([(.60,.78),(.66,.98),(.722,.958),(.762,.86),(.748,.76)],*np.meshgrid(np.abs(x),z,indexing='ij'))[:,None,:],1.55-Y)
    shell=np.maximum(body_g,-(body+.028)); cut=np.minimum(np.minimum(hole,lampf),np.minimum(grl,tail)); surf(G,'body',np.maximum(shell,-cut),PT,CR)
    surf(G,'seal',np.maximum(np.maximum(body-.0015,-(body+.016)),np.maximum(band,-(hole+.018))),BLK,CR)
    surf(G,'glass',np.maximum(np.maximum(body+.006,-(body+.0185)),np.minimum(hole-.01,1e9)),GL,CR)
    lens=mat('lens',(.9,.93,1.),.02); lens.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.22; surf(G,'lens',np.maximum(np.maximum(body+.004,-(body+.0165)),lampf-.006),lens,CR); surf(G,'lampbed',np.maximum(np.maximum(body+.07,-(body+.083)),lampf-.03),ALU,CR)
    TL=mat('tail',(.5,.01,.01),.12,coat=1.,em=.55,ec=(1.,.03,.02)); tail_lamp(G,body,TL,CR); surf(G,'grille',np.maximum(np.maximum(body+.03,-(body+.045)),grl-.02),BLK,CR)
    for k in range(6): box((0,-1.985,.285+.03*k),(.80,.012,.007),BLK,0,par=CR)
    # inside: floor, dashboard, seats, wheel: seen through the glass
    surf(G,'liner',np.maximum(np.maximum(body+.034,-(body+.047)),np.maximum(Z-1.0,-(np.sqrt((np.abs(Y)-1.24)**2+(Z-.31)**2)-.42))),INN,CR)
    box((0,-.72,.93),(1.25,.36,.16),INN,.06,par=CR)
    for sx in(-.36,.36): box((sx,.22,.92),(.46,.13,.62),INN,.06,(math.radians(-14),0,0),CR); box((sx,.31,1.28),(.24,.09,.17),INN,.04,(math.radians(-10),0,0),CR); box((sx*1.0,.02,.62),(.48,.52,.16),INN,.06,par=CR)
    box((0,1.12,.94),(1.15,.13,.55),INN,.06,(math.radians(-14),0,0),CR); tube([(.36+.17*math.cos(a),-.42-.05*math.sin(a),1.0+.16*math.sin(a)) for a in np.linspace(0,2*math.pi,33)],.013,INN,CR)
    # wheels: tyre, five double spokes, hub
    for wy in(-1.24,1.24):
        for sx in(-1,1):
            W=E((sx*.755,wy,.31),CR); W.rotation_euler=(0,0,math.pi if sx<0 else 0)
            pr=spl([(-.09,.215),(-.10,.27),(-.085,.302),(-.05,.313),(.05,.313),(.085,.302),(.10,.27),(.09,.215)],6,True); n=64; v=[(a,r*math.cos(q),r*math.sin(q)) for q in np.linspace(0,2*math.pi,n+1)[:-1] for a,r in pr]; m=len(pr); o=G.mesh(v,[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j) for i in range(n) for j in range(m)],RUB,W); [setattr(p,'use_smooth',True) for p in o.data.polygons]
            tube([(.083,.212*math.cos(a),.212*math.sin(a)) for a in np.linspace(0,2*math.pi,49)],.012,ALU,W); box((-.02,0,0),(.02,.40,.40),BLK,.0,par=W)
            for i in range(5):
                for da in(-.13,.13): a=i*2*math.pi/5+.3; tube([(.075,.03*math.cos(a),.03*math.sin(a)),(.088,.11*math.cos(a+da),.11*math.sin(a+da)),(.082,.21*math.cos(a+da*1.1),.21*math.sin(a+da*1.1))],.013,ALU,W,[1.3,1.,1.1])
            bpy.ops.mesh.primitive_cylinder_add(radius=.034,depth=.03,location=(.085,0,0),rotation=(0,math.pi/2,0)); o=bpy.context.object; o.parent=W; o.data.materials.append(ALU)
    # mirrors, wipers, handles, plate
    import sdf
    for sx in(-1,1):
        sdf.sculpt('mir',sdf.U(.02,sdf.rbox((sx*.93,-.55,1.05),(.095,.05,.062),.04),sdf.cap((sx*.80,-.56,1.0),(sx*.90,-.55,1.03),.022,.02)),(min(sx*.7,sx*1.06),-.7,.94),(max(sx*.7,sx*1.06),-.4,1.16),.01,PT,CR)
        for hy in(.18,1.0): box((sx*(.852-.012*(hy>.5)),hy,.80),(.022,.16,.026),PT,.01,par=CR)
    for a,b_ in(((.42,-.86),(-.10,-.80)),((-.16,-.88),(-.58,-.78))): tube([(a[0],a[1],1.018),((a[0]+b_[0])/2,-.81,1.055),(b_[0],b_[1]+.02,1.055)],.007,BLK,CR)
    box((0,-2.035,.52),(.46,.012,.10),mat('pl',(.75,.75,.70),.4),.006,par=CR)
    if lights:
        HL=mat('hl',(1.,.90,.72),.5,em=90)
        for sx in(-.62,.62):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.050,location=(sx,-1.86,.70)); o=bpy.context.object; o.parent=CR; o.data.materials.append(HL); tube([(sx+.062*math.cos(a),-1.83,.70+.062*math.sin(a)) for a in np.linspace(0,2*math.pi,25)],.007,CHR,CR); area((sx,-2.06,.68),(sx*1.3,-8,.05),.16,42,(1.,.89,.68),CR)
    return PT
