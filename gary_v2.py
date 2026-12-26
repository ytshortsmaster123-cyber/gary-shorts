import re
s=open('engine.py').read()
if 'CLAIMS DEPT' not in s:
    s+='''
# --- Gary the insurance agent (replaces the old Gary). CLAIMS DEPT
def gary(g,x,y,s,t,look=(0,0),o=0,vape=True,arms=None,rot=0,lid=.42,puff=0,brow=0,wings=False,mug=None):
    """vape/mug: holds a coffee mug. wings is ignored."""
    mug=vape if mug is None else mug;c=g.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);SK2=h('efc9a4');SH=h('eef2fb');HR=h('6b6470')
    arms=arms or [((-120,80),(-190,190),(-90,250)),((120,80),(210,150),(150,30))]
    for q in(-1,1): g.limb([(q*52,300),(q*56,370),(q*58,430)],h('4a5068'),62);g.ell(q*68,452,54,26,h('2a2630'))
    g.rr(-128,250,256,110,34,h('4a5068'));g.rr(-140,20,280,268,64,SH);g.rr(-128,262,256,26,6,h('3a2a22'),7);g.rr(-20,258,40,34,6,h('d9b13b'),6)
    g.ell(-70,214,26,18,h('b08a5a'),0);g.ell(-50,232,11,9,h('b08a5a'),0)
    g.poly([(-52,16),(0,64),(-34,92)],(1,1,1),7);g.poly([(52,16),(0,64),(34,92)],(1,1,1),7)
    g.poly([(-20,54),(20,54),(32,196),(4,228),(-28,192)],h('d8344f'),8);g.rr(-22,40,44,34,9,h('b52540'),7)
    g.rr(46,128,72,58,8,(1,1,1),6);g.rr(46,128,72,20,6,h('2f6df6'),5);g.text('GARY',82,166,24,INK)
    for a in arms: m=a[1];g.limb(list(a),SH,56);g.ell(a[2][0],a[2][1],38,36,SK2)
    g.rr(-45,-30,90,66,20,SK2,8);c.save();c.translate(0,-8*o);c.scale(1-.02*o,1+.035*o)
    for q in(-1,1): g.ell(q*140,-130,26,36,SK2)
    c.new_path();c.move_to(-120,-220);c.curve_to(-160,-60,-150,10,0,14);c.curve_to(150,10,160,-60,120,-220);c.curve_to(90,-310,-90,-310,-120,-220);c.close_path();g.fill(SK2)
    for q in(-1,1): g.poly([(q*120,-226),(q*142,-190),(q*138,-140),(q*118,-168)],HR,7)
    for i in range(26):
        a=.35+i*(2.45/25);r=1 if i%2 else .86;g.ell(cos(a)*118*r,-85+sin(a)*82*r,4,4,h('a98a78'),0)
    for i in range(-2,3): g.line([(i*20,-284+abs(i)*4),(i*34+26,-314+abs(i)*9)],HR,10)
    eyes(g,-160,52,44,look,lid=lid,skin=h('e2b88f'),bags=True,iris=h('4a7fb8'))
    for q in(-1,1): g.line([(q*18,-218+brow*14),(q*92,-222-brow*14)],HR,18)
    g.ell(0,-108,28,34,h('f2b896'),8);mouth(g,0,-45,100,o,smile=-.25);c.restore()
    if mug:
        a=arms[1][2];c.save();c.translate(a[0]+6,a[1]-30);g.ell(44,0,22,24,(0,0,0,0),16);g.rr(-34,-40,72,80,10,(1,1,1),8);g.text('NO.',2,0,36,h('d8344f'));g.ell(-14,34,20,17,SK2,7);c.restore()
    c.restore()
_grandma=grandma
def grandma(*a,**k):
    """Alive now: no wings, no halo."""
    global halo;keep=halo;halo=lambda *a,**k:None;k['wings']=False
    try:_grandma(*a,**k)
    finally:halo=keep
'''
    open('engine.py','w').write(s)
i=open('idea.py').read()
for a,b in {
"stopped time: Gary reviews the evidence before deciding":"stopped time: Gary freezes the moment to read the policy's small print",
"help desk: Kyle phones heaven's support line and Gary answers":"help desk: Kyle phones the claims line mid-disaster and Gary answers",
"job swap: Kyle is the guardian angel for a day":"job swap: Kyle does Gary's job for a day",
"sales pitch: Gary tries to sell Kyle to another angel":"sales pitch: Gary tries to sell Kyle's policy to a rival company",
"replay booth: two bored angels commentate":"replay booth: two sports commentators call it live",
"dead Grandma;":"Grandma, alive and furious;","a very polite devil":"a very polite burglar","an HR angel":"a cheerful HR lady",
"Death, on his lunch break":"a lifeguard who is scared of water","the previous guardian angel, in a neck brace":"Kyle's last insurance agent, in a neck brace",
"a haunted house":"a mattress showroom","a ghost tour":"a walking tour where everyone is lost","a silent retreat":"a silent disco",
"puts his CV on a gravestone":"puts his CV on a birthday cake","keeps score at a funeral":"keeps score at a baby shower"}.items():
    if a in i: i=i.replace(a,b)
open('idea.py','w').write(i)
bad=re.findall(r"[^;\"]*\b(?:angel|devil|demon|heaven|hell|death|ghost|haunted|church|pray|soul|halo|priest|god)\w*[^;\"]*",i,re.I)
print('patched; leftovers:',bad)
