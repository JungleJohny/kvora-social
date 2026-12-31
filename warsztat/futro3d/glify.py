import json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
F='/home/claude/kvora-social/warsztat/re2/font/'
fs=[TTFont(F+f'manrope-{s}-800-normal.woff2') for s in('latin','latin-ext')]
G={}
for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZĄĆĘŁŃÓŚŹŻabcdefghijklmnopqrstuvwxyząćęłńóśźż0123456789.,&!? -':
    for f in fs:
        c=f.getBestCmap()
        if ord(ch) in c:
            gs=f.getGlyphSet();n=c[ord(ch)];p=DecomposingRecordingPen(gs);gs[n].draw(p);out=[]
            for op,a in p.value:
                if op=='qCurveTo':
                    a=list(a);assert a[-1] is not None
                    for i in range(len(a)-1):
                        q=a[i];e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);out.append(['Q',*q,*e])
                elif op=='moveTo':out.append(['M',*a[0]])
                elif op=='lineTo':out.append(['L',*a[0]])
                elif op=='curveTo':out.append(['C',*[v for z in a for v in z]])
            G[ch]=[gs[n].width/f['head'].unitsPerEm,out,f['head'].unitsPerEm];break
    else:print('brak',ch)
json.dump(G,open('glify.json','w'));print(len(G),f['head'].unitsPerEm)
