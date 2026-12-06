"""Setup Finder: Wyckoff+Volume (W1, W2) und Price Structure (P1, P2). Basis-Klasse aus finder.py"""
src = open("/mnt/project-files/grafiken/generator/finder.py").read()
exec(src[:src.index("# E1 Wave 3")])
def _aggr(s, x, y, dx=0, dy=32, anchor="middle"):
    s.e.append(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="13" fill="{OR}" fill-opacity="0.18"/><circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="6.5" fill="{OR}"/>')
    s.t(s.X(x)+dx, s.Y(y)+dy, "AGGRESSIVE", 11, OR, mono=True, anchor=anchor, ls=1.2, w=600)
C.aggr = _aggr
VY0, VY1 = 448, 392   # volume pane

def vol(c, bars):
    """bars: list of (x, v 0..1, hi) ; hi=True -> orange"""
    c.e.append(f'<line x1="{X0}" y1="{VY0}" x2="{X1}" y2="{VY0}" stroke="{BORDER}"/>')
    c.t(X0-8, VY0-4, "VOL", 10, MUT, mono=True, anchor="end", ls=0.8)
    for x, v, hi in bars:
        h = (VY0-VY1)*v; X = c.X(x)
        col = OR if hi else "#4A4D53"
        c.e.append(f'<rect x="{X-3.2:.1f}" y="{VY0-h:.1f}" width="6.4" height="{h:.1f}" rx="1.5" fill="{col}"/>')
    
def note(c, x, y, txt, col=MUT, anchor="middle", size=11):
    c.t(c.X(x), c.Y(y), txt, size, col, mono=True, anchor=anchor, ls=0.8)

def C2(title, q, ymin, ymax):
    global Y0
    c = C(title, q, ymin, ymax)
    c.Y = lambda y: 370 - (370-80)*(y-ymin)/(ymax-ymin)
    return c

LEGW = "DAILY CHART · VOLUME UNTEN · SCHEMATISCH"
# W1 LPS / Backup
c = C2("W1 · LPS · BUY BACKUP TO THE CREEK", "QUALITY · VERY HIGH", 0, 100)
c.e.append(f'<rect x="{c.X(8):.1f}" y="{c.Y(45):.1f}" width="{c.X(46)-c.X(8):.1f}" height="{c.Y(12)-c.Y(45):.1f}" fill="{BL}" fill-opacity="0.05"/>')
c.level(8, 46, 45, "", BL, "4 4"); c.t(c.X(27), c.Y(45)-8, "CREEK · RANGE HIGH", 10, BL, mono=True, ls=0.8)
c.level(8, 46, 12, "", BL, "4 4"); c.t(c.X(20), c.Y(12)+16, "RANGE LOW", 10, BL, mono=True, ls=0.8)
pts = [(0, 58), (4, 28), (8, 14), (12, 45), (17, 22), (22, 42), (27, 20), (31, 8), (34, 27), (38, 20), (42, 40), (45, 36), (49, 60), (52, 68), (55, 57), (57, 61), (59, 48)]
c.zone(54, 64, 51, 44, "BUY ZONE · CREEK")
c.path(pts)
c.path([(59, 48), (62, 64), (64, 60), (67, 72)])
c.path([(67, 72), (72, 92)], MUT, 2, "6 6")
c.level(57, 74, 61, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > LAST LOWER HIGH")
c.level(40, 74, 41, "INVALIDATION", MUT, sub="DAILY CLOSE BELOW CREEK")
c.level(56, 74, 92, "TARGET", TXT, sub="~ RANGE HEIGHT ABOVE CREEK")
c.t(c.X(8), c.Y(14)+18, "SC", 12, BL, mono=True, anchor="middle", w=600)
c.lab(12, 45, "AR"); c.lab(31, 8, "SPRING", 26, BL, 12); c.lab(52, 68, "SOS", -14, BL, 12)
c.lab(59, 48, "LPS", 62, BL, 12)
c.aggr(59, 48, dy=46); c.cons(61.4, 61, dx=8, dy=21, anchor="start")
vol(c, [(2,.35,0),(4,.5,0),(6,.7,0),(8,1,1),(10,.55,0),(12,.5,0),(15,.35,0),(17,.4,0),(20,.3,0),(22,.3,0),(25,.25,0),(27,.3,0),(29,.3,0),(31,.45,0),(34,.4,0),(36,.25,0),(38,.2,0),(41,.45,0),(44,.5,0),(47,.75,1),(49,.85,1),(51,.6,0),(53,.3,0),(55,.22,1),(57,.2,0),(59,.16,1),(61,.4,0),(63,.45,0),(66,.55,0)])
c.t(c.X(48), VY1-8, "SOS: VOLUME HOCH", 10, OR, mono=True, anchor="middle", ls=0.8); c.t(c.X(62), VY1+14, "LPS: VOLUME TROCKEN", 10, OR, mono=True, anchor="start", ls=0.8)
c.legend(LEGW); c.save("w1-lps")

# W2 Spring + Test
c = C2("W2 · SPRING · BUY THE TEST", "QUALITY · HIGH", 0, 100)
c.e.append(f'<rect x="{c.X(8):.1f}" y="{c.Y(62):.1f}" width="{c.X(58)-c.X(8):.1f}" height="{c.Y(24)-c.Y(62):.1f}" fill="{BL}" fill-opacity="0.05"/>')
c.level(8, 58, 62, "", BL, "4 4"); c.t(c.X(40), c.Y(62)-8, "CREEK · RANGE HIGH", 10, BL, mono=True, ls=0.8)
c.level(8, 58, 24, "", BL, "4 4"); c.t(c.X(20), c.Y(24)+16, "RANGE LOW", 10, BL, mono=True, ls=0.8)
pts = [(0, 75), (4, 45), (8, 26), (12, 60), (17, 32), (22, 56), (27, 30), (32, 52), (36, 28), (38.5, 14), (41, 38), (44, 32), (46.5, 36), (49, 22)]
c.zone(46, 56, 27, 17, "BUY ZONE · TEST")
c.path(pts)
c.path([(49, 22), (51.5, 34), (53, 31), (57, 46)])
c.path([(57, 46), (62, 64), (65, 58), (70, 84)], MUT, 2, "6 6")
c.level(46.5, 74, 36, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > LAST LOWER HIGH")
c.level(38.5, 74, 14, "INVALIDATION", MUT, sub="BELOW SPRING LOW")
c.level(57, 74, 62, "TARGET 1", TXT, sub="CREEK · RANGE HIGH")
c.t(c.X(8), c.Y(26)+18, "SC", 12, BL, mono=True, anchor="middle", w=600)
c.lab(12, 60, "AR"); c.lab(38.5, 14, "SPRING", 26, BL, 12); c.lab(49, 22, "TEST", 66, BL, 12)
c.aggr(49, 22, dy=46); c.cons(51.3, 36, dx=-12, dy=-12, anchor="end")
vol(c, [(2,.4,0),(4,.55,0),(6,.75,0),(8,1,1),(10,.6,0),(12,.5,0),(15,.4,0),(17,.45,0),(20,.35,0),(22,.35,0),(25,.3,0),(27,.35,0),(30,.3,0),(32,.3,0),(34,.25,0),(36,.3,0),(38.5,.55,1),(41,.45,0),(44,.25,0),(46.5,.2,0),(49,.14,1),(51,.45,0),(53,.3,0),(55,.55,0),(57,.6,0)])
c.t(c.X(51), VY1+20, "TEST: VOLUME KLEINER ALS SPRING", 10, OR, mono=True, anchor="start", ls=0.8)
c.legend(LEGW); c.save("w2-spring")

LEGP = "DAILY CHART · WEEKLY = TREND FILTER · SCHEMATISCH"
# P1 Quasimodo
c = C("P1 · QUASIMODO (QM) · BUY THE QML", "QUALITY · HIGH", 0, 100)
pts = [(2, 82), (8, 46), (13, 62), (19, 38), (25, 70), (31, 52), (33, 55), (36, 47)]
c.zone(29, 46, 49.5, 44, "BUY ZONE · QML")
c.level(8, 46, 46, "", BL, "4 4"); c.t(c.X(8)-8, c.Y(46)+4, "QML", 11, BL, mono=True, anchor="end", ls=0.8, w=600)
c.path(pts)
c.path([(36, 47), (39, 57), (41, 54), (45, 66)])
c.path([(45, 66), (52, 84), (55, 79), (60, 92)], MUT, 2, "6 6")
c.level(33, 74, 55, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > LAST LOWER HIGH")
c.level(19, 74, 38, "INVALIDATION", MUT, sub="BELOW HEAD (LOWER LOW)")
c.level(25, 74, 70, "TARGET 1", TXT, sub="HIGHER HIGH · DANACH OFFEN")
c.lab(8, 46, "L", 26, BL, 12); c.lab(13, 62, "H", -12, BL, 12); c.lab(19, 38, "LL · HEAD", 24, BL, 12); c.lab(25, 70, "HH", -12, BL, 12)
c.aggr(36, 47); c.cons(39.8, 55, dx=12, dy=18, anchor="start")
c.legend(LEGP); c.save("p1-qm")

# P2 Bull Flag
c = C("P2 · BULL FLAG · BUY THE FLAG LOW", "QUALITY · MEDIUM", 0, 100)
pts = [(2, 14), (6, 22), (8, 19), (12, 28), (15, 26), (20, 64), (23, 60), (25, 63), (28, 54), (30, 57), (33, 49)]
c.e.append(f'<path d="M{c.X(20):.1f},{c.Y(64):.1f} L{c.X(37):.1f},{c.Y(54):.1f} M{c.X(23):.1f},{c.Y(59):.1f} L{c.X(37):.1f},{c.Y(46):.1f}" stroke="{BL}" stroke-width="1.2" stroke-dasharray="4 4" fill="none"/>')
c.zone(29, 41, 50, 44.5, "BUY ZONE · FLAG LOW")
c.path(pts)
c.path([(33, 49), (36, 55.5), (39, 59)])
c.path([(39, 59), (46, 84), (49, 80), (52, 92)], MUT, 2, "6 6")
c.level(34, 74, 55.5, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > UPPER FLAG LINE")
c.level(15, 74, 39, "INVALIDATION", MUT, sub="FLAG > 50 % OF POLE / BELOW FLAG LOW")
c.level(33, 74, 87, "TARGET", TXT, sub="~ POLE LENGTH FROM FLAG LOW")
c.t(c.X(13.5), c.Y(46), "POLE", 12, BL, mono=True, anchor="end", w=600)
c.t(c.X(29), c.Y(66)-4, "FLAG", 12, BL, mono=True, anchor="middle", w=600)
c.aggr(33, 49); c.cons(35.7, 55.5, dx=14, dy=16, anchor="start")
c.legend(LEGP); c.save("p2-flag")
print("ok")
