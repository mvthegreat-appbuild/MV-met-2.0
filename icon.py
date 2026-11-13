import glob, struct, zlib, math
RES="android/app/src/main/res"
SEG=[((.22,.70),(.22,.30)),((.22,.30),(.36,.52)),((.36,.52),(.50,.30)),((.50,.30),(.50,.70)),
     ((.55,.30),(.67,.70)),((.67,.70),(.79,.30))]
HW=0.05
def dseg(px,py,a,b):
    ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy))
def make(size,kind):
    rows=[]
    for y in range(size):
        row=bytearray([0])
        for x in range(size):
            px=(x+.5)/size;py=(y+.5)/size
            d=min(dseg(px,py,a,b) for a,b in SEG)
            la=max(0,min(1,(HW-d)*size+.5))
            if kind=="fg":
                r,g,b2,al=7,17,30,la
            else:
                if kind=="round": m=1 if math.hypot(px-.5,py-.5)<=.5 else 0
                else:
                    cx=max(abs(px-.5)-(.5-.2),0);cy=max(abs(py-.5)-(.5-.2),0)
                    m=1 if math.hypot(cx,cy)<=.2 else 0
                t=py
                br,bg,bb=34+(99-34)*t,211+(102-211)*t,238+(241-238)*t
                r=br*(1-la)+7*la;g=bg*(1-la)+17*la;b2=bb*(1-la)+30*la;al=m
            row+=bytes([int(r),int(g),int(b2),int(al*255)])
        rows.append(bytes(row))
    raw=b"".join(rows)
    def ch(t,d):
        c=struct.pack(">I",len(d))+t+d
        return c+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
    return b"\x89PNG\r\n\x1a\n"+ch(b"IHDR",struct.pack(">IIBBBBB",size,size,8,6,0,0,0))+ch(b"IDAT",zlib.compress(raw,9))+ch(b"IEND",b"")
for f in glob.glob(RES+"/mipmap-*/ic_launcher*.png"):
    size=struct.unpack(">I",open(f,"rb").read()[16:20])[0]
    kind="fg" if "foreground" in f else ("round" if "round" in f else "sq")
    open(f,"wb").write(make(size,kind))
bg=RES+"/values/ic_launcher_background.xml"
open(bg,"w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#22A5EE</color>\n</resources>\n')
print("icons done")
