import math
ids=[2000]
def nid():
    ids[0]+=1; return f"6:{ids[0]}"
W,H=1280,520; CX=640
def solid(c): return f'<SolidColor colorValue="{c}" name="C" id="{nid()}"/>'
def lin(x1,y1,x2,y2,stops):
    return f'<LinearGradient startX="{x1}" startY="{y1}" endX="{x2}" endY="{y2}" name="G" id="{nid()}">'+''.join(f'<GradientStop colorValue="{c}" position="{p}" id="{nid()}"/>' for c,p in stops)+'</LinearGradient>'
def rad(x1,y1,x2,y2,stops):
    return f'<RadialGradient startX="{x1}" startY="{y1}" endX="{x2}" endY="{y2}" name="G" id="{nid()}">'+''.join(f'<GradientStop colorValue="{c}" position="{p}" id="{nid()}"/>' for c,p in stops)+'</RadialGradient>'
def poly(pts,r=0):
    return f'<PointsPath isClosed="true" name="P" id="{nid()}">'+''.join(f'<StraightVertex x="{x}" y="{y}"'+(f' radius="{r}"' if r else '')+f' id="{nid()}"/>' for x,y in pts)+'</PointsPath>'
def shape(name,geo,fill=None,stroke=None,x=0,y=0,sid=None,extra=''):
    f=f'<Fill name="F" id="{nid()}">{fill}</Fill>' if fill else ''
    s=f'<Stroke thickness="{stroke[0]}" cap="round" join="round" name="S" id="{nid()}">{stroke[1]}</Stroke>' if stroke else ''
    return f'<Shape x="{x}" y="{y}" name="{name}" id="{sid or nid()}">{geo}{f}{s}{extra}</Shape>'
def fsolid(c,st,ox=0,oy=0,inner=False):
    return solid(c)+f'<Feather strength="{st}" offsetX="{ox}" offsetY="{oy}"'+(' inner="true"' if inner else '')+f' name="Feather" id="{nid()}"/>'
def rect(w,h): return f'<Rectangle width="{w}" height="{h}" name="R" id="{nid()}"/>'
def ell(w,h): return f'<Ellipse width="{w}" height="{h}" name="E" id="{nid()}"/>'
def text(name,txt,size,weight,color,x,y,bind=None,ls=0,font='6:20',align='center',ox='0.5'):
    sid=nid(); al={'center':'center','left':'left','right':'right'}[align]
    ax=f'<TextStyleAxis tag="2003265652" axisValue="{weight}" name="W" id="{nid()}"/>' if weight else ''
    b=f'><DataBindContext sourcePathIds="6:1-{bind}" propertyKey="268" id="{nid()}"/></TextValueRun>' if bind else '/>'
    return (f'<Text alignValue="{al}" originX="{ox}" originY="0.5" wrapValue="noWrap" x="{x}" y="{y}" name="{name}" id="{nid()}">'
            f'<TextStylePaint fontSize="{size}" letterSpacing="{ls}" fontAssetId="{font}" name="Style" id="{sid}"><Fill name="Fill" id="{nid()}">{solid(color)}</Fill>{ax}</TextStylePaint>'
            f'<TextValueRun styleId="{sid}" text="{txt}" name="Run" id="{nid()}"'+b+'</Text>')
def rr_pts(x0,y0,x1,y1,r,n=8):
    pts=[]
    for cx,cy,a0 in [(x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)]:
        for i in range(n+1):
            a=math.radians(a0+90*i/n); pts.append((round(cx+r*math.cos(a),1),round(cy+r*math.sin(a),1)))
    return pts
def arc_path(cx,cy,R,a0,sw,n=90):
    return f'<PointsPath name="Arc" id="{nid()}">'+''.join(f'<StraightVertex x="{cx+R*math.cos(math.radians(a0+sw*i/n)):.1f}" y="{cy+R*math.sin(math.radians(a0+sw*i/n)):.1f}" id="{nid()}"/>' for i in range(n+1))+'</PointsPath>'

L=[]  # first = front
GRAY='FF9AA0A8'; INK='FF1A1C20'
# ---------- top tab
L.append(text('Marca','AMPER',13,600,GRAY,150,74,ls=4,align='left',ox='0'))
L.append(text('Placa','ABC-1D23',15,300,'FF4A4F57',1130,74,ls=1,align='right',ox='1'))
for i,s_ in enumerate(['HOJE','3M','6M','12M']):
    L.append(text('Seg'+s_,s_,14,500,INK if i==3 else GRAY,CX-105+i*70,66,ls=1.5))
L.append(f'<Node x="{CX+105}" y="66" name="Selecao" id="6:300">'+shape('Pilula',rect(58,26),solid('FFFFE32F'))+f'<DataBindContext sourcePathIds="6:1-6:6" propertyKey="13" id="{nid()}"/></Node>')
tab=[(CX-210,40),(CX+210,40),(CX+172,94),(CX-172,94)]
L.append(shape('AbaTopo',poly(tab,16),lin(0,40,0,94,[('FFCDD1D6',0),('FFEDEFF2',1)]),stroke=(1,lin(0,40,0,94,[('00FFFFFF',0),('FFFFFFFF',1)]))))
# ---------- bottom tab
L.append(text('SetaE','‹',16,400,GRAY,CX-128,477))
L.append(text('SetaD','›',16,400,GRAY,CX+128,477))
L.append(text('Perda','−5.850 em 12 meses',17,500,'FFE5252A',CX,477,bind='6:5'))
L.append(shape('AbaBaixo',poly([(CX-160,500),(CX+160,500),(CX+128,454),(CX-128,454)],14),lin(0,454,0,500,[('FFEDEFF2',0),('FFCDD1D6',1)]),stroke=(1,lin(0,454,0,500,[('FFFFFFFF',0),('00FFFFFF',1)]))))
# ---------- left disc: venda hoje + valor futuro
gx,gy=300,282
L.append(text('LH','VENDA HOJE',11,600,GRAY,gx,212,ls=3))
L.append(text('VH','58,5',60,200,INK,gx,254,bind='6:3',ls=-1))
L.append(text('UH','R$ mil',12,400,GRAY,gx,292,ls=0.5))
L.append(shape('Div',rect(120,1),lin(-60,0,60,0,[('000B0B0B',0),('330B0B0B',0.5),('000B0B0B',1)]),x=gx,y=312))
L.append(text('LF','PARADO 12 MESES',10,600,GRAY,gx,330,ls=2.5,bind='6:9'))
L.append(text('VF','52,7',30,300,'FFE5252A',gx,358,bind='6:4'))
L.append(shape('Disco',ell(232,232),rad(-35,-60,0,116,[('FFFFFFFF',0),('FFF7F8FA',0.65),('FFE6E8EC',1)]),stroke=(1.2,lin(0,-116,0,116,[('FFFFFFFF',0),('260B0B0B',1)])),x=gx,y=gy))
L.append(shape('DiscoSombra',ell(226,226),fsolid('380B0B0B',28,0,16),x=gx,y=gy))
arc=shape('ArcoH',arc_path(gx,gy,152,100,160),stroke=(3,lin(gx,gy-152,gx,gy+152,[('FFFFE32F',0),('FFFF8A1F',1)])))
arc=arc.replace('</Stroke>',f'<TrimPath end="0.8" modeValue="sequential" name="Trim" id="{nid()}"><DataBindContext sourcePathIds="6:1-6:7" propertyKey="115" id="{nid()}"/></TrimPath></Stroke>')
L.append(arc)
L.append(shape('ArcoGlow',arc_path(gx,gy,152,100,160),stroke=(9,solid('59FFD21F')+f'<Feather strength="10" name="Feather" id="{nid()}"/>')))
L.append(shape('TrilhoH',arc_path(gx,gy,152,100,160),stroke=(1.5,solid('1A0B0B0B'))))
# ---------- right: tempo parado chart (perspective plane, stepped)
P0=(900,236); N=12
pts=[P0]; x,y=P0
for i in range(N):
    x+=20; pts.append((x,y)); y+=13.5; pts.append((x,y))
stepf=lambda: f'<PointsPath name="Escada" id="{nid()}">'+''.join(f'<StraightVertex x="{a:.1f}" y="{b:.1f}" id="{nid()}"/>' for a,b in pts)+'</PointsPath>'
area=f'<PointsPath isClosed="true" name="Area" id="{nid()}">'+''.join(f'<StraightVertex x="{a:.1f}" y="{b:.1f}" id="{nid()}"/>' for a,b in pts+[(pts[-1][0],420),(P0[0],420)])+'</PointsPath>'
L.append(text('CVHoje','R$ 60.000',22,300,INK,P0[0]-6,190,bind='6:11',align='left',ox='0'))
L.append(text('CLHoje','HOJE',10,600,GRAY,P0[0]-6,212,ls=2.5,align='left',ox='0'))
L.append(text('CVFut','R$ 54.000',22,300,'FFE5252A',pts[-1][0]+6,pts[-1][1]+30,bind='6:12',align='right',ox='1'))
L.append(text('CLFut','12 MESES',10,600,GRAY,pts[-1][0]+6,pts[-1][1]+52,ls=2.5,align='right',ox='1',bind='6:13'))
L.append(shape('PontoF',ell(10,10),solid('FFFFE32F'),stroke=(2.5,solid('FFFFFFFF')),x=pts[-1][0],y=pts[-1][1]))
L.append(shape('Ponto0',ell(10,10),solid('FFFFE32F'),stroke=(2.5,solid('FFFFFFFF')),x=P0[0],y=P0[1]))
ln=shape('Linha',stepf(),stroke=(3,lin(P0[0],0,pts[-1][0],0,[('FFFFD21F',0),('FFFF9A1F',1)])))
ln=ln.replace('</Stroke>',f'<TrimPath end="1" modeValue="sequential" name="Trim" id="{nid()}"><DataBindContext sourcePathIds="6:1-6:8" propertyKey="115" id="{nid()}"/></TrimPath></Stroke>')
L.append(ln)
gl=shape('LinhaGlow',stepf(),stroke=(10,lin(P0[0],0,pts[-1][0],0,[('99FFE32F',0),('99FF9A1F',1)])+f'<Feather strength="12" name="Feather" id="{nid()}"/>'))
gl=gl.replace('</Stroke>',f'<TrimPath end="1" modeValue="sequential" name="Trim" id="{nid()}"><DataBindContext sourcePathIds="6:1-6:8" propertyKey="115" id="{nid()}"/></TrimPath></Stroke>')
L.append(gl)
L.append(shape('AreaG',area,lin(0,P0[1],0,420,[('59FFE32F',0),('00FFE32F',1)])))
# plane + grid
plane=[(870,214),(1170,232),(1186,430),(856,412)]
for i in range(1,6):
    t=i/6
    a=(plane[0][0]+(plane[1][0]-plane[0][0])*t, plane[0][1]+(plane[1][1]-plane[0][1])*t)
    b=(plane[3][0]+(plane[2][0]-plane[3][0])*t, plane[3][1]+(plane[2][1]-plane[3][1])*t)
    L.append(shape('GV',f'<PointsPath name="P" id="{nid()}"><StraightVertex x="{a[0]:.1f}" y="{a[1]:.1f}" id="{nid()}"/><StraightVertex x="{b[0]:.1f}" y="{b[1]:.1f}" id="{nid()}"/></PointsPath>',stroke=(1,solid('140B0B0B'))))
    a=(plane[0][0]+(plane[3][0]-plane[0][0])*t, plane[0][1]+(plane[3][1]-plane[0][1])*t)
    b=(plane[1][0]+(plane[2][0]-plane[1][0])*t, plane[1][1]+(plane[2][1]-plane[1][1])*t)
    L.append(shape('GH',f'<PointsPath name="P" id="{nid()}"><StraightVertex x="{a[0]:.1f}" y="{a[1]:.1f}" id="{nid()}"/><StraightVertex x="{b[0]:.1f}" y="{b[1]:.1f}" id="{nid()}"/></PointsPath>',stroke=(1,solid('140B0B0B'))))
L.append(shape('Plano',poly(plane,10),lin(0,214,0,430,[('B3FFFFFF',0),('80E9EBEF',1)]),stroke=(1,lin(0,214,0,430,[('FFFFFFFF',0),('260B0B0B',1)]))))
L.append(shape('PlanoSombra',poly(plane,10),fsolid('2E0B0B0B',26,0,16)))
# ---------- car (front view, headlights)
car=[]
car.append(text('PlacaTxt','ABC-1D23',6.5,700,INK,0,-28,ls=0.5))
car.append(shape('Placa',rect(42,12),solid('FFF7F7F5'),stroke=(0.8,solid(INK)),y=-28))
# headlights + glow (animated)
for sx in (-1,1):
    car.append(shape('Farol',poly([(sx*40,-74),(sx*86,-78),(sx*90,-70),(sx*44,-67)],2),lin(sx*40,0,sx*90,0,[('FFFFFFFF',0),('FFFFF3B0',1)])))
car.append(f'<Node y="-72" name="FarolGlow" id="6:400">'
  +shape('GE',ell(60,16),fsolid('FFFFF3C2',16),x=-66)
  +shape('GD',ell(60,16),fsolid('FFFFF3C2',16),x=66)
  +shape('FeixeE',poly([(-80,0),(-50,0),(-30,150),(-150,150)],0),lin(0,0,0,150,[('55FFF3B0',0),('00FFF3B0',1)]))
  +shape('FeixeD',poly([(50,0),(80,0),(150,150),(30,150)],0),lin(0,0,0,150,[('55FFF3B0',0),('00FFF3B0',1)]))
  +'</Node>')
car.append(shape('FiloteAmper',rect(70,2.5),solid('FFFFE32F'),y=-52))
car.append(shape('Grade',poly([(-40,-60),(40,-60),(48,-38),(-48,-38)],6),lin(0,-60,0,-38,[('FF2A2E34',0),('FF0E1013',1)])))
car.append(shape('Parachoque',poly([(-100,-36),(100,-36),(104,-10),(-104,-10)],8),lin(0,-36,0,-10,[('FF2C3036',0),('FF15171A',1)])))
car.append(shape('Reflexo',poly([(-50,-140),(-6,-140),(-40,-100),(-84,-100)],6),lin(0,-140,0,-100,[('33FFFFFF',0),('00FFFFFF',1)])))
car.append(shape('ParaBrisa',poly([(-66,-142),(66,-142),(88,-100),(-88,-100)],10),lin(0,-142,0,-100,[('FF3A4048',0),('FF0D1013',1)])))
car.append(shape('Capo',poly([(-88,-100),(88,-100),(104,-80),(-104,-80)],6),lin(0,-100,0,-80,[('FFFFFFFF',0),('FFE6E8EB',1)])))
car.append(shape('Corpo',poly([(-70,-150),(70,-150),(96,-100),(110,-76),(112,-36),(-112,-36),(-110,-76),(-96,-100)],14),
   lin(-112,0,112,0,[('FFB9BEC6',0),('FFFFFFFF',0.35),('FFFFFFFF',0.65),('FFB9BEC6',1)]),stroke=(1,solid('FFA6ACB4'))))
car.append(shape('PneuE',rect(30,26),solid('FF0E1013'),x=-80,y=0))
car.append(shape('PneuD',rect(30,26),solid('FF0E1013'),x=80,y=0))
car.append(shape('Sombra',ell(240,20),fsolid('8C0B0B0B',16),y=12))
L.append(f'<Node x="{CX}" y="350" scaleX="1.12" scaleY="1.12" name="Carro" id="6:500">'+''.join(car)+'</Node>')
# ---------- lanes + dots
for sx in (-1,1):
    L.append(shape('Pista',f'<PointsPath name="P" id="{nid()}"><StraightVertex x="{CX+sx*72}" y="150" id="{nid()}"/><StraightVertex x="{CX+sx*250}" y="452" id="{nid()}"/></PointsPath>',stroke=(1.5,lin(0,150,0,452,[('000B0B0B',0),('2E0B0B0B',0.6),('000B0B0B',1)]))))
dots=[]
for row in range(-1,25):
    y=150+row*13; hw=72+(y-150)*0.59; xs=int(hw//14)
    for c in range(-xs,xs+1):
        x=c*14+(7 if row%2 else 0)
        if abs(x)>hw: continue
        d=math.hypot(x/1.6,(y-330)); a=max(0,min(0.35,0.42-d/420))
        if a<0.04: continue
        dots.append(shape('P',ell(2.4,2.4),solid(f'{round(a*255):02X}0B0B0B'),x=x,y=y-150))
L.append(shape('Halo',ell(420,160),fsolid('B3FFFFFF',60),x=CX,y=300))
L.append(f'<Node x="{CX}" y="150" name="Pontos" id="6:600">{"".join(dots)}</Node>')
# ---------- panel shading
pts_=rr_pts(60,40,W-60,H-20,130)
L.append(shape('SombraInterna',poly(pts_),fsolid('4D0B0B0B',46,0,6,inner=True)))
L.append(shape('Perola',poly(pts_),rad(250,90,820,90,[('2EFFD6EC',0),('1FCFE3FF',0.5),('00FFFFFF',1)])))
L.append(shape('Luz',poly(pts_),rad(CX,250,CX+560,250,[('FFFFFFFF',0),('FFF1F2F4',0.45),('FFD3D7DC',0.85),('FFBFC4CB',1)])))
L.append(shape('Painel',poly(pts_),solid('FFE9EBEE'),stroke=(2,lin(0,40,0,H,[('FFFFFFFF',0),('59000000',1)]))))
L.append(shape('Fundo',rect(W,H),rad(W/2,H*0.55,W/2+900,H*0.55,[('FF2A2C30',0),('FF060708',1)]),x=W/2,y=H/2))
anims=[]
def kf(objid,prop,frames,interp=True):
    k=''.join(f'<KeyFrameDouble value="{v}"'+(f' frame="{f}"' if f else '')+((f' interpolationType="cubic" id="{nid()}"><CubicEaseInterpolator x1="0.42" x2="0.58" y2="1" id="{nid()}"/></KeyFrameDouble>') if interp else f' id="{nid()}"/>') for f,v in frames)
    return f'<KeyedObject objectId="{objid}" id="{nid()}"><KeyedProperty property="{prop}" id="{nid()}">{k}</KeyedProperty></KeyedObject>'
anims.append(('Balanço',f'<LinearAnimation duration="180" loopValue="loop" name="Balanco" id="6:800">'+kf('6:500','y',[(0,350),(90,348),(180,350)])+'</LinearAnimation>','6:800'))
anims.append(('Luz',f'<LinearAnimation duration="200" loopValue="loop" name="Luz" id="6:801">'+kf('6:400','opacity',[(0,0.25),(40,1),(150,1),(200,0.25)])+'</LinearAnimation>','6:801'))
anims.append(('Estrada',f'<LinearAnimation duration="30" loopValue="loop" name="Estrada" id="6:802">'+kf('6:600','y',[(0,163),(30,150)],False)+'</LinearAnimation>','6:802'))
layers=''
for n,_,aid in anims:
    st=nid()
    layers+=f'<StateMachineLayer name="{n}" id="{nid()}"><AnimationState animationId="{aid}" x="200" id="{st}"/><AnyState y="-120" id="{nid()}"/><ExitState x="300" y="-120" id="{nid()}"/><EntryState id="{nid()}"><StateTransition stateToId="{st}" id="{nid()}"/></EntryState></StateMachineLayer>'
out=['<Rive version="1" kind="fragment">',f'<Artboard defaultStateMachineId="6:900" viewModelId="6:1" viewModelInstanceId="6:10" clip="true" width="{W}" height="{H}" name="Painel" id="6:100">']
out+=L
out+=[a for _,a,_ in anims]
out.append(f'<StateMachine name="SM" id="6:900">{layers}</StateMachine>')
out.append('</Artboard>')
out.append('<FontAsset file="Changa.ttf" name="Changa" id="6:20"/>')
vm=[('hoje','String','6:3','58,5'),('futuro','String','6:4','52,7'),('perda','String','6:5','−5.850 em 12 meses'),('selX','Number','6:6',str(CX+105)),('fracHoje','Number','6:7','0.8'),('fracGrafico','Number','6:8','1'),('rotuloPeriodo','String','6:9','PARADO 12 MESES'),('rotuloMeses','String','6:13','12 MESES'),('hojeRS','String','6:11','R$ 60.000'),('futuroRS','String','6:12','R$ 54.000')]
out.append('<ViewModel defaultInstanceId="6:10" name="Painel" id="6:1">'+''.join(f'<ViewModelProperty{t} name="{n}" id="{i}"/>' for n,t,i,_ in vm)+
  '<ViewModelInstance exports="true" name="Default" id="6:10">'+''.join(f'<ViewModelInstance{t} propertyValue="{v}" viewModelPropertyId="{i}" id="{nid()}"/>' for n,t,i,v in vm)+'</ViewModelInstance></ViewModel>')
out.append('</Rive>')
open('painel.rml','w',encoding='utf-8').write('\n'.join(out))
