# Final concept drawings. Every measurement comes from layout.py, so both floors and the 3D model always agree.
from PIL import Image, ImageDraw, ImageFont
import os, layout as L
S, MX, MY = 26, 190, 210
W, HH = 90*S+2*MX, 60*S+MY+330
TINT = dict(core="#ddd8ea", rec="#f7ead9", cafe="#fbe3c3", kit="#f3cfae", elec="#d5d1e6", wc="#dcebf6", walk="#fdf8e4", climb="#f6c9bc",
            shared="#faf0b4", u5="#cfe8cc", baby="#fadbe5", party="#f9d3dc", office="#e8e4d9", shoes="#f4e6cf", art="#d9e3f7")
GX = [("A",8.5),("B",21),("C",33),("D",41.5),("E",51),("F",57.6),("G",68.6),("H",85)]; GY = [("1",10),("2",22.5),("3",37.5),("4",55)]
F = lambda n, b=True: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", n)
class D:
    def __init__(s, title, sub):
        s.im = Image.new("RGB", (W, HH), "white"); s.d = ImageDraw.Draw(s.im)
        s.d.text((MX, 26), title, font=F(50), fill="#111"); s.d.text((MX, 88), sub, font=F(28, False), fill="#444")
    def p(s, x, y): return (MX+(90-x)*S, MY+(60-y)*S)                    # the sub road (x = 0) is on the right, seen from the main road
    def bb(s, x0, y0, x1, y1): (a, b), (c, e) = s.p(x0, y0), s.p(x1, y1); return [min(a, c), min(b, e), max(a, c), max(b, e)]
    def rect(s, x0, y0, x1, y1, fill=None, line=None, w=2): s.d.rectangle(s.bb(x0, y0, x1, y1), fill=fill, outline=line, width=w)
    def line(s, a, b, col="#222", w=2): s.d.line([s.p(*a), s.p(*b)], fill=col, width=w)
    def text(s, x, y, t, n=20, col="#111", b=True): s.d.multiline_text(s.p(x, y), t, font=F(n, b), fill=col, anchor="mm", align="center")
    def arrow(s, pts, col, w=8):
        q = [s.p(*a) for a in pts]; s.d.line(q, fill=col, width=w, joint="curve"); (a, b), (c, e) = q[-2:]
        k = ((c-a)**2+(e-b)**2)**.5; u, v = (c-a)/k, (e-b)/k; r = w*2.1
        s.d.polygon([(c+u*r*1.3, e+v*r*1.3), (c-v*r, e+u*r), (c+v*r, e-u*r)], fill=col)
    def dash(s, a, b, col="#b9b9b9", w=2):
        (x0, y0), (x1, y1) = s.p(*a), s.p(*b); k = ((x1-x0)**2+(y1-y0)**2)**.5; t = 0
        while t < k: e = min(t+14, k); s.d.line([(x0+(x1-x0)*t/k, y0+(y1-y0)*t/k), (x0+(x1-x0)*e/k, y0+(y1-y0)*e/k)], fill=col, width=w); t += 24
    def grid(s):
        for n, x in GX: s.dash((x, 0), (x, 60)); s.bub(s.p(x, 0)[0], MY-42, n)
        for n, y in GY: s.dash((0, y), (90, y)); s.bub(MX+90*S+46, MY+(60-y)*S, n)
    def bub(s, x, y, t): s.d.ellipse([x-21, y-21, x+21, y+21], outline="#8a2b2b", width=3, fill="white"); s.d.text((x, y), t, font=F(24), fill="#8a2b2b", anchor="mm")
    def walls(s, segs):
        for ax, c, a, b, k in segs:
            P = ((c, a), (c, b)) if ax == "x" else ((a, c), (b, c)); t = .3
            box = (c-t, a-t, c+t, b+t) if ax == "x" else (a-t, c-t, b+t, c+t)
            if k == "wall": s.rect(*box, fill="#2b2b2b")
            elif k == "low": s.line(*P, "#8d6e3f", 7)
            elif k == "net": s.dash(*P, "#c0392b", 7)
        for ax, c, a, b, k in segs:
            P = ((c, a), (c, b)) if ax == "x" else ((a, c), (b, c)); box = (c-.32, a, c+.32, b) if ax == "x" else (a, c-.32, b, c+.32)
            if k in ("door", "gate"): s.rect(*box, fill="#2e9e5b")
            elif k == "exit": s.rect(*box, fill="#d6201f")
            elif k == "window": s.rect(*box, fill="#7cc4ee", line="#2b6f99", w=2)
    def stairs(s, up):
        for i in range(11): y = 22.9+i*1.0; s.line((33.3, y), (41.2, y), "#555", 2)
        s.line((37.25, 22.5), (37.25, 33), "#222", 6)
        if up: s.arrow([(35.2, 23.4), (35.2, 35.3), (39.3, 35.3), (39.3, 24.6)], "#c2185b", 6); s.text(35.2, 36.7, "UP 22 steps", 17)
        else: s.arrow([(39.3, 23.4), (39.3, 35.3), (35.2, 35.3), (35.2, 24.6)], "#c2185b", 6); s.text(37.2, 36.7, "DOWN 22 steps", 17)
        s.rect(33, 22.5, 41.5, 37.5, line="#c2185b", w=5)
    def lift(s): s.rect(33.9, 10.9, 38.6, 15.6, line="#444", w=3); s.line((33.9, 10.9), (38.6, 15.6), "#888"); s.line((33.9, 15.6), (38.6, 10.9), "#888"); s.rect(35, 12.4, 37.5, 14.1, fill="#ddd8ea"); s.text(36.25, 13.25, "LIFT", 19)
    def rooms(s, rs, skip=("lift", "stairs"), shift={}):
        for i, lab, x0, y0, x1, y1, c in rs: s.rect(x0, y0, x1, y1, fill=TINT[c])
        s.grid()
        for r in rs:
            if r[0] in skip or not r[1]: continue
            a = L.area(r) - (42.25 if r[0] == "reception" else 0); dx, dy = shift.get(r[0], (0, 0)); big = a > 300
            s.text((r[2]+r[4])/2+dx, (r[3]+r[5])/2+dy, r[1]+f"\n{a:.0f} sq ft", 28 if big else 19 if a > 60 else 16)
    def dims(s):
        y = MY+60*S+58
        for a, b in ((0, 17), (17, 21), (21, 33), (33, 51), (51, 57.6), (57.6, 85), (85, 90)):
            X0, X1 = MX+(90-b)*S, MX+(90-a)*S; s.d.line([(X0, y), (X1, y)], fill="#333", width=2)
            for X in (X0, X1): s.d.line([(X, y-10), (X, y+10)], fill="#333", width=2)
            s.d.text(((X0+X1)/2, y-17), f"{round(b-a, 1):g} ft", font=F(20), fill="#333", anchor="mm")
        x = MX-46
        for a, b in ((0, 10), (10, 55), (55, 60)):
            Y0, Y1 = MY+(60-a)*S, MY+(60-b)*S; s.d.line([(x, Y0), (x, Y1)], fill="#333", width=2)
            for Y in (Y0, Y1): s.d.line([(x-10, Y), (x+10, Y)], fill="#333", width=2)
            t = Image.new("RGB", (90, 26), "white"); ImageDraw.Draw(t).text((45, 13), f"{b-a} ft", font=F(20), fill="#333", anchor="mm"); s.im.paste(t.rotate(90, expand=True), (int(x-40), int((Y0+Y1)/2-45)))
        s.d.text((MX+45*S, y+36), f"MAIN ROAD, {L.ROADS['main']} ft wide (east)", font=F(32), fill="#333", anchor="mm")
        t = Image.new("RGB", (620, 40), "white"); ImageDraw.Draw(t).text((310, 20), f"SUB ROAD, {L.ROADS['sub']} ft wide (north)", font=F(32), fill="#333", anchor="mm"); s.im.paste(t.rotate(-90, expand=True), (W-80, MY+30*S-310))
        x, y = W-250, 78; s.d.line([(x, y), (x+110, y)], fill="#111", width=9); s.d.polygon([(x+150, y), (x+98, y-26), (x+98, y+26)], fill="#111"); s.d.text((x+182, y), "N", font=F(52), fill="#111", anchor="mm")
    def key(s, note):
        y = MY+60*S+140; x = MX
        for col, t in (("#2b2b2b", "Wall"), ("#8d6e3f", "Low fence or counter"), ("#c0392b", "Safety net"), ("#2e9e5b", "Door or gate"), ("#7cc4ee", "Window"), ("#d6201f", "Emergency exit"), ("#5aa9e6", "W  Drinking water")):
            s.d.rectangle([x, y, x+34, y+22], fill=col); s.d.text((x+44, y+11), t, font=F(22, False), fill="#222", anchor="lm"); x += 74+s.d.textlength(t, font=F(22, False))+24
        s.d.multiline_text((MX, y+48), note, font=F(23, False), fill="#444", spacing=8)
    def water(s, x, y): s.d.ellipse(s.bb(x-.85, y-.85, x+.85, y+.85), fill="#5aa9e6", outline="#123", width=2); s.text(x, y, "W", 18, "white")
    def fire(s, lab):
        f = L.FIRE; s.rect(f["x0"], f["y0"], f["x1"], f["y1"], fill="#fbe3e3", line="#d6201f", w=4)
        for i in range(18): x = f["x0"]+(i+1)*(f["land"]-f["x0"])/18; s.line((x, f["y0"]), (x, f["y1"]), "#d6201f", 2)
        s.rect(34.6, 56.4, 43.9, 58, fill="white"); s.text(39.25, 57.2, lab, 17, "#a01313"); s.text(49, 57.2, "Landing", 16, "#a01313")
def ground():
    g = D("GROUND FLOOR", "2,880 sq ft inside.  The pink box marks the stairs: same position, columns C-D, on both floors."); g.rect(0, 0, 90, 60, fill="#f3f3f1", line="#222", w=5)
    s = L.SITE; g.rect(0, 0, 17, 60, fill="#dadada"); g.rect(*s["path"], fill="#f0e2c4"); g.rect(*s["front"], fill="#f0e2c4"); g.rect(*s["corner"], fill="#cfe8b5")
    for i, (a, b, c, e) in enumerate(L.CARS): g.rect(a, b, c, e, fill="#efefef", line="#999", w=3); g.text(10.4, (b+e)/2, f"CAR {i+1}", 24, "#555"); g.arrow([(-1.2, (b+e)/2), (4.6, (b+e)/2)], "#777", 6)
    g.rect(*s["court"], fill="#efe7da"); g.rect(*s["plant"], fill="#cfe8b5"); g.rect(*s["garden"], fill="#cfe8b5", line="#5b8a3a", w=4); g.rect(*s["side"], fill="#dff0cd")
    g.rect(*s["bikes"], fill="#e4e4e4", line="#999", w=3); g.rect(*s["bins"], fill="#cfcabb", line="#777", w=2)
    g.rooms(L.GF, shift=dict(reception=(4.7, -2.6), walk=(0, 14), cafe=(.6, 0), nurse=(-2, 0)))
    n = 6; w = (s["bikes"][2]-s["bikes"][0])/n
    for i in range(1, n): g.line((s["bikes"][0]+i*w, 0), (s["bikes"][0]+i*w, 6.2), "#aaa")
    g.text(27.5, 3.1, "6 TWO-WHEELERS", 22, "#444"); g.text(65, 5, "FENCED GARDEN\n440 sq ft", 26); g.text(42.75, 2.6, "Entrance\ncourt", 17); g.text(6.5, 58.4, "Bins", 18); g.text(8.7, 2, "Low planting, clear view at the corner", 16, "#355")
    t = Image.new("RGB", (560, 30), "#f0e2c4"); ImageDraw.Draw(t).text((280, 15), "COVERED PATH, 4 ft: cars to the entrance", font=F(20), fill="#7a5a1c", anchor="mm"); q = t.rotate(90, expand=True); c = g.p(19, 30); g.im.paste(q, (int(c[0]-15), int(c[1]-280)))
    g.walls(L.walls(L.GF, L.GO, L.LOW, L.NET)); g.stairs(True); g.lift(); g.fire("Fire stair, down")
    for x, y in L.COLUMNS: g.rect(x-.5, y-.5, x+.5, y+.5, fill="#111")
    g.line((40.5, 0), (45, 0), "#2e9e5b", 14); g.line((85.5, 0), (89.5, 0), "#d6201f", 14); g.text(87.5, 1.3, "Exit gate", 15, "#a01313"); g.arrow([(59, 57.5), (87.5, 57.5), (87.5, 11.5)], "#d6201f", 5); g.line((85.4, 10), (89.7, 10), "#dff0cd", 10); g.text(71, 58.7, "Escape route from the rear exits to the road", 17, "#a01313")
    g.arrow([(31.6, 57.2), (19, 57.2), (19, 45)], "#d6201f", 5); g.arrow([(19, 18.5), (24.5, 18.5)], "#c2185b", 6); g.arrow([(19, 15), (19, 8.2), (38.5, 8.2)], "#c2185b", 6)
    g.arrow([(42.5, 4.5), (42.5, 13)], "#c2185b"); g.arrow([(41.3, 14.5), (41.3, 20), (35.2, 20), (35.2, 21.3)], "#c2185b"); g.arrow([(47, 20.6), (54.3, 20.6), (54.3, 38), (59.5, 38)], "#1565c0"); g.arrow([(27, 20.8), (27, 25.6)], "#1565c0"); g.arrow([(18.2, 44), (22.8, 44)], "#6d4c41")
    g.text(44.3, 30.2, "closet\nunder stairs", 14, "#555"); g.water(52.4, 40.2); g.water(50, 23.8); g.water(31.8, 24); g.dims()
    g.key("Arrows: grey = cars straight in from the sub road, pink = guests, blue = play, brown = deliveries.   Black squares on line A are the columns under the party hall's outer edge; none stand in a car bay.\nFront gap 10 ft, side and rear gaps 5 ft assumed.  Concept drawing for discussion: an architect and structural engineer must confirm before any approval or building work.")
    g.im.save(os.path.join(L.OUT, "ground-floor-v3.png"))
def first():
    u = D("FIRST FLOOR", "1,785 sq ft.  The pink box marks the stairs: same position, columns C-D, on both floors."); u.rect(0, 0, 90, 60, fill="#f3f3f1", line="#bbb", w=3)
    u.rect(51, 33, 85, 55, fill="#ffffff", line="#888", w=3); u.rect(51, 10, 85, 33, fill="#e6e8ea", line="#888", w=3); u.rect(39.5, 10, 51, 16.5, fill="#e6e8ea", line="#888", w=3)
    u.rooms(L.FF, shift=dict(landing=(1.6, 0), lounge=(0, 3))); u.dash((51, 33), (85, 55), "#ccc"); u.dash((51, 55), (85, 33), "#ccc")
    u.rect(57, 42.3, 79, 45.7, fill="white"); u.text(68, 44, "Open to climbing hall below", 26, "#555"); u.text(68, 21.5, "Low roof over play areas\nsolar panels, AC units, screened generator", 24, "#555"); u.text(45.2, 13, "Porch roof", 18, "#555")
    u.walls(L.walls(L.FF, L.FO)); u.stairs(False); u.lift(); u.fire("Fire stair, down")
    for x, y in L.COLUMNS: u.d.rectangle(u.bb(x-.5, y-.5, x+.5, y+.5), outline="#777", width=3)
    u.arrow([(39.3, 21.6), (39.3, 19.6), (30, 19.6)], "#c2185b"); u.arrow([(42, 21), (46, 21), (46, 25)], "#1565c0"); u.water(49.7, 17.9); u.water(9.5, 36); u.dims()
    u.key("Arrows: pink = party guests, blue = parents to the lounge.   Hollow squares on line A show the columns underneath, now at the outer edge of the party hall.\nWater tank sits above the stairs.  Concept drawing for discussion: an architect and structural engineer must confirm before any approval or building work.")
    u.im.save(os.path.join(L.OUT, "first-floor-v3.png"))
if __name__ == "__main__": L.check(); ground(); first()
