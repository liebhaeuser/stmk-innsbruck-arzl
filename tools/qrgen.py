# Kleiner QR-Code-Generator (Byte-Modus, Fehlerkorrektur M), nach dem Verfahren von Project Nayuki
import sys
ECC_CW_M=[None,10,16,26,18,24,16,18,22,22,26,30,22,22,24,24,28,28,26,26,26]
BLOCKS_M=[None,1,1,1,2,2,4,4,4,5,5,5,8,9,9,10,10,11,13,14,16]
def raw_modules(v):
    r=(16*v+128)*v+64
    if v>=2:
        n=v//7+2; r-=(25*n-10)*n-55
        if v>=7: r-=36
    return r
def data_cw(v): return raw_modules(v)//8 - ECC_CW_M[v]*BLOCKS_M[v]
def rs_div(deg):
    res=[0]*(deg-1)+[1]; root=1
    for _ in range(deg):
        for j in range(len(res)):
            res[j]=mul(res[j],root)
            if j+1<len(res): res[j]^=res[j+1]
        root=mul(root,2)
    return res
def mul(x,y):
    z=0
    for i in range(7,-1,-1):
        z=(z<<1)^((z>>7)*0x11D); z^=((y>>i)&1)*x
    return z
def rs_rem(data,div):
    res=[0]*len(div)
    for b in data:
        f=b^res.pop(0); res.append(0)
        for i,c in enumerate(div): res[i]^=mul(c,f)
    return res
def encode(text):
    data=text.encode('utf-8')
    for v in range(1,21):
        cap=data_cw(v)*8; ccbits=8 if v<10 else 16
        if 4+ccbits+len(data)*8<=cap: break
    bits=[]
    def app(val,n): bits.extend((val>>i)&1 for i in range(n-1,-1,-1))
    app(4,4); app(len(data),ccbits)
    for b in data: app(b,8)
    app(0,min(4,cap-len(bits)))
    app(0,(8-len(bits)%8)%8)
    pad=0xEC
    while len(bits)<cap: app(pad,8); pad^=0xEC^0x11
    cw=[int(''.join(map(str,bits[i:i+8])),2) for i in range(0,len(bits),8)]
    nb=BLOCKS_M[v]; ecl=ECC_CW_M[v]; raw=raw_modules(v)//8
    nshort=nb-raw%nb; shortlen=raw//nb
    div=rs_div(ecl); blocks=[]; k=0
    for i in range(nb):
        dat=cw[k:k+shortlen-ecl+(0 if i<nshort else 1)]; k+=len(dat)
        e=rs_rem(dat,div)
        if i<nshort: dat=dat+[None]
        blocks.append(dat+e)
    final=[]
    for i in range(len(blocks[0])):
        for j,b in enumerate(blocks):
            if i!=shortlen-ecl or j>=nshort: final.append(b[i])
    return v,final
def build(text):
    v,cw=encode(text); n=v*4+17
    M=[[False]*n for _ in range(n)]; F=[[False]*n for _ in range(n)]
    def setf(x,y,d): M[y][x]=d; F[y][x]=True
    for i in range(n): setf(6,i,i%2==0); setf(i,6,i%2==0)
    def finder(x,y):
        for dy in range(-4,5):
            for dx in range(-4,5):
                d=max(abs(dx),abs(dy)); xx,yy=x+dx,y+dy
                if 0<=xx<n and 0<=yy<n: setf(xx,yy,d not in (2,4))
    finder(3,3); finder(n-4,3); finder(3,n-4)
    if v>1:
        num=v//7+2; step=26 if v==32 else (v*4+num*2+1)//(num*2-2)*2
        pos=[6]+[n-7-i*step for i in range(num-1)][::-1]
        for i in range(num):
            for j in range(num):
                if (i==0 and j==0) or (i==0 and j==num-1) or (i==num-1 and j==0): continue
                for dy in range(-2,3):
                    for dx in range(-2,3): setf(pos[i]+dx,pos[j]+dy,max(abs(dx),abs(dy))!=1)
    def fmt(mask,draw=True):
        data=(0<<3)|mask  # ECL M = 0b00
        rem=data
        for _ in range(10): rem=(rem<<1)^((rem>>9)*0x537)
        bits=(data<<10|rem)^0x5412
        g=lambda i:(bits>>i)&1==1
        for i in range(6): setf(8,i,g(i))
        setf(8,7,g(6)); setf(8,8,g(7)); setf(7,8,g(8))
        for i in range(9,15): setf(14-i,8,g(i))
        for i in range(8): setf(n-1-i,8,g(i))
        for i in range(8,15): setf(8,n-15+i,g(i))
        setf(8,n-8,True)
    fmt(0)
    if v>=7:
        rem=v
        for _ in range(12): rem=(rem<<1)^((rem>>11)*0x1F25)
        bits=v<<12|rem
        for i in range(18):
            b=(bits>>i)&1==1; a=n-11+i%3; c=i//3
            setf(a,c,b); setf(c,a,b)
    i=0; right=n-1
    while right>=1:
        if right==6: right=5
        for vert in range(n):
            for j in range(2):
                x=right-j; up=((right+1)&2)==0; y=n-1-vert if up else vert
                if not F[y][x] and i<len(cw)*8:
                    M[y][x]=((cw[i>>3]>>(7-(i&7)))&1)==1; i+=1
        right-=2
    masks=[lambda x,y:(x+y)%2==0,lambda x,y:y%2==0,lambda x,y:x%3==0,lambda x,y:(x+y)%3==0,
           lambda x,y:(x//3+y//2)%2==0,lambda x,y:x*y%2+x*y%3==0,lambda x,y:(x*y%2+x*y%3)%2==0,lambda x,y:((x+y)%2+x*y%3)%2==0]
    def apply(m):
        for y in range(n):
            for x in range(n):
                if not F[y][x] and masks[m](x,y): M[y][x]=not M[y][x]
    def penalty():
        p=0
        for grid in (M,[list(r) for r in zip(*M)]):
            for row in grid:
                run=1
                for k in range(1,n):
                    if row[k]==row[k-1]:
                        run+=1
                        if run==5: p+=3
                        elif run>5: p+=1
                    else: run=1
                s=''.join('1' if c else '0' for c in row)
                p+=40*(s.count('10111010000')+s.count('00001011101'))
        for y in range(n-1):
            for x in range(n-1):
                if M[y][x]==M[y][x+1]==M[y+1][x]==M[y+1][x+1]: p+=3
        dark=sum(sum(r) for r in M); total=n*n
        k=(abs(dark*20-total*10)+total-1)//total-1; p+=k*10
        return p
    best=None
    for m in range(8):
        apply(m); fmt(m); p=penalty()
        if best is None or p<best[0]: best=(p,m)
        apply(m)
    apply(best[1]); fmt(best[1])
    return M
def svg(M,color='#1f2f4f',q=4):
    n=len(M); d=''.join(f'M{x+q} {y+q}h1v1h-1z' for y in range(n) for x in range(n) if M[y][x])
    s=n+2*q
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}" shape-rendering="crispEdges" role="img" aria-label="QR-Code für die Überweisung"><rect width="{s}" height="{s}" fill="#fff"/><path fill="{color}" d="{d}"/></svg>\n'
if __name__=='__main__':
    base=['BCD','002','1','SCT','RZTIAT22310','Stadtmusikkapelle Innsbruck/Arzl','AT593631000000225888']
    P={'qr-spende':'\n'.join(base+['','','','Spende Stadtmusikkapelle Innsbruck-Arzl']),
       'qr-instrumentenkarussell':'\n'.join(base+['EUR40.00','','','Instrumentenkarussell'])}
    for k,t in P.items():
        M=build(t); open(f'img/{k}.svg','w').write(svg(M)); print(k,len(M))
