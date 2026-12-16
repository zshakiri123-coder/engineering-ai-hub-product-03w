"""Generate an opaque 1024px engineering QA app icon with stdlib only."""
from pathlib import Path
import json, struct, zlib, math
root = Path(__file__).parent / "SiteControl" / "Assets.xcassets"
icon = root / "AppIcon.appiconset"
icon.mkdir(parents=True, exist_ok=True)
(root / "Contents.json").write_text(json.dumps({"info":{"author":"xcode","version":1}}))
(icon / "Contents.json").write_text(json.dumps({"images":[{"filename":"AppIcon.png","idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}))
n = 1024
rows = bytearray()
def segment(x,y,a,b,c,d,w):
    t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2)))
    return (x-a-t*(c-a))**2+(y-b-t*(d-b))**2 <= w*w
for y in range(n):
    rows.append(0)
    for x in range(n):
        k=y/n
        color=(int(17+9*k),int(47+17*k),int(70+20*k))
        # Plan drawing: three structural columns, foundation and roof beam.
        if 210<=x<=814 and (292<=y<=326 or 710<=y<=744): color=(139,209,222)
        if 322<=y<=710 and any(abs(x-c)<=20 for c in (258,512,766)): color=(139,209,222)
        if 350<=x<=674 and 405<=y<=649: color=(23,83,101)
        if segment(x,y,389,527,478,615,24) or segment(x,y,478,615,643,452,24): color=(246,194,91)
        rows.extend(color)
def chunk(tag,data):
    return struct.pack(">I",len(data))+tag+data+struct.pack(">I",zlib.crc32(tag+data)&0xffffffff)
(icon/"AppIcon.png").write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",n,n,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(rows,9))+chunk(b"IEND",b""))
