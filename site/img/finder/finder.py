"""Setup Finder Skizzen (Designsystem v5). Ausgabe grafiken/setup-finder/<id>.svg"""
import os
OUT = "/mnt/project-files/grafiken/setup-finder/"
BG, CARD, BORDER = "#222326", "#25262A", "#2E3034"
TXT, TXT2, MUT = "#F2F2F2", "#E6E6E6", "#8A8D93"
OR, BL = "#F28C38", "#7FB2D0"
MONO = "JetBrains Mono, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "Inter, -apple-system, Helvetica, Arial, sans-serif"
W, H = 960, 520
X0, X1, Y0, Y1 = 70, 800, 450, 70   # plot area (y0 bottom)

class C:
    def __init__(s, title, quality, ymin, ymax):
        s.e = []; s.ymin, s.ymax = ymin, ymax
        s.e.append(f'<rect width="{W}" height="{H}" rx="24" fill="{BG}"/>')
        s.e.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="{BORDER}"/>')
        s.t(36, 44, title, 14, TXT, mono=True, ls=2.2, w=600)
        s.t(W-36, 44, quality, 13, OR, mono=True, ls=2, anchor="end", w=600)
    def X(s, x): return X0 + (X1-X0)*x/100
    def Y(s, y): return Y0 - (Y0-Y1)*(y-s.ymin)/(s.ymax-s.ymin)
    def t(s, x, y, txt, size=13, col=TXT2, mono=False, ls=0, anchor="start", w=400):
        f = MONO if mono else SANS
        s.e.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{size}" font-weight="{w}" fill="{col}" letter-spacing="{ls/10:.2f}em" text-anchor="{anchor}">{txt}</text>' if ls else
                   f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{txt}</text>')
    def path(s, pts, col=TXT2, wd=2.6, dash=None, op=1):
        d = " ".join(("M" if i == 0 else "L") + f"{s.X(x):.1f},{s.Y(y):.1f}" for i, (x, y) in enumerate(pts))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.e.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wd}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"{da}/>')
    def zone(s, x1, x2, ya, yb, label):
        X1, X2 = s.X(x1), s.X(x2); Ya, Yb = s.Y(max(ya, yb)), s.Y(min(ya, yb))
        s.e.append(f'<rect x="{X1:.1f}" y="{Ya:.1f}" width="{X2-X1:.1f}" height="{Yb-Ya:.1f}" rx="6" fill="{OR}" fill-opacity="0.14" stroke="{OR}" stroke-opacity="0.55"/>')
        s.t(X2+12, (Ya+Yb)/2+5, label, 12, OR, mono=True, ls=1.4, w=600)
    def level(s, x1, x2, y, label, col, dash="7 6", sub=None):
        s.e.append(f'<line x1="{s.X(x1):.1f}" y1="{s.Y(y):.1f}" x2="{s.X(x2):.1f}" y2="{s.Y(y):.1f}" stroke="{col}" stroke-width="1.4" stroke-dasharray="{dash}"/>')
        s.t(s.X(x2)+12, s.Y(y)+4, label, 12, col, mono=True, ls=1.4, w=600)
        if sub: s.t(s.X(x2)+12, s.Y(y)+20, sub, 11, MUT, mono=True, ls=0.6)
    def lab(s, x, y, txt, dy=-14, col=BL, size=14):
        s.t(s.X(x), s.Y(y)+dy, txt, size, col, mono=True, anchor="middle", w=600)
    def aggr(s, x, y):
        s.e.append(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="13" fill="{OR}" fill-opacity="0.18"/><circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="6.5" fill="{OR}"/>')
        s.t(s.X(x), s.Y(y)+32, "AGGRESSIVE", 11, OR, mono=True, anchor="middle", ls=1.2, w=600)
    def cons(s, x, y, below=False, dx=0, dy=None, anchor="middle"):
        s.e.append(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="7.5" fill="{BG}" stroke="{OR}" stroke-width="2.4"/>')
        if dy is None: dy = 30 if below else -18
        s.t(s.X(x)+dx, s.Y(y)+dy, "CONSERVATIVE", 11, OR, mono=True, anchor=anchor, ls=1.2, w=600)
    def legend(s, txt):
        s.t(36, H-24, txt, 11, MUT, mono=True, ls=0.8)
    def save(s, name):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="2400" height="{int(2400*H/W)}">' + "".join(s.e) + "</svg>"
        open(OUT + name + ".svg", "w").write(svg)
        return OUT + name + ".svg"

LEG = "DAILY CHART · WEEKLY = TREND FILTER · SCHEMATISCH"

# E1 Wave 3 Start (Buy Wave 2 Low)  -- v2
c = C("E1 · WAVE 3 START · BUY WAVE 2 LOW", "QUALITY · HIGH", 10, 108)
c.path([(0, 80), (3, 56), (5.5, 62), (8.5, 38), (10, 50), (12, 20)], MUT, 2)
c.t(c.X(0.5), c.Y(84), "DAILY DOWNTREND", 11, MUT, mono=True, ls=1)
c.level(10, 22, 50, "", MUT, "2 5")
c.t(c.X(9.5), c.Y(50)-10, "LAST LOWER HIGH", 10, MUT, mono=True, anchor="end", ls=0.8)
w1 = [(12, 20), (16, 38), (19, 31), (25, 54), (28, 47), (32, 60)]
w2 = [(32, 60), (36, 45), (39, 52), (41.5, 42), (42.5, 45.5), (44, 36)]
c.zone(33, 50, 40, 34.7, "BUY ZONE 50–61.8 %")
c.path(w1 + w2[1:])
c.path([(44, 36), (47.5, 48), (49.5, 44), (55, 62)])
c.path([(55, 62), (61, 80), (64, 75), (70, 101)], MUT, 2, "6 6")
c.level(42.5, 74, 45.5, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > LAST LOWER HIGH OF c")
c.level(12, 74, 20, "INVALIDATION · RULE", MUT, sub="BELOW WAVE 1 START")
c.level(44, 74, 100.7, "TARGET", TXT, sub="~161.8 % OF WAVE 1")
c.lab(12, 20, "0", 26); c.lab(32, 60, "1"); c.lab(44, 36, "2", 26)
c.lab(36, 45, "a", 22, MUT, 12); c.lab(39, 52, "b", -12, MUT, 12); c.lab(44, 36, "c", 46, MUT, 12)
c.aggr(44, 36); c.cons(46.6, 45.5, dx=56, dy=-8, anchor="start")
c.lab(70, 101, "3", -14, MUT)
c.legend(LEG); p1 = c.save("e1-wave3")

# E2 Wave 4 Pullback (Buy Wave 4 Low) -- v2
c = C("E2 · WAVE 5 START · BUY WAVE 4 LOW", "QUALITY · HIGH", 10, 92)
imp = [(4, 18), (10, 32), (12, 28), (16, 40), (20, 31), (26, 50), (29, 46), (36, 70), (39, 65), (44, 80)]
w4 = [(44, 80), (49, 68), (53, 76), (55.5, 68.5), (57, 72.5), (60, 63)]
c.zone(46, 66, 68.4, 61.3, "BUY ZONE ~23.6–38.2 %")
c.path(imp + w4[1:])
c.path([(60, 63), (63, 74.5), (65, 72), (68, 79)])
c.path([(68, 79), (72, 87)], MUT, 2, "6 6")
c.level(57, 74, 72.5, "CONFIRMATION", OR, "3 5", "DAILY CLOSE > LAST LOWER HIGH OF c")
c.level(16, 74, 40, "INVALIDATION · RULE", MUT, sub="BELOW WAVE 1 HIGH")
c.level(60, 74, 87, "TARGET", TXT, sub="~ WAVE 5 = WAVE 1")
c.lab(4, 18, "0", 26); c.lab(16, 40, "1"); c.lab(20, 31, "2", 26); c.lab(44, 80, "3"); c.lab(60, 63, "4", 50)
c.lab(49, 68, "a", 22, MUT, 12); c.lab(53, 76, "b", -12, MUT, 12); c.lab(60, 63, "c", 66, MUT, 12)
c.aggr(60, 63); c.cons(62.3, 72.5, dx=-12, dy=-14, anchor="end")
c.lab(72, 87, "5", -14, MUT)
c.legend(LEG); p2 = c.save("e2-wave4")

# E3 Reference
c = C("E3 · WAVE C LOW · REFERENCE", "NICHT AKTIV", 8, 92)
up = [(2, 20), (8, 34), (11, 29), (19, 58), (23, 50), (30, 80)]
abc = [(30, 80), (37, 59), (42, 68), (50, 46)]
c.path(up + abc[1:])
c.path([(50, 46), (56, 60), (60, 55), (66, 72)], MUT, 2, "6 6")
c.lab(2, 20, "0", 26); c.lab(8, 34, "1", -12, MUT, 12); c.lab(11, 29, "2", 22, MUT, 12); c.lab(19, 58, "3", -12, MUT, 12); c.lab(23, 50, "4", 22, MUT, 12); c.lab(30, 80, "5")
c.lab(37, 59, "A", 26); c.lab(42, 68, "B"); c.lab(50, 46, "C", 26)
c.t(c.X(30), c.Y(80)-40, "(1) OR (3) ?", 13, BL, mono=True, anchor="middle", w=600)
c.t(c.X(50), c.Y(46)+52, "(2) OR (4) ?", 13, BL, mono=True, anchor="middle", w=600)
c.t(c.X(70), c.Y(40), "ONE DEGREE HIGHER:", 12, TXT, mono=True, ls=1.2, w=600)
c.t(c.X(70), c.Y(40)+22, "C = END OF (2)  ->  E1", 12, OR, mono=True, ls=1.2, w=600)
c.t(c.X(70), c.Y(40)+44, "C = END OF (4)  ->  E2", 12, OR, mono=True, ls=1.2, w=600)
c.legend("SCHEMATISCH · KEIN EIGENES SETUP"); p3 = c.save("e3-wave-c")
print(p1, p2, p3)
