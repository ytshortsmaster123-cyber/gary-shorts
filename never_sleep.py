"""Example episode: What if you never slept again? Copy the technique, never the content."""
from whatif import *
import engine as E, sys
MARKS=[('n2',1),('n4',2),('n6',3),('n8',4),('n9',11)]
def s1(g,t,k):
    BG(g,'n');c=g.c;z=1.25-.2*ease(k/1.1);c.save();c.translate(540,760);c.scale(z,z);c.translate(-540,-760);bed(g,t);rack(g,985,1130,.95,t)
    th=ease((k-.55)/.4)
    if k<.55: g.rr(330,560,420,220,70,(1,1,1),10)
    you(g,540,850,1.18,t,0,wide=1.25,brow=-.5,smile=.5 if k>.9 else 0,arms=[((-105,60),(-215,90),(-240,-60)),((105,60),(215,90),(250,-60 if k<.55 else -140))],look=(0,0))
    blanket(g)
    if .55<=k<1.2: c.save();c.translate(780-560*th,620-160*th);c.rotate(-5*th);w=1-.45*th;c.scale(w,w);g.rr(-160,-80,320,160,56,(1,1,1),10);c.restore()
    c.restore();clock3(g,540,1196,1.1,'3:00' if int(t*2)%2 else '3 00')
def s2(g,t,k):
    BG(g,'d',1.05+.02*sin(t*2));c=g.c;w=.06*sin(t*2.6);rack(g,975,1130,.85,t);c.save();c.translate(540,1100);c.rotate(w);c.translate(-540,-1100);p=t>at('n2')+.7
    you(g,480,800,1.12,t,1,look=(.7,.7),smile=.8,brow=-.4,arms=[((-105,60),(-210,160),(-120,250)),((105,60),(230,10),(236,-60))]);c.restore()
    g.rr(-60,1120,1200,70,8,h('c98b4a'),10);g.rr(-60,1188,1200,900,0,h('8a5426'),10)
    c.save();c.translate(740,1000);g.rr(-150,90,330,34,10,h('9aa3b8'));g.poly([(-120,92),(150,92),(190,-90),(-80,-90)],h('c6cede'));g.poly([(-98,76),(134,76),(166,-74),(-62,-74)],h('5fd0ff'),6);c.restore()
    X,Y=480+236*1.12+40,800-60*1.12+10;c.save();c.translate(X,Y);c.rotate(1.9 if p else .3);g.rr(-46,-60,92,150,14,h('ffb02e'),9);g.text('OJ',0,20,60,(1,1,1),12);g.poly([(-46,-60),(46,-60),(30,-96),(-30,-96)],(1,1,1),8);c.restore()
    if p: g.line([(X+70,Y+30),(X+84,Y+120),(X+66,1010)],INK,40);g.line([(X+70,Y+30),(X+84,Y+120),(X+66,1010)],h('ffb02e'),24);[g.ell(X+30+i*26,1010-24*abs(sin(t*15+i*2)),12,12,h('ffb02e'),6) for i in range(4)]
def s2b(g,t,k):
    BG(g,'d',1.2);c=g.c;w=.05*sin(t*3);D=int(6+12*abs(sin(t*2)))
    you(g,300,930,1.15,t,1,look=(.8,0),o=.7,smile=.3,brow=-.7,rot=w,arms=[((-105,60),(-200,170),(-140,280)),((105,60),(210,120),(200,-10))])
    u=ease(k/.25);c.save();c.translate(740+500*(1-u),760);c.rotate(-.06);g.rr(-230,-330,460,640,50,h('2d3250'),14);g.rr(-180,-270,360,240,22,h('c8f27a'),9);v=.10*ease((k-.2)/.7);g.text(f'{v:.2f}',0,-150,170,INK)
    g.text('LEGAL LIMIT',0,34,56,(1,1,1));g.text('0.08',0,120,110,h('ffd23f'));r=v>.08;g.rr(-150,205,300,74,30,h('ff4d5e') if r and int(t*6)%2 else h('5a2234'),8);g.text('DRUNK' if r else '...',0,243,52,(1,1,1));c.restore();g.rr(-60,1200,1200,70,8,h('c98b4a'),10);g.rr(-60,1268,1200,900,0,h('8a5426'),10)
def s3(g,t,k):
    BG(g,'b',1.1);c=g.c;off=t>at('n4')+1.6;b=at('n5')-.1
    if t<b:
        you(g,540,1010,1.75,t,2,look=(0,0),o=.55 if not off else .35,smile=0,brow=.2,lid=.3 if not off else .12)
        # window into the skull
        g.ell(540,520,236,150,h('2a1430') if off else h('ffe9b0'),14)
        if not off: glow(g,540,500,200,(1,1,.7,.8))
        c.save();c.new_path();c.save();c.translate(540,520);c.scale(1,.633);c.arc(0,0,229,0,2*pi);c.restore();c.clip();brain(g,530,556,.74,t,nap=off)
        if off: [g.text('Z',670+i*32,500-i*34-10*sin(t*4+i),50+i*16,(1,1,1),10,.1) for i in range(3)]
        c.restore()
    else:
        q=t-end('n5')+.18;u=ease(q/.13);d=0 if q<0 else u;rack(g,980,1130,.85,t);you(g,540,800+170*d,1.25,t,2,lid=0,wide=1.25,look=(0,0),rot=.05*sin(k*3)*(1-d),brow=0,arms=[((-105,60),(-210,190),(-190,270)),((105,60),(210,190),(190,270))])
        g.rr(-60,1130,1200,70,8,h('c98b4a'),10);g.rr(-60,1198,1200,900,0,h('8a5426'),10);g.poly([(300,950),(780,950),(700,1140),(380,1140)],h('ff7a59'),12);g.ell(540,952,240,44,(1,1,1),10);[g.ell(400+i*52,948+8*(i%2),24,14,h('e0a45c'),6) for i in range(6)]
        if q>0:
            for i in range(14):
                a=-pi*(.08+.84*i/13);v=520*(q)-0;R=140+900*min(q,.45);X=540+cos(a)*R;Y=930+sin(a)*R*.8+1500*q*q;g.ell(X,Y,22,20,(1,1,1) if i%3 else h('e0a45c'),7)
def s4(g,t,k):
    c=g.c;w=at('r1')-.15
    if t<at('n7')-.1:
        BG(g,'p',1.1+.03*sin(t*3));e=at('n6')+1.15;f=ease((t-e)/.25);rack(g,800,1260,1.12,t,face=f,look=-1,blink=f>0 and int((t-e)*10)==4);you(g,290,820,1.12,t,3,legs=[((-55,320),(-58,370),(-62,420)),((55,320),(58,370),(62,420))],look=(.95,-.1) if t>e+.3 else (0,0),wide=1.1 if t<e+.4 else 1.35,smile=-.2,brow=-.3 if t>e else .2,o=.0 if t<e+.4 else .5)
    else:
        BG(g,'p',1.35);glow(g,540,760,800,(.7,.3,1,.55));rack(g,540,1570,1.5,t,face=1,o=talk(t,'r'),wave=t>w-.2,look=0)
def s5(g,t,k):
    c=g.c;b=at('r2')-.12;d=end('r2')+.08
    if t<b:
        BG(g,'g',1.15);rack(g,760,1230,1.12,t,face=1,look=-.8);you(g,330,880,1.15,t,4,look=(.8,0),smile=.9,brow=-.3,arms=[((-105,60),(-200,170),(-140,280)),((105,60),(230,40),(300,70))]);g.rr(-60,1140,1200,64,8,h('c98b4a'),10);g.rr(-60,1202,1200,900,0,h('8a5426'),10)
        for X in(330,700): g.rr(X-44,1050,88,96,12,(1,1,1),9);g.ell(X,1052,42,12,h('6b3f1d'),6)
    elif t<d: 
        BG(g,'g',1.35);rack(g,760,1620,1.6,t,face=1,look=-1,o=talk(t,'r'));you(g,190,930,1.35,t,4,look=(.9,-.2),wide=1.35,brow=-.5,smile=0)
    else:
        BG(g,'g',1.4);z=1+.25*(t-d);glow(g,540,900,700,(1,.35,.3,.6));c.save();c.translate(540,1000);c.scale(z,z);toaster(g,0,60,2.0,t,mad=1,pop=0 if t<d+.55 else back((t-d-.55)/.15));c.restore();g.rr(-60,1120,1200,900,0,h('8a5426'),10)
def s6(g,t,k):
    backdrop(g,'lab',lab,3,1.0+.03*k);c=g.c
    g.text('DO NOT',250,540,86,INK);g.text('SLEEP',250,640,104,INK);g.rr(700,480,240,320,6,(1,1,1),8)
    for i in range(11): v=(i+1)/11;g.rr(716+i*19,790-280*v*ease((k-.3-i*.05)/.3),14,280*v*ease((k-.3-i*.05)/.3)+1,0,(.3,.3,.3),0)
    kid(g,480,960,1.15,t,look=(0,0),smile=.3,brow=.1);g.rr(-60,1180,1200,900,0,(.4,.4,.4),10);film(g,t)
    if t>at('n10')+.1: u=back((t-at('n10')-.1)/.2);c.save();c.translate(540,1235);c.scale(u+.01,u+.01);g.rr(-330,-52,660,104,14,h('ffd23f'),10);g.text('RANDY GARDNER, AGE 17',0,2,62,INK);c.restore()
def s7(g,t,k):
    c=g.c;backdrop(g,'lab2',lambda q:(q.c.set_source_rgb(.55,.55,.55),q.c.paint()),0,1);N=[100,93,86,79,72,65];a=at('n11')+.55;st=(end('n12')-.35-a)/5;i=max(-1,min(5,int((t-a)/st)));f=t>at('n13')-.1
    kid(g,540,1040,1.3 if not f else 1.3+.1*(t-at('n13')),t,look=(0,-.5) if not f else (.0,0),o=.6 if (0<=i and (t-a)%st<.16 and t<a+st*5+.2) else 0,lid=.35 if not f else .15,wide=1.1 if not f else 1.3,smile=0 if not f else .1,brow=.2 if not f else -.6)
    g.rr(-60,1230,1200,900,0,(.4,.4,.4),10);film(g,t)
    if i>=0 and not f:
        p=back(((t-a)-i*st)/.12) if i<5 or t<a+st*5+.2 else 1;col=(1,1,1) if i<5 else h('ff4d5e');g.text(str(N[i]),540,470,300*max(.3,p),col,40)
    if f: [g.ell(540+(q-1)*110,500,26,26,(1,1,1),12) for q in range(1+int((t-at('n13'))*3)%3)]
def s8(g,t,k):
    wake=t>at('n14')+(end('n14')-at('n14'))*.62;BG(g,'n' if not wake else 'd');bed(g,t);c=g.c
    you(g,540,850,1.18,t,0 if wake else 2,lid=0 if wake else 1,smile=1 if wake else .1,brow=-.6 if wake else 0,wide=1.15,o=0 if wake else .25+.25*sin(t*4),shirt=(.82,.88,1),arms=[((-105,60),(-215,20),(-230,-170)),((105,60),(215,20),(230,-170))] if wake else None);blanket(g)
    if not wake: [g.text('Z',740+i*56,640-i*90-14*sin(t*4+i),90+i*36,(1,1,1),18,.12) for i in range(3)]
    hrs=int(14*ease(k/(max(.1,(at('n14')-shot(8))+1.0))));clock3(g,540,1196,1.1,f'{hrs} HRS')
def s9(g,t,k):
    BG(g,'n');c=g.c;z=1.02+.23*cl(k/(TL['end']-shot(9)))**1.5;c.save();c.translate(540,760);c.scale(z,z);c.translate(-540,-760);bed(g,t);rack(g,985,1130,.95,t);g.rr(330,560,420,220,70,(1,1,1),10);b=int(k*30)
    you(g,540,850,1.18,t,1,lid=0 if not 24<b<28 else 1,wide=1.25,smile=-.5,brow=-.4,old=1,shirt=(.82,.88,1),look=(0,0));blanket(g,col=h('6b5b95'));c.restore();clock3(g,540,1196,1.1,'3:00' if int(t*2)%2 else '3 00')
SHOTS=[
(s1,.02,[('n1','n','What if you never slept again?',.1)],.25),
(s2,.1,[('n2','n',"Day one. You're basically drunk.",.1)],.12),
(s2b,.05,[('n3','n','24 hours awake hits you like being over the legal limit.',.1)],.2),
(s3,.08,[('n4','n','Day two. Your brain starts taking naps without telling you.',.15),('n5','n','Just a few seconds. With your eyes open.',.05)],.5),
(s4,.1,[('n6','n',"Day three. You see things that aren't there.",.2),('n7','n','Say hi to the coat rack.',.15),('r1','r','Sup.',.1)],.35),
(s5,.1,[('n8','n','Day four. Now you trust the coat rack.',.15),('r2','r',"Don't trust the toaster.",.05)],1.0),
(s6,.1,[('n9','n','Day eleven. A real kid made it this far.',.12),('n10','n','Randy Gardner. 17. For a science fair.',.1)],.2),
(s7,.08,[('n11','n','They had him count down from 100 by sevens.',.15),('n12','n','He stopped at 65.',.35),('n13','n','He forgot what he was doing.',.1)],.45),
(s8,.15,[('n14','n','Then he slept 14 hours and woke up fine.',.1)],.35),
(s9,.3,[('n15','n',"But 40 years later, he couldn't sleep.",.1)],.35),
]
def _w(f): return lambda g,t,k:(f(g,t,k),badge(g,t,MARKS))
SHOTS=[((_w(a[0]) if 0<i<8 else a[0]),)+a[1:] for i,a in enumerate(SHOTS)]
def sound(x):
    from audio import tone,noise,dec,cat,add,sweep
    S=shot;x.voice();x.fx('whoosh',.55,.8,-.4)
    for n in('n2','n4','n6','n8','n9'): x.fx('thud',at(n)-.05,.9);x.fx('ding',at(n),.35)
    q=S(1)+.95
    while q<S(2)-.1: x.fx('pop',q,.18,.4);q+=.09
    x.fx('whoosh',S(2),.5,.5);x.fx('beep',S(2)+.85,.8,.3);x.fx('beep',S(2)+1.05,.8,.3)
    x.fx('snap',at('n4')+1.6,.9);x.fx('splat',end('n5')-.1,1.3);x.fx('thud',end('n5')-.1,1.0)
    x.fx('boing',at('n6')+1.15,.8,.4);x.fx('pop',S(5),.5);d=end('r2')+.08;x.fx('thud',d,1.1);x.fx('snap',d+.55,1);x.fx('ding',d+.57,.9)
    a=at('n11')+.55;st=(end('n12')-.35-a)/5
    for i in range(6): x.fx(tone(880-60*i if i<5 else 300,.12 if i<5 else .4,18 if i<5 else 6)*.4,a+i*st,.8)
    x.fx('ding',at('n14')+(end('n14')-at('n14'))*.62,.9)
    for i in range(8): x.fx(tone(1500,.03,90)*.3,S(9)+.1+i*.5,.6)
    x.music('sneaky',.05,S(1)-.02,seed=901,g=.8);x.music('bossa',S(1),S(4)-.05,seed=902,g=.9);x.music('spooky',S(4),d-.02,seed=903,g=.9);x.music('lounge',S(6),at('n13')-.1,seed=904,g=.8);x.music('bossa',S(8),end('n14')+.2,seed=902,g=.8);x.music('spooky',S(9),TL['end']-.05,seed=903,g=.7)
if __name__=='__main__': run(SHOTS,sound,'NeverSleep.mp4',sys.argv[1:])
