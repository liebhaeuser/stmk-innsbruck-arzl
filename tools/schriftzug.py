import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
FONT='/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrechorus-mediumitalic.otf'
f=TTFont(FONT); gs=f.getGlyphSet(); cmap=f.getBestCmap(); hmtx=f['hmtx']
upm=f['head'].unitsPerEm
# einfache Paar-Unterschneidung aus GPOS (PairPos Format 1)
kern={}
try:
    for lk in f['GPOS'].table.LookupList.Lookup:
        for st in lk.SubTable:
            st=getattr(st,'ExtSubTable',st)
            if getattr(st,'LookupType',None)==2 and st.Format==1:
                for i,g1 in enumerate(st.Coverage.glyphs):
                    for pvr in st.PairSet[i].PairValueRecord:
                        v=pvr.Value1
                        if v and getattr(v,'XAdvance',None): kern[(g1,pvr.SecondGlyph)]=v.XAdvance
except KeyError: pass
def line(text,x,y,size):
    s=size/upm; pen=SVGPathPen(gs); bp=BoundsPen(gs); prev=None
    for ch in text:
        g=cmap[ord(ch)]
        if prev: x+=kern.get((prev,g),0)*s
        t=(s,0,0,-s,x,y)
        gs[g].draw(TransformPen(pen,t)); gs[g].draw(TransformPen(bp,t))
        x+=hmtx[g][0]*s; prev=g
    return pen.getCommands(), bp.bounds, x
size=float(sys.argv[1]) if len(sys.argv)>1 else 150
d1,b1,e1=line('Stadtmusikkapelle',170,170,size)
d2,b2,e2=line('Innsbruck – Arzl',240,360,size)
print('b1',[round(v) for v in b1],'b2',[round(v) for v in b2],file=sys.stderr)
W=max(b1[2],b2[2])+40; H=max(b2[3],430)+30
# Schwünge wie auf der Trommel: langer Strich links, Unterstreichung unter Zeile 1
uy=b1[3]+16
x0=b1[0]
# Unterstreichung: beginnt im Bogen unter dem S, läuft nach rechts und schwingt leicht hoch
schwung=(f'M {x0+30:.0f} {b1[3]-20:.0f} C {x0+5:.0f} {uy+2:.0f}, {x0+40:.0f} {uy+6:.0f}, {x0+120:.0f} {uy+4:.0f} '
         f'C {x0+500:.0f} {uy:.0f}, {b1[2]-120:.0f} {uy:.0f}, {b1[2]+5:.0f} {uy-28:.0f}')
# langer Strich links, von oben neben dem S schräg nach unten bis unter die zweite Zeile
strich=(f'M {x0+25:.0f} {b1[1]+5:.0f} C {x0-5:.0f} {b1[3]:.0f}, {x0-40:.0f} {b2[1]+40:.0f}, {x0-75:.0f} {b2[3]+12:.0f}')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="Stadtmusikkapelle Innsbruck-Arzl">
<title>Stadtmusikkapelle Innsbruck-Arzl</title>
<g fill="#ffffff"><path d="{d1}"/><path d="{d2}"/></g>
<g fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"><path d="{schwung}"/><path d="{strich}"/></g>
</svg>
'''
open(sys.argv[2] if len(sys.argv)>2 else '/tmp/sz.svg','w').write(svg)
