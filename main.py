#!/usr/bin/env python3
"""One Image: Grandpa Napping Through His Own Birthday Surprise - make.fun program/v1 entry. Draws one 1024x1024 PNG to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png locally) with a pure
stdlib rasteriser. No network. No text or lettering in the picture."""

import math, os, struct, zlib
S = 2; W = H = 1024
buf = bytearray(W * S * H * S * 3)
def put(x, y, c):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3; buf[i:i+3] = bytes(c)
def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, int(x0*S)), min(W*S, int(x1*S))
    if x1 <= x0: return
    row = bytes(c) * (x1 - x0)
    for y in range(max(0, int(y0*S)), min(H*S, int(y1*S))):
        a = (y * W * S + x0) * 3; buf[a:a+len(row)] = row
def ellipse(cx, cy, rx, ry, c):
    for yy in range(int((cy-ry)*S), int((cy+ry)*S)+1):
        t = (yy/S - cy) / ry
        if abs(t) > 1: continue
        dx = rx * math.sqrt(1 - t*t)
        rect(cx-dx, yy/S, cx+dx, yy/S + 1/S, c)
def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)
def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)*S), int(max(ys)*S)+1):
        y = yy / S; xs = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y-y1) * (x2-x1) / (y2-y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]): rect(a, y, b, y + 1/S, c)
def line(x1, y1, x2, y2, w, c):
    n = max(2, int(math.hypot(x2-x1, y2-y1) * 2))
    for i in range(n+1):
        t = i / n; circle(x1+(x2-x1)*t, y1+(y2-y1)*t, w/2, c)
def paw(x, y, s, c, ang=0):
    ellipse(x, y, 16*s, 13*s, c)
    for dx, dy in ((-20,-16),(-7,-24),(7,-24),(20,-16)):
        ca, sa = math.cos(ang), math.sin(ang)
        ellipse(x+(dx*ca-dy*sa)*s, y+(dx*sa+dy*ca)*s, 7*s, 9*s, c)
def heart(cx, cy, s, c):
    circle(cx-14*s, cy-8*s, 16*s, c); circle(cx+14*s, cy-8*s, 16*s, c)
    poly([(cx-28*s, cy-2*s), (cx+28*s, cy-2*s), (cx, cy+34*s)], c)
def save():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(out, exist_ok=True)
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            acc = [0, 0, 0]
            for dy in range(S):
                base = ((y*S+dy) * W * S + x*S) * 3
                for dx in range(S):
                    i = base + dx*3
                    acc[0] += buf[i]; acc[1] += buf[i+1]; acc[2] += buf[i+2]
            raw += bytes(v // (S*S) for v in acc)
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b""))
    p = os.path.join(out, "entry.png"); tmp = p + ".tmp"
    with open(tmp, "wb") as f: f.write(png)
    os.chmod(tmp, 0o644); os.replace(tmp, p)
    print(f"wrote {p} ({len(png)} bytes, {W}x{H})")


GLYPH = {
'A':'..#...#.#.#...#######...#',
'B':'####.#...#####.#...#####.',
'C':'.###.#....#....#.....###.',
'D':'####.#...##...##...#####.',
'E':'######....####.#....#####',
'F':'######....####.#....#....',
'G':'.###.#....#.####...#.###.',
'H':'#...##...#######...##...#',
'I':'.###...#....#....#...###.',
'J':'..###....#....##...#.###.',
'K':'#...##..#.###..#..#.#...#',
'L':'#....#....#....#....#####',
'M':'#...###.###.#.##...##...#',
'N':'#...###..##.#.##..###...#',
'O':'.###.#...##...##...#.###.',
'P':'####.#...#####.#....#....',
'Q':'.###.#...##...##.#.#.##.#',
'R':'####.#...#####.#..#.#...#',
'S':'.#####.....###.....#####.',
'T':'#####..#....#....#....#..',
'U':'#...##...##...##...#.###.',
'V':'#...##...##...#.#.#...#..',
'W':'#...##...##.#.###.###...#',
'X':'#...#.#.#...#...#.#.#...#',
'Y':'#...#.#.#...#....#....#..',
'Z':'#####...#...#...#...#####',
'0':'.###.#..###.#.###..#.###.',
'1':'..#...##....#....#...###.',
'2':'.###.#...#...#...#..#####',
'3':'.###.#...#..##.#...#.###.',
'4':'...#...##..#.#.#####...#.',
'5':'######....####.....#####.',
'6':'.###.#....####.#...#.###.',
'7':'#####....#...#...#....#..',
'8':'.###.#...#.###.#...#.###.',
'9':'.###.#...#.####....#.###.',
' ':'.........................',
'.':'......................#..',
',':'.................#...#...',
"'":'..#....#.................',
'-':'..........#####..........',
'/':'....#...#...#...#...#....',
':':'.......#.........#.......',
'!':'..#....#....#.........#..',
'?':'.###.#...#...#........#..',
'&':'.##..#.#...#...#.#.#.##.#',
'(':'...#...#....#....#.....#.',
')':'.#.....#....#....#...#...',
}
def text(x, y, s, px, c, align="left"):
    w = len(s) * 6 * px - px
    if align == "center": x -= w / 2
    if align == "right": x -= w
    for ch in s.upper():
        g = GLYPH.get(ch, GLYPH[" "])
        for i, bit in enumerate(g):
            if bit == "#":
                rect(x + (i % 5) * px, y + (i // 5) * px, x + (i % 5 + 1) * px, y + (i // 5 + 1) * px, c)
        x += 6 * px


rect(0,0,1024,1024,(250,232,208)); rect(0,800,1024,1024,(186,140,96))
for x in range(0,1024,170): rect(x,800,x+5,1024,(166,122,82))
# bunting + balloons
for i in range(14):
    x=20+i*74; y=46+40*math.sin(i/2.1)
    poly([(x,y),(x+58,y+8),(x+29,y+64)],[(220,80,90),(250,190,80),(90,180,160),(130,150,230)][i%4])
for x,y,c in [(110,300,(220,80,90)),(190,240,(250,190,80)),(920,280,(90,180,160)),(845,215,(240,150,190))]:
    ellipse(x,y,56,70,c); poly([(x-10,y+68),(x+10,y+68),(x,y+86)],c); line(x,y+86,x+16,y+190,4,(150,120,100))
# family left: woman with cake, kid with party blower
def person(x,y,skin,hair,shirt,hat):
    ellipse(x,y+190,86,130,shirt)
    circle(x,y,72,skin)
    poly([(x-72,y-18),(x+72,y-18),(x,y-118)],hair)
    poly([(x-40,y-78),(x+40,y-78),(x,y-168)],hat); circle(x,y-172,16,(255,255,255))
    circle(x-26,y+2,9,(50,40,36)); circle(x+26,y+2,9,(50,40,36))
    ellipse(x,y+38,20,13,(150,80,70))
person(205,470,(246,198,160),(96,62,44),(220,110,120),(90,180,160))
line(262,630,318,668,42,(220,110,120)); ellipse(318,700,104,20,(210,214,220))
rect(238,622,398,696,(250,240,224)); rect(238,622,398,650,(240,150,175))
for i in range(5):
    x=258+i*28; rect(x,580,264+i*28,622,(120,190,230)); circle(x+3,572,9,(250,180,60))
person(150,690,(238,184,140),(60,44,36),(90,150,220),(250,190,80))
line(205,800,300,760,36,(90,150,220)); poly([(300,760),(372,742),(376,762),(306,780)],(240,150,175))
# family right: man mid-shout-whisper, girl clapping
person(830,470,(232,176,132),(70,70,76),(80,160,120),(220,80,90))
line(765,620,690,700,44,(80,160,120)); circle(682,708,30,(232,176,132))
person(885,695,(250,206,170),(150,96,58),(160,120,220),(130,150,230))
line(825,800,745,745,36,(160,120,220)); circle(738,740,26,(250,206,170))
line(930,805,985,735,36,(160,120,220)); circle(990,728,26,(250,206,170))
# grandpa asleep in armchair, centre
rect(352,470,672,880,(150,84,74)); rect(352,470,672,560,(168,98,86))
rect(322,640,412,900,(136,74,66)); rect(612,640,702,900,(136,74,66))
ellipse(512,760,150,170,(96,120,150))
line(430,820,420,950,58,(80,96,128)); line(594,820,604,950,58,(80,96,128))
ellipse(414,962,56,26,(90,62,48)); ellipse(610,962,56,26,(90,62,48))
line(410,690,352,790,52,(96,120,150)); line(614,690,672,790,52,(96,120,150))
circle(348,798,32,(246,198,160)); circle(676,798,32,(246,198,160))
circle(512,505,104,(246,198,160))
ellipse(512,585,86,58,(248,248,246))
poly([(430,455),(594,455),(560,360),(512,420),(464,360)],(248,248,246))
circle(408,500,26,(248,248,246)); circle(616,500,26,(248,248,246))
for cx in (468,556):
    for i in range(17):
        a=math.pi*(i/16); circle(cx-26+52*(i/16),492+12*math.sin(a),6,(90,70,60))
ellipse(512,528,20,15,(232,170,140))
circle(512,610,16,(150,80,70))
poly([(452,420),(548,420),(512,300)],(250,190,80)); circle(512,296,18,(220,80,90))
rect(452,420,548,444,(220,80,90))
# sleep Zs drawn as strokes, growing
for x,y,s in [(640,360,22),(700,300,32),(775,225,44)]:
    line(x,y,x+s,y,9,(110,130,180)); line(x+s,y,x,y+s,9,(110,130,180)); line(x,y+s,x+s,y+s,9,(110,130,180))
save()

