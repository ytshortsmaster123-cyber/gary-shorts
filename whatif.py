"""WHAT HAPPENS IF... : shared drawings for the show. Needs engine.py already patched by gary_v2.py.

Episode files start with:  from whatif import *; import engine as E, sys
Who is who: caption/voice ids 'n' = narrator, 'r' = any odd side character. Add more with E.VOICES and E.CC.

you(g,x,y,s,t,st,look,o,smile,brow,wide,lid,arms,legs,rot,shirt,old,neat)
    the main guy. (x,y) = neck, head centre is y-150*s, hoodie ends y+290*s. st 0..4 = fine -> wrecked.
    lid 0 open .. 1 shut. old=1 white hair. neat=1 short hair and a collared shirt (use for a real person from the past).
    default arms hang; arms=[(shoulder,elbow,hand),(shoulder,elbow,hand)], shoulders (-105,60) and (105,60).
    legs=[((-55,320),(-58,370),(-62,420)),((55,320),(58,370),(62,420))] when he stands on a floor.
room(mode) / BG(g,mode,zoom,blur): striped wallpaper room with a window. n night, d warm day, b blue day, p purple, g green.
badge(g,t,[(line_id,number),...],unit='HOURS UP',mult=24,word='DAY'): the counter at the top. Each entry starts when that line starts.
desk(g,y): table across the bottom that hides the body. bed(g,t); blanket(g,y,col); clock3(g,x,y,s,text): red LED clock.
rack(g,x,floor_y,s,t,face,o,wave,look): coat rack that can come alive. toaster(g,x,y,s,t,mad,pop).
brain(g,x,y,s,t,nap): brain character. kid(...), lab, film(g,t): sepia old-film look, call film() last, before badge.
python3 whatif.py tighten epN : after cut.py, shortens long pauses inside the narrator's lines.
Backdrops are cached by name, so give every new backdrop() its own name.
"""
from engine import *
import engine as E, sys
E.VOICES.update({'n':('liam',1.0,1.0),'r':('onyx',1.0,1.0)});E.CC.update({'n':h('ffd23f'),'r':h('9dff8a')})
HAIR=h('3b2a63')
def mix(a,b,u): return tuple(p+(q-p)*u for p,q in zip(a,b))
def you(g,x,y,s,t,st=0,look=(0,0),o=0,smile=0,brow=0,wide=1.1,lid=None,arms=None,legs=None,rot=0,shirt=None,old=0,neat=0):
    """st 0..4 = how wrecked he is"""
    c=g.c;lid=[.0,.28,.4,.12,.05][st] if lid is None else lid;sk=mix(h('ffd2ac'),h('c9c4b0'),[0,.12,.35,.6,.75][st]);hd=shirt or h('ff5d73')
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);g.ell(0,4,122,62,mix(hd,(0,0,0),.22)) if not neat else None;c.restore()
    person(g,x,y,s,rot,skin=sk,shirt=hd,pants=h('3d4a7a'),hat=False,stache=False,hair=HAIR if not old else (.9,.9,.93),look=look,o=o,smile=smile,brow=brow,wide=wide,arms=arms,legs=legs)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if not neat:
        for q in(-1,1): g.line([(q*34,46),(q*38,120)],(1,1,1),9)
        g.rr(-62,190,124,66,26,mix(hd,(0,0,0),.15),8)
    else:
        for q in(-1,1): g.poly([(q*6,60),(q*52,8),(q*84,52),(q*44,104)],(1,1,1),8)
        [g.ell(0,130+i*56,8,8,INK,0) for i in range(3)]
    c.translate(0,-7*o);c.scale(1-.02*o,1+.035*o);hc=HAIR if not old else (.9,.9,.93)
    T=[(-90,-262,-120,-330),(-40,-290,-52,-372),(14,-296,24,-384),(66,-280,96,-356),(108,-248,158,-306)]
    for i,(a,b,d,e) in enumerate(T):
        w=(.3 if neat else [.45,.7,1.0,1.25,1.5][st])*(1+.05*sin(t*9+i));d=a+(d-a)*w+(18*sin(i*3.1)*st);e=b+(e-b)*w;g.poly([(a-32,b+22),(d,e),(a+32,b+22)],hc,8);g.poly([(a-28,b+34),(a,b+4),(a+28,b+34)],hc,0)
    for q in(-1,1):
        r=42*wide;X=q*50
        if st: 
            for i in range(st): c.new_path();c.arc(X,-150+8+i*9,r+5,.35,pi-.35);c.set_source_rgba(.42,.22,.55,.75-.12*i);c.set_line_width(8);c.stroke()
        if st>=2 and lid<.9:
            for i in range(4): an=pi*(.1+.28*i)+(0 if q>0 else .2);g.line([(X+cos(an)*r*.93,-150+sin(an)*r*.9),(X+cos(an+.18)*r*.62,-150+sin(an+.18)*r*.6)],h('e8485a'),4)
        if lid>0:
            c.save();c.new_path();c.arc(X,-150,r+1,0,2*pi);c.clip();c.rectangle(X-r-5,-150-r-5,2*r+10,2*r*lid+5);c.set_source_rgb(*mix(sk,(.4,.2,.4),.18));c.fill();c.restore();yy=-150-r+2*r*lid;hw=(max(0,r*r-(yy+150)**2))**.5;g.line([(X-hw,yy),(X+hw,yy)],INK,9)
            if lid>.9: g.line([(X-r*.9,-146),(X,-146+r*.35),(X+r*.9,-146)],INK,10)
    if st>=2:
        for i in range(12): g.ell(-62+i*11,-22+10*((i*7)%4)-4*abs(i-6)*.6,4,4,h('6d5f86'),0)
    if old: 
        for q in(-1,1): g.line([(q*104,-120),(q*88,-104)],INK,5);g.line([(q*30,-226-16),(q*64,-232-12)],INK,5)
    c.restore()
MO={'n':('1b1f4b','3a3f8f'),'d':('ffcf8a','ff9a76'),'b':('6fc3e8','b5e6f2'),'p':('2a1550','6a2a8f'),'g':('0e3b3a','1f7a66')}
def room(m):
    def f(g):
        a,b=MO[m];c=g.c;p=C.LinearGradient(0,0,0,1300);p.add_color_stop_rgb(0,*h(a));p.add_color_stop_rgb(1,*h(b));c.set_source(p);c.paint();lt=m in'db'
        for i in range(7): g.rr(i*180-60,-30,90,1300,0,mix(h(b),(1,1,1) if lt else (0,0,0),.12),0)
        g.rr(90,300,300,330,16,(1,1,1) if lt else h('8f8fc9'),10);g.rr(115,325,250,280,6,h('8fdcff') if lt else h('0b0f2e'),6)
        if lt: g.ell(290,400,46,46,h('ffe45c'),6)
        else: g.ell(285,400,44,44,h('fff3c0'),6);g.ell(268,390,40,42,h('0b0f2e'),0);[g.ell(140+i*47%210,350+(i*83)%230,4,4,(1,1,1),0) for i in range(9)]
        g.line([(240,325),(240,605)],(1,1,1) if lt else h('8f8fc9'),12);g.line([(115,465),(365,465)],(1,1,1) if lt else h('8f8fc9'),12)
        g.rr(620,360,200,150,10,h('ffd23f'),9);g.text('GO TO',720,408,44,INK);g.text('BED',720,462,58,INK)
        g.rr(-40,1130,1160,900,0,mix(h(b),h('5a3a2a'),.62),10);[g.line([(-40,1130+i*110),(1120,1130+i*110)],mix(h(b),h('5a3a2a'),.8),6) for i in range(1,7)]
    return f
BG=lambda g,m,z=1.05,s=7: backdrop(g,'r'+m,room(m),s,z)
def rack(g,x,y,s,t,face=0,o=0,wave=0,look=0,blink=0):
    """y = floor"""
    c=g.c;c.save();c.translate(x,y);c.scale(s,s);W=h('8a5426')
    for q in(-1,1): g.line([(0,-60),(q*90,0)],INK,34);g.line([(0,-60),(q*90,0)],W,18)
    g.line([(0,-20),(0,-660)],INK,40);g.line([(0,-20),(0,-660)],W,22)
    for q in(-1,1): g.line([(0,-600),(q*84,-660)],INK,30);g.line([(0,-600),(q*84,-660)],W,14)
    K=h('4f7d5b');g.poly([(-60,-590),(60,-590),(140,-500),(122,-150),(-122,-150),(-140,-500)],K);g.poly([(-60,-590),(0,-470),(-26,-590)],mix(K,(0,0,0),.25),7);g.poly([(60,-590),(0,-470),(26,-590)],mix(K,(0,0,0),.25),7);g.line([(0,-470),(0,-152)],INK,8)
    for i in range(3): g.ell(26,-400+i*90,11,11,h('ffd23f'),6)
    g.limb([(-120,-500),(-176,-380),(-160,-250)],K,56)
    if wave: g.limb([(120,-500),(220,-470),(236+26*sin(t*13),-640)],K,56);g.ell(238+27*sin(t*13),-668,32,32,h('f1e4c8'))
    else: g.limb([(120,-500),(176,-380),(160,-250)],K,56)
    g.rr(-150,-700,300,34,16,h('5b3f7a'));g.poly([(-92,-694),(-78,-830),(78,-830),(92,-694)],h('5b3f7a'));g.rr(-88,-734,176,34,4,h('ffd23f'),7)
    if face:
        for q in(-1,1): 
            if blink: g.line([(q*52-26,-420),(q*52+26,-420)],INK,10)
            else: g.ell(q*52,-424,34,38*face,(1,1,1));g.ell(q*52+look*14,-420,13,15*face,INK,0)
        mouth(g,0,-330,100,o,smile=.7)
    c.restore()
def toaster(g,x,y,s,t,mad=0,pop=0):
    c=g.c;c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1): g.rr(q*58-44,-262-150*pop,88,130,20,h('e0a45c'));g.rr(q*58-28,-246-150*pop,56,100,14,h('f6d49b'),0)
    g.rr(-150,-190,300,190,46,h('cfd6e4'));g.rr(-128,-172,256,30,14,h('8e97ad'),6);g.rr(150,-140,34,20,6,INK,0);g.rr(-120,-4,60,20,6,INK,0);g.rr(60,-4,60,20,6,INK,0)
    if mad:
        for q in(-1,1): g.ell(q*52,-92,30,30,(1,1,1));g.ell(q*52-10,-86,11,11,INK,0);g.line([(q*96,-128),(q*20,-100)],INK,12)
        g.line([(-34,-34),(0,-44),(34,-34)],INK,9)
    c.restore()
def badge(g,t,A,unit='HOURS UP',mult=24,word='DAY'):
    d=None;prev=0;t0=0
    for n,v in A:
        if t>=at(n)-.05: prev=d or 0;d=v;t0=at(n)-.05;i=[a[0] for a in A].index(n)
    if d is None: return
    c=g.c;u=back((t-t0)/.22);c.save();c.translate(520,170);c.scale(.6+.4*u,.6+.4*u);col=[h('ffd23f'),h('ff9f43'),h('ff6b6b'),h('d65cff'),(1,1,1)][min(i,4)]
    g.rr(-270,-78,540,156,26,INK,0);g.rr(-258,-90,516,150,24,col,10);T=f'{word} {d}';g.text(T,-88,-14,min(112,112*6/max(6,len(T))),INK)
    n=int((prev+(d-prev)*ease((t-t0)/.7))*mult);g.text(f'{n:,}',164,-32,66,INK);g.text(unit,164,26,30,INK);c.restore()
def desk(g,y=1130): g.rr(-60,y,1200,70,8,h('c98b4a'),10);g.rr(-60,y+68,1200,1000,0,h('8a5426'),10)
def bed(g,t,kid=0):
    g.rr(120,470,840,520,60,h('7a4a2a'),12);g.rr(170,520,740,400,40,h('94603a'),8)
def blanket(g,y=980,col=h('4b7bec')):
    g.rr(60,y,960,1100,70,col,12);g.rr(60,y,960,110,50,(1,1,1),12)
    for i in range(4):
        for j in range(5): g.ell(170+i*245+(j%2)*90,y+210+j*140,30,30,mix(col,(1,1,1),.35),0)
def clock3(g,x,y,s,txt='3:00'):
    c=g.c;c.save();c.translate(x,y);c.scale(s,s);g.rr(-130,-66,260,132,26,h('2a2c44'));g.rr(-108,-46,216,92,10,h('12131f'),0);g.text(txt,0,2,84,h('ff4d5e'));c.restore()
def brain(g,x,y,s,t,nap=0):
    c=g.c;c.save();c.translate(x,y+(6*sin(t*3) if nap else 0));c.scale(s,s);P=h('ff9ec4')
    for a,b,r in((-90,0,70),(90,0,70),(-50,-60,74),(50,-60,74),(0,-20,90),(-50,40,64),(50,40,64)): g.ell(a,b,r,r*.92,P)
    for a,b,r in((-90,0,64),(90,0,64),(-50,-60,68),(50,-60,68),(0,-20,86),(-50,40,58),(50,40,58)): g.ell(a,b,r,r*.92,P,0)
    for p in([(-110,-30),(-70,-50),(-60,-10)],[(110,-30),(70,-50),(60,-10)],[(0,-120),(-14,-80),(4,-60)],[(-70,60),(-40,44),(-20,70)]): g.line(p,h('d9609a'),8)
    for q in(-1,1):
        if nap: g.line([(q*46-24,0),(q*46,14),(q*46+24,0)],INK,9)
        else: g.ell(q*46,-4,26,28,(1,1,1),7);g.ell(q*46,0,10,11,INK,0)
    g.ell(0,48,14+(6*sin(t*3) if nap else 0),12+(6*sin(t*3) if nap else 0),h('8a2040'),6)
    if nap: g.poly([(-100,-104),(100,-104),(150,-250)],h('4b7bec'));g.rr(-116,-122,232,40,20,(1,1,1));g.ell(152,-250,28,28,(1,1,1))
    c.restore()
def lab(g):
    c=g.c;c.set_source_rgb(.62,.62,.62);c.paint();g.rr(110,330,860,560,8,(.93,.93,.93),12);g.rr(110,330,860,110,8,(.25,.25,.25),10);g.text('SCIENCE FAIR 1964',540,386,84,(1,1,1))
def kid(g,x,y,s,t,look=(0,0),o=0,brow=0,smile=0,lid=.35,wide=1.1):
    you(g,x,y,s,t,3,look=look,o=o,brow=brow,smile=smile,lid=lid,wide=wide,shirt=(.82,.82,.82),neat=1)
def film(g,t):
    S=g.c.get_target();S.flush();b=np.frombuffer(S.get_data(),np.uint8).reshape(S.get_height(),S.get_stride()//4,4);y=cv2.cvtColor(b,cv2.COLOR_BGRA2GRAY);f=1+.05*sin(t*41);b[...,0]=cv2.convertScaleAbs(y,alpha=.82*f);b[...,1]=cv2.convertScaleAbs(y,alpha=.94*f);b[...,2]=cv2.convertScaleAbs(y,alpha=1.02*f);S.mark_dirty()
    i=int(t*12);[g.line([((i*(97+q*50))%1080,-10),((i*(97+q*50))%1080+4,1930)],(1,1,1),2) for q in range(2)]

def tighten(ep,keep=.24):
    import soundfile as sf,glob
    for f in sorted(glob.glob(f'studio/{ep}/n*.wav')):
        a,r=sf.read(f);q=np.sqrt(np.convolve(a**2,np.ones(960)/960,'same'))<.008;out=[];i=0;K=int(keep*r)
        while i<len(a):
            j=i
            while j<len(a) and q[j]==q[i]: j+=1
            if q[i] and j-i>K and i>0 and j<len(a): out+=[a[i:i+K//2],a[j-K//2:j]]
            else: out.append(a[i:j])
            i=j
        b=np.concatenate(out);sf.write(f,b,r);print(f,round(len(a)/r,2),'->',round(len(b)/r,2))
if __name__=='__main__' and sys.argv[1:2]==['tighten']: tighten(sys.argv[2])
