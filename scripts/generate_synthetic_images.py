"""Regenerate all synthetic oral lesion images using only the standard library."""
import struct, zlib, os, random
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent/"data"/"images"
COLORS = {"dental_caries":(70,55,45),"periodontitis":(190,70,70),
 "oral_lichen_planus":(235,235,225),"oral_candidiasis":(245,245,240),
 "aphthous_stomatitis":(200,80,80),"oral_leukoplakia":(240,238,220)}
def write_png(path,w,h,rows):
    def chunk(t,d):
        c=t+d; return struct.pack(">I",len(d))+c+struct.pack(">I",zlib.crc32(c)&0xffffffff)
    raw=b"".join(b"\x00"+bytes(r) for r in rows)
    data=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw))+chunk(b"IEND",b"")
    open(path,"wb").write(data)
def main():
    random.seed(7); W=H=128; OUT.mkdir(parents=True,exist_ok=True)
    for name,col in COLORS.items():
        for v in (1,2):
            rows=[]
            for y in range(H):
                row=[]
                for x in range(W):
                    base=(218-int(0.15*y)+random.randint(-4,4),128+random.randint(-4,4),140+random.randint(-4,4))
                    row += list(col) if (x-(W//2+v*6-3))**2+(y-H//2)**2 < 26**2 else list(base)
                rows.append(row)
            write_png(OUT/f"{name}_{v}.png",W,H,rows)
    print("images regenerated")
if __name__=="__main__": main()
