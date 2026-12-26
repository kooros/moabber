import math,os,subprocess,html
from PIL import Image
K='#2a2a2a';B='#0078ff';O='#e8710a';G='#8a929c';LB='#e3f0ff';LO='#fdeedd';LG='#e9ecf0';BG='#f7f9fb'
def T(x,y,s,sz=21,c=K,a='middle',w=600): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}" font-weight="{w}" dominant-baseline="central">{html.escape(s)}</text>'
def R(x,y,w,h,f='#fff',c=K,sw=3,r=8): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>'
def P(d,c=K,sw=3,f='none',x=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def W(*p,c=K,sw=3): return P('M'+' L'.join(f'{x} {y}' for x,y in p),c,sw)
def D(x,y,c=K,r=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def C(x,y,r,f='#fff',c=K,sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>'
def A(*p,c=K,sw=4):
    (x0,y0),(x,y)=p[-2:];a=math.atan2(y-y0,x-x0);u,v=math.cos(a),math.sin(a);bx,by=x-13*u,y-13*v
    return W(*p[:-1],(bx,by),c=c,sw=sw)+f'<path d="M{x} {y}L{bx-8*v:.1f} {by+8*u:.1f}L{bx+8*v:.1f} {by-8*u:.1f}Z" fill="{c}"/>'
def X(x,y,w,h,s,k='b',sz=21):
    f,c={'b':(LB,B),'o':(LO,O),'g':(LG,K),'w':('#fff',K)}[k];L=s.split('|')
    return R(x,y,w,h,f,c)+''.join(T(x+w/2,y+h/2+(i-(len(L)-1)/2)*(sz+4),l,sz) for i,l in enumerate(L))
def FET(x,y,h=25,c=B): return P(f'M{x} {y-h}V{y-9}H{x-11}M{x} {y+h}V{y+9}H{x-11}M{x-11} {y-15}V{y+15}M{x-18} {y-11}V{y+11}M{x-18} {y}H{x-28}',c,3)
def HF(x,y,c=O): return P(f'M{x-25} {y}H{x-9}V{y-11}M{x+25} {y}H{x+9}V{y-11}M{x-15} {y-11}H{x+15}M{x-11} {y-18}H{x+11}M{x} {y-18}V{y-27}',c,3)
def CAP(x,y1,y2,c=K):
    m=(y1+y2)/2;return P(f'M{x} {y1}V{m-5}M{x} {y2}V{m+5}M{x-15} {m-5}H{x+15}M{x-15} {m+5}H{x+15}',c,3)
def IND(x,y,n=4,r=8,c=O): return P(f'M{x} {y}'+''.join(f'a{r} {r} 0 0 1 {2*r} 0' for _ in range(n)),c,4)
def BAT(x,y1,y2):
    m=(y1+y2)/2;return P(f'M{x} {y1}V{m-12}M{x} {y2}V{m+12}M{x-18} {m-12}H{x+18}M{x-9} {m-4}H{x+9}M{x-18} {m+4}H{x+18}M{x-9} {m+12}H{x+9}')
def F(fn,a,b,n=200): return [(round(a+(b-a)*i/n,1),round(fn(a+(b-a)*i/n),1)) for i in range(n+1)]
def AX(x,y,w,h): return A((x,y),(x,y-h),sw=3)+A((x,y),(x+w,y),sw=3)
def GR(s=22): return ''.join(P(f'M{i} 0V330','#f6d5cf',1) for i in range(0,441,s))+''.join(P(f'M0 {i}H440','#f6d5cf',1) for i in range(0,331,s))
def CH(ls): # 2x2 snake chain
    pos=[(20,45),(245,45),(245,195),(20,195)];k='gbbo'
    s=''.join(X(*p,175,90,l,q) for p,l,q in zip(pos,ls,k))
    return s+A((195,90),(243,90))+A((332,135),(332,193))+A((245,240),(197,240))
S={}
def add(f,k,t,b): S[f+'_'+k]=(t,b)
# 1 traction
add('traction_inverter','A','System architecture: battery, SiC inverter, motor, ASIL D control',
 X(12,40,110,80,'HV|battery','g')+X(165,40,120,80,'SiC|inverter','o')+X(328,40,100,80,'E-motor','g')+A((122,80),(163,80),c=O,sw=6)+A((285,80),(326,80),c=O,sw=6)
 +X(150,165,150,48,'Gate driver')+A((225,165),(225,122),c=B)+X(110,250,230,55,'Control · ASIL D')+A((225,250),(225,215),c=B)+A((378,120),(378,278),(342,278),c=B))
b=W((30,50),(320,50),sw=4)+W((30,280),(320,280),sw=4)+BAT(35,50,280)+CAP(90,50,280)
for i,x in enumerate((165,235,305)):
    y=140+i*25;b+=W((x,50),(x,70))+FET(x,95)+W((x,120),(x,210))+FET(x,235)+W((x,260),(x,280))+D(x,y,O)+W((x,y),(355 if i==1 else 362,y),c=O)
S0=b+C(390,165,37,LO,O)+T(390,165,'M',30)+T(230,24,'3-phase SiC bridge',21)
add('traction_inverter','B','Schematic: three-phase two-level SiC bridge',S0)
# 2 multilevel
def stair(x):
    v=math.sin((x-40)/360*2*math.pi)*2;return 165-round(v)*52
add('multilevel_inverter','A','Waveform: stepped multi-level output against its sine reference',
 ''.join(P(f'M40 {165+i*52}H405',LG,2) for i in range(-2,3))+W(*F(stair,40,400,720),c=B,sw=5)+W(*F(lambda x:165-math.sin((x-40)/360*2*math.pi)*104,40,400),c=O,sw=4)+T(300,30,'Multi-level output',21)+AX(40,300,385,280))
b=W((40,30),(230,30),sw=4)+W((40,300),(230,300),sw=4)+CAP(70,30,165)+CAP(70,165,300)+D(70,165)+W((70,165),(150,165))+D(150,165)
b+=W((230,30),(230,36))+FET(230,61)+W((230,86),(230,107))+FET(230,132)+W((230,157),(230,173))+FET(230,198)+W((230,223),(230,244))+FET(230,269)+W((230,294),(230,300))
b+=W((230,97),(150,97),(150,106))+FET(150,131,c=O)+W((150,156),(150,174))+FET(150,199,c=O)+W((150,224),(150,233),(230,233))+D(230,97)+D(230,233)+D(230,165)+A((230,165),(330,165),c=O)+T(375,165,'Phase',22)
b+=T(26,30,'+',26)+T(26,300,'−',26)+T(40,165,'0',22)+T(350,60,'3-level',24)+T(350,90,'ANPC',24)
add('multilevel_inverter','B','Schematic: textbook 3-level ANPC phase leg',b)
# 3 soft
b=''
for y,l,o in((135,'Hard',1),(280,'Soft',0)):
    b+=W((85,y),(425,y),sw=2)+T(44,y-40,l,23)
    if o: b+=P(f'M190 {y}L235 {y-85}L280 {y}Z',O,0,'#f8b98a')+W((95,y-85),(190,y-85),(280,y),(415,y),c=B,sw=5)+W((95,y),(190,y),(280,y-85),(415,y-85),c=O,sw=5)
    else: b+=W((95,y-85),(150,y-85),(225,y),(415,y),c=B,sw=5)+W((95,y),(250,y),(325,y-85),(415,y-85),c=O,sw=5)
b=b.replace(P('M190 135L235 50L280 135Z',O,0,'#f8b98a'),P('M190 135L235 92L280 135Z',O,0,'#f8b98a'))
add('multilevel_softswitching_inverter','A','Waveform: hard switching loss against zero-loss soft switching',b+T(120,28,'V',24,B)+T(395,28,'I',24,O)+T(238,28,'Loss overlap',20)+T(238,310,'No overlap',20))
b=W((45,40),(330,40),sw=4)+W((45,295),(330,295),sw=4)+CAP(60,40,167)+CAP(60,167,295)+D(60,167)+W((60,167),(80,167))+HF(105,167)+W((130,167),(140,167))+HF(165,167)+W((190,167),(200,167))+IND(200,167,4,7)+W((256,167),(400,167))
b+=W((290,40),(290,75))+FET(290,100)+W((290,125),(290,210))+FET(290,235)+W((290,260),(290,295))+D(290,167)+W((290,65),(330,65))+CAP(330,65,135)+W((330,135),(290,135))+W((290,200),(330,200))+CAP(330,200,270)+W((330,270),(290,270))+A((380,167),(425,167),c=O)+T(228,195,'Lr',21,O)+T(150,110,'Auxiliary',20,O)+T(392,140,'Phase',20)
add('multilevel_softswitching_inverter','B','Schematic: generic resonant-pole soft switching (not your patent)',b)
# 4 obc
add('obc','A','System architecture: grid, EMI filter, PFC, DC/DC, battery',T(107,24,'AC grid',20)+CH(['EMI|filter','PFC','DC/DC','HV|battery'])+T(220,310,'Non-isolated OBC',21))
b=C(45,165,27)+P('M31 165q7 -16 14 0t14 0')+W((45,138),(45,110),(75,110))+IND(75,110)+W((139,110),(200,110))+W((45,192),(45,225),(180,225))+P('M190 225a10 10 0 0 1 20 0')+W((180,225),(190,225))+W((210,225),(280,225))
b+=W((200,40),(385,40),sw=4)+W((200,295),(385,295),sw=4)
for x in(200,280): b+=W((x,40),(x,55))+FET(x,80)+W((x,105),(x,235 if x==280 else 215))+FET(x,260)+W((x,285),(x,295))
b=b.replace('M190 225a10 10 0 0 1 20 0','M180 225H190a10 10 0 0 1 20 0')
b=b.replace(W((200,105),(200,215)),W((200,105),(200,235)))
b+=D(200,110)+D(280,225)+CAP(335,40,295)+BAT(385,40,295)+T(45,85,'AC',22)+T(415,130,'DC',22)
add('obc','B','Schematic: totem-pole PFC front end',b)
# 5 dcdc
add('dcdc','A','System architecture: HV bus to LV supply with closed-loop control',
 X(12,60,115,85,'HV bus','g')+X(165,60,115,85,'DC/DC','o',24)+X(318,60,110,85,'LV|loads','g')+A((127,102),(163,102),c=O,sw=6)+A((280,102),(316,102),c=O,sw=6)+X(135,215,175,70,'Control +|diagnostics')+A((222,215),(222,147),c=B)+A((373,145),(373,250),(312,250),c=B))
add('dcdc','B','Schematic: synchronous half-bridge converter',
 W((45,45),(180,45),sw=4)+W((45,290),(400,290),sw=4)+BAT(50,45,290)+CAP(110,45,290)+W((180,45),(180,75))+FET(180,100)+W((180,125),(180,210))+FET(180,235)+W((180,260),(180,290))+D(180,165)+W((180,165),(215,165))+IND(215,165,4,10)+W((295,165),(400,165))+CAP(330,165,290)+R(388,195,24,60,'#fff')+W((400,165),(400,195))+W((400,255),(400,290))+T(255,130,'L',24,O)+T(400,140,'Vout',22)+T(75,24,'Vin',22))
# 6 body
b=X(135,20,170,58,'CAN / LIN','g')+A((220,80),(220,108),c=B)+X(135,110,170,65,'Body ECU')
for x,l in((12,'Lighting'),(158,'Heater'),(304,'Trailer')): b+=A((220,175),(220,205),(x+62,205),(x+62,240),c=O) if x!=158 else A((220,175),(220,240),c=O)
for x,l in((12,'Lighting'),(158,'Heater'),(304,'Trailer')): b+=X(x,242,124,58,l,'o')
add('body_electronics','A','System architecture: vehicle bus, body ECU, loads',b)
b=R(50,40,340,235,'#1f6f54','#154c3a',4,14)+''.join(C(x,y,8,BG,'#d9b64a',4) for x in(72,368) for y in(62,253))
b+=''.join(W((150+i*14,145),(150+i*14-30,110),(120+i*14,85),c='#6fc3a3',sw=3)+W((265,155+i*12),(300,155+i*12),c='#6fc3a3') for i in range(6))
b+=''.join(W((161+i*14,217),(161+i*14,248),c='#d9b64a',sw=6) for i in range(8))+R(155,140,110,75,K,'#111',3,4)+T(210,177,'MCU',26,'#fff')
b+=R(105,55,130,32,'#c9ced6','#555',3,3)+T(170,71,'CAN',20)+''.join(R(300,y,52,34,K,'#111',2,3)+W((352,y+17),(385,y+17),c='#d9b64a',sw=6) for y in(105,150,195))+R(120,245,200,50,'#d5d9df','#555',3,5)+''.join(R(132+i*23,258,12,24,'#555','#555',1,2) for i in range(8))
add('body_electronics','B','Hardware: ECU board with MCU, CAN and load drivers',b)
# 7 emc
b=X(12,40,90,75,'DC|source','g',20)+X(325,40,103,75,'Inverter','o')+W((102,77),(325,77),sw=5)+C(270,77,20,'none',B,5)+A((270,97),(270,210),(248,210),c=B)+P('M246 165V255L165 210Z',B,4,LB)+T(218,210,'−A',22)+W((165,210),(135,210),(135,165),c=B,sw=4)+CAP(135,120,165,B)+A((135,120),(135,80),c=B)+T(320,165,'Sense',21,B)+T(75,180,'Inject',21,B)+T(210,295,'Active EMI filter',22)
add('emc_filter','A','Schematic: sense, amplify and inject cancellation loop',b)
f1=lambda x:215-90*math.exp(-((x-130)/22)**2)-120*math.exp(-((x-215)/16)**2)-75*math.exp(-((x-305)/20)**2)-8*math.sin(x/4)+(x-50)*.08
f2=lambda x:f1(x)+(275-f1(x))*.42
add('emc_filter','B','Spectrum sketch: noise with and without the filter (illustrative)',AX(45,290,380,265)+W(*F(f1,50,405),c=O,sw=4)+W(*F(f2,50,405),c=B,sw=4)+P('M50 135H180V150H405',K,3,x='stroke-dasharray="10 8"')+T(362,128,'Limit',21)+T(290,45,'Filter off',21,O)+T(362,172,'Filter on',21,B)+T(230,310,'Frequency',19))
# 8 ecg
add('ecg','A','System architecture: electrodes, analog front end, ADC, MCU',CH(['Electrodes','Analog|front end','ADC','MCU +|display'])+T(220,310,'Portable ECG',21))
def ecg(x,y=190,s=1):
    t=((x-20)%200)/200;g=lambda m,w,a:a*math.exp(-((t-m)/w)**2);return y-s*(g(.2,.035,18)-g(.355,.012,16)+g(.385,.014,135)-g(.415,.013,38)+g(.63,.055,32))
add('ecg','B','Signal: ECG trace on chart paper with P, QRS and T',GR()+W(*F(ecg,20,420,800),c=K,sw=4)+T(60,150,'P',24,B)+T(97,32,'QRS',24,B)+T(147,135,'T',24,B))
# 9 eeg
b=P('M105 63L125 38L145 63',K,4,'#fff')+C(125,165,105,'#fff',K,4)
E=[(95,95),(155,95),(60,135),(125,130),(190,135),(75,195),(125,180),(175,195),(100,238),(150,238)]
b+=''.join(D(x,y,B,10) for x,y in E)+A((182,74),(278,74),c=B)
for y,l in((40,'Low-noise|AFE'),(130,'ADC'),(220,'DSP')): b+=X(280,y,148,68,l,'b' if y<200 else 'o')
b+=A((354,108),(354,128))+A((354,198),(354,218))+T(125,305,'Multi-channel',21)
add('eeg','A','System: scalp electrodes to front end, ADC and DSP',b)
b=''
for i in range(6):
    y=40+i*48;q=i*1.7;b+=T(34,y,f'Ch{i+1}',20)+W(*F(lambda x:y+9*math.sin(x/(6+i%3*2)+q)+7*math.sin(x/3.1+q*2)*math.sin(x/60+q)+5*math.sin(x/17+q),70,425,400),c=[B,K][i%2],sw=3)
add('eeg','B','Signal: multi-channel EEG traces',b)
# 10 laundry
b=X(145,125,150,75,'Controller')
for x,y,l,k in((12,20,'HMI','g'),(298,20,'Door lock','g'),(12,240,'Motor drive','o'),(298,240,'Valves +|heater','o')):
    w=130;b+=X(x,y,w,65,l,k,20)
b+=A((77,85),(77,150),(143,150),c=B)+A((363,85),(363,150),(297,150),c=B)+A((145,178),(77,178),(77,238),c=O)+A((295,178),(363,178),(363,238),c=O)
add('laundry_controller','A','System architecture: controller, HMI, interlock, motor, valves',b)
b=R(30,20,230,290,LG,K,4,14)+W((30,75),(260,75))+R(48,35,85,26,LB,B)+C(190,48,11)+C(228,48,11)+C(145,190,85,'#fff',K,5)+C(145,190,62,LB,B,4)+P('M85 200q15 -14 30 0t30 0t30 0t31 0A62 62 0 0 1 85 200Z',B,3,'#a9d0ff')+C(145,190,8,K)
b+=X(305,25,123,55,'HMI')+X(305,135,123,60,'Control')+X(305,245,123,60,'Motor','o')+A((305,52),(262,52),c=B)+A((366,80),(366,133),c=B)+A((366,195),(366,243),c=O)+A((305,275),(262,275),c=O)
add('laundry_controller','B','Machine view: drum, HMI, control and motor',b)
# 11 autoclave
b=T(38,62,'Set',21)+A((12,95),(58,95))+C(80,95,20)+T(80,94,'Σ',24)+A((100,95),(138,95))+X(140,60,95,70,'PID','b',25)+A((235,95),(283,95),c=O)+X(285,50,140,90,'Steam|chamber','o')+X(140,215,190,65,'P · T · level|sensors','g')+A((355,140),(355,248),(332,248),c=B)+A((140,248),(80,248),(80,117),c=B)+T(102,132,'−',26)
add('autoclave','A','Control loop: PID with pressure, temperature and level feedback',b)
add('autoclave','B','Process: sterilization cycle profile (illustrative)',P('M130 45H290V280H130Z','none',0,LO)+AX(50,280,375,260)+P('M55 265L80 235L95 255L130 85H290L330 235L355 262H405',O,6)+P('M50 85H130',G,3,x='stroke-dasharray="7 7"')+T(88,62,'121 °C',20)+T(210,60,'Sterilize',23)+T(95,305,'Heat',20)+T(210,305,'Hold',20)+T(350,305,'Dry',20))
# 12 diffusion
b=R(35,50,220,225,'#fff',K,4,12)+P('M37 165H253V262Q253 273 243 273H47Q37 273 37 262Z',B,0,'#a9d0ff')+R(35,145,220,22,'#d8b48a','#8a5a22',3,2)
b+=''.join(D(x,y,B,6) for x,y in((65,195),(105,225),(145,195),(190,230),(220,195),(80,250),(160,250),(95,115),(190,120)))+A((145,215),(145,85),c=B,sw=6)+R(115,34,60,30,LO,O)
b+=W((175,48),(355,48),(355,85),c=O,sw=4)+X(290,85,135,60,'Sensor','o')+A((357,145),(357,193))+X(290,195,135,75,'ADC +|calibration','b',19)+T(145,303,'Water diffusion cell',21)
add('diffusion','A','Instrument: diffusion cell cross-section with sensing chain',b)
b=AX(50,280,375,255)+''.join(D(60+i*30,round(270-190*(1-math.exp(-i/3.2))+(6 if i%2 else -6),1),O,7) for i in range(12))+W(*F(lambda x:270-190*(1-math.exp(-(x-60)/96)),60,410),c=B,sw=5)+T(255,38,'Uptake',22)+T(235,306,'Time',21)+T(330,170,'Fitted curve',21,B)
add('diffusion','B','Data: diffusion uptake curve with fit (illustrative)',b)
# 13 3d
b=X(20,25,115,60,'Laser','o')+X(305,25,115,60,'Camera')+P('M160 235V165L220 135L280 165V235L220 262Z',K,4,'#fff')+P('M160 165L220 192L280 165M220 192V262')+W((90,87),(215,163),c='#e02020',sw=4)+A((225,163),(350,87),c=B)+f'<ellipse cx="220" cy="272" rx="120" ry="24" fill="none" stroke="{K}" stroke-width="4"/>'+A((330,295),(385,295),c=O)+A((330,295),(275,295),c=O)+D(220,163,'#e02020',7)+T(60,300,'2-axis',21)
b=b.replace(f'<ellipse cx="220" cy="272" rx="120" ry="24" fill="none"',f'<ellipse cx="220" cy="272" rx="120" ry="24" fill="none"')
b=f'<ellipse cx="220" cy="258" rx="120" ry="28" fill="{LG}" stroke="{K}" stroke-width="4"/>'+b.replace(f'<ellipse cx="220" cy="272" rx="120" ry="24" fill="none" stroke="{K}" stroke-width="4"/>','')
b=b.replace(T(60,300,'2-axis',21),T(150,306,'2-axis stage',21))
add('3d_measurement','A','System: laser triangulation over a two-axis stage',b)
def pj(u,v):
    z=95*math.exp(-((u-.5)**2+(v-.5)**2)*11);return(round(250+(u-v)*170,1),round(140+(u+v)*78-z,1))
b=''
for i in range(13):
    b+=W(*[pj(i/12,j/24) for j in range(25)],c=B,sw=2)+W(*[pj(j/24,i/12) for j in range(25)],c=B,sw=2)
b+=''.join(D(*pj(i/6,j/6),O,4) for i in range(7) for j in range(7))+A((35,285),(35,225),sw=4)+A((35,285),(85,308),sw=4)+A((35,285),(85,262),sw=4)+T(35,208,'Z',21)+T(102,310,'X',21)+T(102,258,'Y',21)+T(225,30,'3D surface scan',22)
add('3d_measurement','B','Data: reconstructed 3D surface with sample points',b)

here=os.path.abspath('.').replace('\\','/')
def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 330" width="440" height="330" font-family="Arial,Helvetica,sans-serif"><rect width="440" height="330" fill="{BG}"/>{b}</svg>'
ks=list(S)
for k in ks: open(f'options/{k}.svg','w',encoding='utf-8').write(svg(S[k][1]))
open('sheet.html','w',encoding='utf-8').write('<meta charset=utf-8><style>*{margin:0}svg{position:absolute}</style>'+''.join(svg(S[k][1]).replace('<svg ',f'<svg style="left:{i%4*440}px;top:{i//4*330}px" ',1) for i,k in enumerate(ks)))
rows=-(-len(ks)//4)
subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless=new','--disable-gpu','--hide-scrollbars',f'--user-data-dir={here}/.chrome','--force-device-scale-factor=2',f'--window-size=1760,{rows*330+300}',f'--screenshot={here}/sheet.png',f'file:///{here}/sheet.html'],capture_output=True,timeout=90)
im=Image.open('sheet.png').convert('RGB');print(im.size,len(ks))
for i,k in enumerate(ks):
    x,y=i%4*880,i//4*660;im.crop((x,y,x+880,y+660)).save(f'options/{k}.jpg',quality=92)
im.crop((0,0,3520,660*4)).resize((1760,1320)).save('c1.png');im.crop((0,660*4,3520,660*rows)).resize((1760,(rows-4)*330)).save('c2.png')
import json;json.dump({k:S[k][0] for k in ks},open('titles.json','w'))
