"""Single source of measurements for the drawings and the 3D model. Feet; origin = corner of main road and sub road.
x runs along the main road, away from the sub road (0-90). y runs back from the main road (0-60).
The main road is EAST of the plot and the sub road is NORTH. So seen from the main road, x = 0 is on the RIGHT:
the drawings and the model both flip x once, when they draw. North = towards x 0, west = towards y 60."""
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
# id, label, x0, y0, x1, y1, colour
GF = [("lift","Lift",33,10,39.5,16.5,"core"),("reception","RECEPTION\nfirst aid",33,10,51,22.5,"rec"),("shoes","SHOES,\nLOCKERS,\nSTROLLERS",21,10,33,22.5,"shoes"),
 ("art","ART AND\nBUILDING ROOM\nages 4-10",21,22.5,33,41.5,"art"),("stairs","",33,22.5,41.5,37.5,"core"),("link","Passage",33,37.5,41.5,41.5,"walk"),
 ("cafe","CAFE",41.5,22.5,51,41,"cafe"),("kitchen","Kitchen",21,41.5,36,51,"kit"),("dry","Dry store",36,41.5,41.5,51,"office"),("elec","Electrical,\ncleaner",21,51,33,55,"elec"),
 ("acc","Accessible\ntoilet",41.5,41,51,46,"wc"),("kwc","Kids' toilets",41.5,46,51,51,"wc"),("nurse","Nursing and change",33,51,51,55,"wc"),
 ("walk","WALKWAY",51,10,57.6,55,"walk"),("climb","AGES 5-10\ntall climbing hall",57.6,33,85,55,"climb"),
 ("shared","SHARED\ncalm play",57.6,20,68.6,33,"shared"),("todd","AGES 2-5\npretend town,\nball pit, slide",68.6,10,85,33,"u5"),("baby","BABIES 0-2",57.6,10,68.6,20,"baby")]
FF = [("party","PARTY HALL\nalso weekday classes",8,10,33,37.5,"party"),("lift","Lift",33,10,39.5,16.5,"core"),("landing","Landing",33,16.5,51,22.5,"walk"),
 ("stairs","",33,22.5,41.5,37.5,"core"),("lounge","PARENT\nLOUNGE",41.5,22.5,51,55,"cafe"),("passage","Passage",8,37.5,41.5,42,"walk"),
 ("pantry","Party\npantry",8,42,15.5,52,"kit"),("office","Office,\nstaff",15.5,42,24,52,"office"),("fwc","Toilets",24,42,33,52,"wc"),("store","Party and\ntoy store",33,42,41.5,55,"office")]
# type, x0, y0, x1, y1
GO = [("door",40,10,45,10),("door",33,18,33,21.5),("door",21,17,21,20.5),("door",25,22.5,29,22.5),("door",34,16.5,38.5,16.5),("door",33.4,22.5,37,22.5),("door",51,16.5,51,21.5),
 ("door",33,38,33,41),("door",41.5,38,41.5,40.8),("door",41.5,29,41.5,31.5),("door",33.4,41.5,35.7,41.5),("door",36,45,36,48),("door",21,42.3,21,45.8),("door",21,51.6,21,54.4),
 ("door",51,42,51,45),("door",51,47,51,50),("door",51,51.6,51,54.4),("door",57.6,36,57.6,40),("door",57.6,24,57.6,28),("door",57.6,13,57.6,16.5),("door",68.6,24,68.6,28),("door",71,10,75,10),
 ("exit",21,37.6,21,40.8),("exit",52,55,56.6,55),("exit",85,46,85,50),("window",23,10,31,10),("window",21,24.5,21,36),("window",21,46.8,21,50.2),
 ("window",58.5,10,67,10),("window",77,10,84,10),("window",85,14,85,30),("window",46,10,50,10)]
FO = [("door",33,17,33,22),("door",34,16.5,38.5,16.5),("door",37.5,22.5,41.1,22.5),("door",43.5,22.5,48.5,22.5),("door",41.5,38,41.5,41.5),("door",19,37.5,24,37.5),
 ("door",10,42,13,42),("door",18,42,21,42),("door",27,42,30,42),("door",35.5,42,39,42),("exit",47.4,55,50.6,55),("window",51,24,51,32),("window",41,16.5,50,16.5),
 ("window",8,13,8,35),("window",11,10,30,10),("window",51,34,51,54),("window",10,52,13.5,52),("window",17.5,52,22,52),("window",27,52,30,52)]
LOW = {("x",57.6,10,33),("x",68.6,10,33),("y",20,57.6,68.6),("x",51,22.5,41)}     # waist-high fences or counters
NET = {("x",57.6,33,55),("y",33,57.6,85)}                                          # full-height netting
# Cars drive straight in from the sub road, so there is no driving lane. Columns stand under the party hall's outer edge, between pairs of cars.
COLUMNS = [(8.5, 13.2), (8.5, 30.6), (8.5, 48.0)]
CARS = [(0.5, y, 16.9, y+8.2) for y in (4.5, 13.7, 21.9, 31.1, 39.3, 48.5)]
FIRE = dict(x0=32, x1=51, land=47, y0=55.4, y1=59, risers=19)                                       # outside steel stair, down towards the lane
ROADS = dict(main=23, sub=20)                                                                       # full road width, edge to edge
SITE = dict(court=(39.5,0,46,10), bikes=(17.5,0,37.5,6.2), plant=(37.5,0,39.5,6.2), front=(17,6.2,39.5,10), path=(17,6.2,21,60), garden=(46,0,90,10), side=(85,10,90,60), bins=(1,57.2,12,59.6), corner=(.4,.4,17,3.6))
GATES = [("main",40.5,0,45,0),("exit",85.5,0,89.5,0)]                                  # the last lets people from the rear exits reach the road
H = dict(first=11, top=21, hall=18, tower=25, risers=22)
def area(r): return (r[4]-r[2])*(r[5]-r[3])
def walls(rooms, openings, low=frozenset(), net=frozenset()):
    """Room edges, split where they meet and with openings cut out, so a shared wall exists only once."""
    xs = sorted({v for r in rooms for v in (r[2], r[4])}); ys = sorted({v for r in rooms for v in (r[3], r[5])}); seg = set()
    for _, _, x0, y0, x1, y1, _ in rooms:
        for x in (x0, x1): seg |= {("x", x, a, b) for a, b in zip(ys, ys[1:]) if a >= y0 and b <= y1}
        for y in (y0, y1): seg |= {("y", y, a, b) for a, b in zip(xs, xs[1:]) if a >= x0 and b <= x1}
    out = []
    for ax, c, a, b in sorted(seg):
        inside = lambda s: s[0] == ax and s[1] == c and s[2] <= a and s[3] >= b
        kind = "low" if any(map(inside, low)) else "net" if any(map(inside, net)) else "wall"
        cuts = []
        for t, X0, Y0, X1, Y1 in openings:
            if ax == "x" and X0 == X1 == c: lo, hi = Y0, Y1
            elif ax == "y" and Y0 == Y1 == c: lo, hi = X0, X1
            else: continue
            lo, hi = max(lo, a), min(hi, b)
            if hi > lo: cuts.append((lo, hi, t))
        p = a
        for lo, hi, t in sorted(cuts):
            if lo > p: out.append((ax, c, p, lo, kind))
            out.append((ax, c, lo, hi, t if kind == "wall" or t != "door" else "gate")); p = hi
        if p < b: out.append((ax, c, p, b, kind))
    m = []                                                                          # join neighbouring pieces of the same kind
    for s in sorted(out):
        if m and m[-1][:2] == s[:2] and m[-1][4] == s[4] and abs(m[-1][3]-s[2]) < 1e-6: m[-1] = (*m[-1][:3], s[3], s[4])
        else: m.append(s)
    return m
def data():
    key = "id label x0 y0 x1 y1 c".split()
    return dict(gf=[dict(zip(key, r)) for r in GF], ff=[dict(zip(key, r)) for r in FF], gfWalls=walls(GF, GO, LOW, NET), ffWalls=walls(FF, FO),
                columns=COLUMNS, cars=CARS, fire=FIRE, site=SITE, gates=GATES, h=H, roads=ROADS)
def check():
    g = {r[0]: r for r in GF}; u = {r[0]: r for r in FF}; bad = []
    for k in ("stairs", "lift"):
        if g[k][2:6] != u[k][2:6]: bad.append(f"{k} differ between floors")
    for r, ops, n in ((GF, GO, "GF"), (FF, FO, "1F")):
        for t, x0, y0, x1, y1 in ops:
            if not any((x0 == x1 and x0 in (q[2], q[4]) and q[3] <= y0 and y1 <= q[5]) or (y0 == y1 and y0 in (q[3], q[5]) and q[2] <= x0 and x1 <= q[4]) for q in r): bad.append(f"{n} {t} {x0,y0,x1,y1} is not on a wall")
    for cx, cy in COLUMNS:
        if any(a+.01 < cx+.5 and cx-.49 < c and b+.01 < cy+.5 and cy-.49 < d for a, b, c, d in CARS): bad.append(f"column {cx,cy} is in a car bay")
    if any((d-b)*.3048 < 2.49 or (c-a)*.3048 < 4.99 for a, b, c, d in CARS): bad.append("bays are too small")
    if any(q[1] < p[3]-.01 for p, q in zip(CARS, CARS[1:])): bad.append("car bays overlap")
    if CARS[0][0]+CARS[0][1] < 1.5/.3048: bad.append("first car blocks the view at the road corner")
    if ROADS["sub"]*.3048 < 4.5: bad.append("sub road is too narrow to turn into the bays")
    west = min(r[2] for r in GF); path = west-.3-max(c[2] for c in CARS)
    if path < 3.6: bad.append("covered path is too narrow")
    print(f"covered path {path:.1f} ft, columns {COLUMNS[1][1]-COLUMNS[0][1]:.1f} ft apart, party hall floor spans {west-8.5:.1f} ft from columns to wall")
    if any(s[4] in ("low", "net", "gate") for s in walls(FF, FO)): bad.append("first floor has an open edge")
    d = next(o for o in FO if o[0] == "exit"); f = FIRE; tread = (f["land"]-f["x0"])/(f["risers"]-1)*12
    if not (f["land"] <= d[1] and d[3] <= f["x1"]): bad.append("fire stair has no landing outside its door")
    if tread < 9.9 or H["first"]*12/f["risers"] > 7.5: bad.append("fire stair is too steep")
    print(f"fire stair: {f['risers']} steps of {H['first']*12/f['risers']:.1f} in, treads {tread:.0f} in, {f['y1']-f['y0']:.1f} ft wide, 4 ft landing")
    gf = 64*45; ff = sum(area(r) for r in FF); play = sum(area(g[k]) for k in ("climb", "shared", "todd", "baby", "art")); sq = (gf+ff)*.092903
    if abs(sum(area(r) for r in GF)-area(g["lift"])-gf) > .1: bad.append("ground rooms do not fill the building")
    print(f"GF {gf}  1F {ff:.0f}  total {gf+ff:.0f} sq ft = {sq:.0f} sq m   play {play:.0f}   bays {8.2*.3048:.2f} x {16.4*.3048:.2f} m")
    print(f"stairs: {H['risers']} steps of {H['first']*12/H['risers']:.1f} in, two flights of 11, each {10*1.0:.0f} ft long plus {15-10-1:.0f} ft turn landing; cars needed {sq/50:.1f} full, {sq*.75/50:.2f} at 75%")
    print("PROBLEMS:" if bad else "All checks passed", *bad, sep="\n  " if bad else " ")
if __name__ == "__main__":
    check()
    import re
    p = os.path.join(OUT, "..", "model", "index.html"); h = open(p, encoding="utf8").read()      # put the same measurements in the 3D model
    h, n = re.subn(r'(<script type="application/json" id="layout">).*?(</script>)', lambda m: m[1] + json.dumps(data(), separators=(",", ":")) + m[2], h, flags=re.S)
    assert n == 1, "layout block missing from the model"
    open(p, "w", encoding="utf8", newline="\n").write(h)
