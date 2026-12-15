"""Rapor ve site icin SVG grafikler -> cikti/grafik.json (renkler CSS degiskenlerinden: --ch-*)"""
import json, math
from pathlib import Path
from _ad import EN_AD
K = Path(__file__).resolve().parents[1]; A = json.load(open(K / "cikti" / "analiz.json", encoding="utf8"))
AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
AYEN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
def tr(x, n=1): return f"{x:.{n}f}".replace(".", ",").replace("-", "−")
def en(x, n=1): return f"{x:.{n}f}".replace("-", "−")
def svg(w, h, ic, etiket): return (f'<svg class="grafik" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="{etiket}" '
    f'xmlns="http://www.w3.org/2000/svg" font-family="inherit" font-size="12">{ic}</svg>')
def t(x, y, s, renk="var(--ch-tx)", anc="start", fs=12, w=400): return f'<text x="{x:.1f}" y="{y:.1f}" fill="{renk}" text-anchor="{anc}" font-size="{fs}" font-weight="{w}">{s}</text>'

def yillik(dil):
    f = tr if dil == "tr" else en; Y = A["yillik"]; W, H, L, R, T, B = 730, 300, 54, 16, 40, 40
    mx = 150; sy = lambda v: T + (H - T - B) * (1 - v / mx); bw = 26; gw = (W - L - R) / len(Y)
    s = "".join(f'<line x1="{L}" x2="{W-R}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" stroke="var(--ch-grid)"/>' + t(L - 8, sy(v) + 4, f"%{v}" if dil == "tr" else f"{v}%", "var(--ch-tx2)", "end", 11) for v in range(0, 151, 25))
    for i, r in enumerate(Y):
        cx = L + gw * (i + .5)
        for j, (k, c) in enumerate((("hal_deg", "var(--ch-c)"), ("tufe_deg", "var(--ch-tx2)"))):
            x = cx - bw - 2 + j * (bw + 4); v = r[k]
            s += f'<rect x="{x:.1f}" y="{sy(v):.1f}" width="{bw}" height="{sy(0)-sy(v):.1f}" rx="3" fill="{c}"/>'
            s += t(x + bw / 2, sy(v) - 6, f(v), "var(--ch-tx)" if j == 0 else "var(--ch-tx2)", "middle", 11.5, 600 if j == 0 else 400)
        s += t(cx, H - B + 20, str(r["yil"]), "var(--ch-tx)", "middle", 12.5, 600)
    lg = ("Hal sepeti (86 ürün)", "TÜFE (genel)") if dil == "tr" else ("Wholesale basket (86 items)", "CPI (headline)")
    s += f'<rect x="{L}" y="10" width="12" height="12" rx="2" fill="var(--ch-c)"/>' + t(L + 18, 20, lg[0]) + f'<rect x="{L+190}" y="10" width="12" height="12" rx="2" fill="var(--ch-tx2)"/>' + t(L + 208, 20, lg[1])
    return svg(W, H, s, "Yillik degisim: hal sepeti ve TUFE")

def aylik(dil):
    e = A["endeks"]; n = len(e["ay"]); W, H, L, R, T, B = 730, 300, 54, 16, 40, 36
    mx = 180; sy = lambda v: T + (H - T - B) * (1 - v / mx); sx = lambda i: L + (W - L - R) * i / (n - 1)
    s = "".join(f'<line x1="{L}" x2="{W-R}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" stroke="var(--ch-grid)"/>' + t(L - 8, sy(v) + 4, f"%{v}" if dil == "tr" else f"{v}%", "var(--ch-tx2)", "end", 11) for v in range(0, 181, 30))
    for i, a in enumerate(e["ay"]):
        if a.endswith("-01"): s += f'<line x1="{sx(i):.1f}" x2="{sx(i):.1f}" y1="{T}" y2="{H-B}" stroke="var(--ch-grid)" stroke-dasharray="3 3"/>' + t(sx(i) + 4, H - B + 18, a[:4], "var(--ch-tx2)", "start", 11.5)
    for k, c, w in (("tufe_yoy", "var(--ch-tx2)", 2), ("hal_yoy", "var(--ch-c)", 2.4)):
        s += '<polyline fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" points="%s"/>' % (c, w, " ".join(f"{sx(i):.1f},{sy(v):.1f}" for i, v in enumerate(e[k])))
    im = max(range(n), key=lambda i: e["hal_yoy"][i]); a = e["ay"][im]
    lab = (f"{AY[int(a[5:])-1]} {a[:4]}: %{tr(e['hal_yoy'][im])}" if dil == "tr" else f"{AYEN[int(a[5:])-1]} {a[:4]}: {en(e['hal_yoy'][im])}%")
    s += f'<circle cx="{sx(im):.1f}" cy="{sy(e["hal_yoy"][im]):.1f}" r="4" fill="var(--ch-c)"/>' + t(sx(im) + 8, sy(e["hal_yoy"][im]) + 4, lab, "var(--ch-tx)", "start", 11.5, 600)
    lg = ("Hal sepeti, bir yıl önceki aynı aya göre", "TÜFE, yıllık") if dil == "tr" else ("Wholesale basket vs same month a year earlier", "CPI, annual")
    s += f'<line x1="{L}" x2="{L+16}" y1="16" y2="16" stroke="var(--ch-c)" stroke-width="2.4"/>' + t(L + 22, 20, lg[0]) + f'<line x1="{L+330}" x2="{L+346}" y1="16" y2="16" stroke="var(--ch-tx2)" stroke-width="2"/>' + t(L + 352, 20, lg[1])
    return svg(W, H, s, "Aylik yillik degisim: hal sepeti ve TUFE")

def reel(dil):
    R = A["reel"]; up, dn = R["en_cok_artan"], R["en_cok_dusen"]
    rows = up + [None] + dn[::-1]; W, rh, T = 730, 22, 14; H = T + rh * len(rows) + 30; L, X0 = 190, 300
    mn, mx = -0.25, 4.25; sx = lambda v: X0 + (W - 70 - X0) * (v - 0) / (mx - 0) if v >= 0 else X0 + (X0 - L - 10) * v / (-mn) * 0.38
    s = ""
    for v in (0, 1, 2, 3, 4):
        s += f'<line x1="{sx(v):.1f}" x2="{sx(v):.1f}" y1="{T-4}" y2="{H-26}" stroke="var(--ch-grid)"/>' + t(sx(v), H - 10, (f"+%{v*100}" if v else "0") if dil == "tr" else (f"+{v*100}%" if v else "0"), "var(--ch-tx2)", "middle", 11)
    for i, r in enumerate(rows):
        y = T + rh * i
        if r is None:
            s += t(L - 180, y + 15, "…", "var(--ch-tx2)"); continue
        v = r["reel"]; c = "var(--ch-c)" if v > 0 else "var(--ch-b)"
        x1, x2 = sorted((sx(0), sx(v)))
        s += t(L - 180, y + 15, r["ad"] if dil == "tr" else EN_AD.get(r["ad"], r["ad"]), "var(--ch-tx)", "start", 12) + f'<rect x="{x1:.1f}" y="{y+4}" width="{max(x2-x1,1.5):.1f}" height="{rh-8}" rx="2" fill="{c}"/>'
        lab = (("+" if v > 0 else "") + "%" + tr(v * 100, 0)) if dil == "tr" else (("+" if v > 0 else "") + en(v * 100, 0) + "%")
        s += t(x2 + 6 if v > 0 else x1 - 6, y + 15, lab, "var(--ch-tx)", "start" if v > 0 else "end", 11.5, 600)
    return svg(W, H, s, "Enflasyondan arindirilmis fiyat degisimi 2020-2025")

def mevsim(dil, adlar):
    U = {r["ad"]: r for r in A["mevsim"]["urun"]}; rows = [U[a] for a in adlar]
    W, L, T, cw, rh = 730, 150, 30, (730 - 150 - 10) / 12, 26; H = T + rh * len(rows) + 8
    s = "".join(t(L + cw * (m + .5), 20, (AY if dil == "tr" else AYEN)[m], "var(--ch-tx2)", "middle", 11.5) for m in range(12))
    for i, r in enumerate(rows):
        y = T + rh * i; s += t(L - 10, y + 17, r["ad"] if dil == "tr" else EN_AD.get(r["ad"], r["ad"]), "var(--ch-tx)", "end", 12)
        for m, v in enumerate(r["aylar"]):
            d = math.log(v); c = "var(--ch-c)" if d > 0 else "var(--ch-b)"; op = min(abs(d) / math.log(1.8), 1) * .85 + .04
            s += f'<rect x="{L+cw*m+1:.1f}" y="{y+1}" width="{cw-2:.1f}" height="{rh-2}" rx="3" fill="{c}" opacity="{op:.2f}"/>'
            p = (v - 1) * 100; lab = ("+" if p > 0 else "") + (tr(p, 0) if dil == "tr" else en(p, 0))
            s += t(L + cw * (m + .5), y + 17, lab, "var(--ch-kontrast)" if op > .55 else "var(--ch-tx)", "middle", 11, 600 if op > .55 else 400)
    return svg(W, H, s, "Mevsimsel fiyat endeksi")

ADLAR = ["Biber sivri", "Patlıcan uzun", "Salatalık silor", "Fasulye çalı", "Çilek", "Domates pembe", "Domates salkım", "Ispanak", "Lahana beyaz", "Kabak taze", "Soğan kuru", "Elma Golden", "Maydanoz"]
U = {r["ad"] for r in A["mevsim"]["urun"]}; ADLAR = [a for a in ADLAR if a in U]
out = {d: {"yillik": yillik(d), "aylik": aylik(d), "reel": reel(d), "mevsim": mevsim(d, ADLAR)} for d in ("tr", "en")}
json.dump(out, open(K / "cikti" / "grafik.json", "w", encoding="utf8"), ensure_ascii=False)
print(ADLAR, {k: len(v) for k, v in out["tr"].items()})
