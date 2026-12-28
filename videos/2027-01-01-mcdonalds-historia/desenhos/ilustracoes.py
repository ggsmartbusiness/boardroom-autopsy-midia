# desenhos do short do McDonald's: python3 ilustracoes.py PASTA -> PASTA/svg.json
import json, sys
SK='#F0BE94'; INK='#241C1A'; R='#D22F27'; Y='#FFC629'; NAVY='#2C3B63'
def T(x,y,t,s=60,c=INK,r=0): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="middle" font-family="Archivo" transform="rotate({r} {x} {y})">{t}</text>'
def bg(ceu,chao,y=1270): return f'<rect width="1080" height="1920" fill="{ceu}"/><rect y="{y}" width="1080" height="{1920-y}" fill="{chao}"/>'
def limb(d,c,hx=None,hy=None): return f'<path d="{d}" stroke="{c}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' + (f'<circle cx="{hx}" cy="{hy}" r="26" fill="{SK}"/>' if hx is not None else '')
def pessoa(x,y,k=1,quem='dick',sm=1,bracos=None,sobr=0,extra=''):
    cab,roupa,calca={'dick':('#7A4A28','#FFFFFF','#4A4F5C'),'mac':('#2E2320','#FFFFFF','#5B4636'),'kroc':('#4B4643',NAVY,'#22304F')}[quem]
    b=bracos or limb('M-92 135 L-150 300',roupa,-153,314)+limb('M92 135 L150 300',roupa,153,314)
    t=f'<rect x="-86" y="410" width="76" height="210" fill="{calca}"/><rect x="10" y="410" width="76" height="210" fill="{calca}"/><rect x="-100" y="605" width="94" height="30" rx="15" fill="{INK}"/><rect x="6" y="605" width="94" height="30" rx="15" fill="{INK}"/>'
    corpo=f'<path d="M-94 108 Q0 82 94 108 L112 425 L-112 425Z" fill="{roupa}" stroke="{INK}" stroke-width="5"/>'
    if quem=='kroc': corpo+=f'<path d="M-34 95 L0 235 L34 95Z" fill="#fff"/><path d="M-11 100 H11 L15 200 L0 225 L-15 200Z" fill="{R}"/>'
    else:
        g=R if quem=='dick' else '#2F7FB8'
        corpo+=f'<path d="M0 118 L-42 96 V142Z M0 118 L42 96 V142Z" fill="{g}"/><circle cx="0" cy="118" r="10" fill="{g}"/>'
    if quem=='kroc': hair=f'<path d="M-110 6 C-122 -80 -84 -128 0 -130 C84 -128 122 -80 110 6 C100 -30 92 -62 66 -84 C20 -98 -20 -98 -66 -84 C-92 -62 -100 -30 -110 6Z" fill="{cab}"/>'
    elif quem=='mac': hair=f'<path d="M-111 0 C-128 -140 128 -140 111 0 C96 -46 60 -66 0 -66 C-60 -66 -96 -46 -111 0Z" fill="{cab}"/>'
    else: hair=f'<path d="M-111 0 C-130 -120 -60 -160 40 -142 C110 -128 122 -60 111 0 C98 -44 70 -60 40 -78 C0 -52 -70 -60 -111 0Z" fill="{cab}"/>'
    olhos=f'<circle cx="-36" cy="6" r="10" fill="{INK}"/><circle cx="36" cy="6" r="10" fill="{INK}"/><path d="M-56 {-24-sobr} L-18 {-24+sobr}M56 {-24-sobr} L18 {-24+sobr}" stroke="{INK}" stroke-width="8" stroke-linecap="round" transform="translate(0,-4)"/><path d="M-32 54 Q0 {54+sm*32} 32 54" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return f'<g class="bob"><g transform="translate({x},{y}) scale({k})">{t}{corpo}{b}<circle r="108" fill="{SK}"/>{hair}{olhos}{extra}</g></g>'
def loja(x,y,k=1,nome="McDONALD'S",arcos=True,c=R,tam=58,vao=''):
    a=''.join(f'<path d="M{p} 330 C{p} -150 {p+170} -150 {p+170} 330" fill="none" stroke="{Y}" stroke-width="26"/>' for p in (-40,390)) if arcos else ''
    listras=''.join(f'<rect x="{i*52}" y="150" width="26" height="180" fill="{c}"/>' for i in range(3))
    return f'''<g transform="translate({x},{y}) scale({k})"><rect y="150" width="520" height="180" fill="#FFF6E3" stroke="{INK}" stroke-width="6"/>{listras}<rect x="170" y="175" width="320" height="95" fill="#BFE4EE" stroke="{INK}" stroke-width="6"/><rect x="170" y="270" width="320" height="16" fill="{INK}"/>{a}<path d="M-30 60 H550 L530 155 H-10Z" fill="{c}" stroke="{INK}" stroke-width="6"/>{T(260,129,nome,tam,'#fff') if nome else vao}</g>'''
S={}
# 1. Dick na escada tirando o nome da propria lanchonete
esc='<g stroke="#8A5A2B" stroke-width="18" stroke-linecap="round"><path d="M300 700 L255 1450M470 700 L515 1450"/>'+''.join(f'<path d="M{296-i*8} {790+i*110}H{474+i*8}"/>' for i in range(6))+'</g>'
S['a_tira']=bg('#8FD0E8','#7C8B84')+f'<circle cx="900" cy="380" r="95" fill="#FFF1B8"/><g transform="translate(0,190)">{loja(110,250,1.65,nome=None,vao=T(330,129,"cDONALD&apos;S",58,"#fff"))}</g>'+esc+pessoa(385,820,.9,'dick',-.7,limb('M-92 135 L-190 40',"#fff",-198,30)+limb('M92 135 L170 260',"#fff",176,272)+T(-215,20,'M',150,'#fff',-12),-7)
# 2. Dick sem entender
S['a_como']=bg('#FFD35C','#E08A2E')+f'<circle cx="540" cy="860" r="400" fill="#FFF3CF"/>'+T(220,560,'?',300,R,-14)+T(870,520,'?',240,R,12)+pessoa(540,800,1.25,'dick',-.4,limb('M-92 135 L-190 250 L-250 150',"#fff",-255,140)+limb('M92 135 L190 250 L250 150',"#fff",255,140),-7)
# 3. os irmaos, 1948
S['a_irmaos']=bg('#F7B787','#9A6A4C')+T(540,430,'1948',230,'#fff')+loja(150,560,1.5,arcos=False)+pessoa(330,900,.98,'dick',1)+pessoa(750,900,.98,'mac',1)
# 4. o vendedor de misturadores
mix=f'<g transform="translate(250,110)"><rect x="-75" y="120" width="150" height="34" rx="8" fill="{INK}"/><rect x="-14" y="-60" width="28" height="190" fill="#8D99A3"/><rect x="-80" y="-85" width="160" height="50" rx="20" fill="#3FA796" stroke="{INK}" stroke-width="5"/>'+''.join(f'<path d="M{q-20} 0 H{q+20} L{q+14} 112 H{q-14}Z" fill="#E6EEF2" stroke="{INK}" stroke-width="5"/><path d="M{q} -36V0" stroke="{INK}" stroke-width="7"/>' for q in (-50,0,50))+'</g>'
S['a_vendedor']=bg('#A6DCCB','#4F8A7B')+f'<rect x="250" y="420" width="500" height="860" fill="#FFF6E3" stroke="{INK}" stroke-width="10"/>'+pessoa(450,800,1.15,'kroc',1,limb('M-92 135 L-160 300',NAVY,-163,314)+limb('M92 135 L150 260 L225 265',NAVY,240,266)+mix)
# 5. em todo lugar
S['a_todo']=bg('#9FD3F0','#79A95B',470)+''.join(loja(x,y,.42) for x,y in ((60,420),(430,420),(800,420),(60,650),(430,650),(800,650)))+pessoa(540,1000,1.05,'kroc',1.1,limb('M-92 135 L-190 40',NAVY,-198,28)+limb('M92 135 L190 40',NAVY,198,28))
# 6. a venda
cheque=f'<g transform="translate(540,1130) rotate(-4)"><rect x="-150" y="-62" width="300" height="124" fill="#E9F6DD" stroke="{INK}" stroke-width="6"/>{T(0,24,"$$$",74,"#3B7D3A")}</g>'
S['a_venda']=bg('#F4A7A0','#8C3B3B')+T(540,460,'1961',210,'#fff')+pessoa(165,920,.88,'mac',.2)+pessoa(400,880,.96,'dick',.1,limb('M-92 135 L-150 300',"#fff",-153,314)+limb('M92 135 L120 255',"#fff",122,262))+pessoa(800,860,1.04,'kroc',1.1,limb('M-92 135 L-215 250',NAVY,-224,256)+limb('M92 135 L150 300',NAVY,153,314))+cheque
# 7. fora do negocio
S['a_fora']=bg('#BFE3C6','#6E9E74')+loja(110,560,1.65)+pessoa(300,1000,.85,'dick',.8)+pessoa(780,1000,.85,'mac',.8)+f'<g transform="rotate(-6 540 460)"><rect x="150" y="370" width="780" height="150" rx="16" fill="#fff" stroke="{R}" stroke-width="12"/>{T(540,472,"NOT IN THE DEAL",70,R)}</g>'
# 8. placa e arcos no chao
S['a_placa']=bg('#B9C4D6','#6C737F')+loja(110,430,1.65,nome=None,arcos=False,c='#9A9A9A')+f'<g class="bob"><g transform="rotate(-7 420 1500)"><rect x="60" y="1420" width="720" height="150" fill="{R}" stroke="{INK}" stroke-width="8"/>{T(420,1526,"McDONALD&apos;S",88,"#fff")}</g></g><path d="M60 1330 C80 960 330 960 350 1330" fill="none" stroke="{Y}" stroke-width="40"/>'+pessoa(800,860,.86,'dick',-.8,None,-7)
# 9. The Big M
S['a_bigm']=bg('#F2D9A0','#A07C4A')+loja(110,480,1.65,nome='THE BIG M',arcos=False,c='#2F6DA8',tam=76)+pessoa(540,960,1.0,'dick',-.5,None,-7)
# 10. o vizinho
S['a_vizinho']=bg('#8FC9EA','#6F7B78')+loja(50,640,.82,nome='THE BIG M',arcos=False,c='#2F6DA8',tam=76)+loja(560,560,.9)+pessoa(260,1010,.82,'dick',-.4,None,-5)+pessoa(790,980,.92,'kroc',1.2,limb('M-92 135 L-150 300',NAVY,-153,314)+limb('M92 135 L190 40',NAVY,198,28))
json.dump(S,open(sys.argv[1]+'/svg.json','w'))
