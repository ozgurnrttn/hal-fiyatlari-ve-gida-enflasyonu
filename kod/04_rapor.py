"""Tek dosyalik, cevrimdisi rapor -> rapor.html"""
from pathlib import Path
from _govde import govde
K = Path(__file__).resolve().parents[1]; css = (K / "kod" / "stil.css").read_text(encoding="utf8")
html = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hal Fiyatları ve Gıda Enflasyonu — İzmir hali 2020–2025</title><style>{css}</style></head><body>
<header class="ust"><div class="ic"><p class="etiket">Python · İzmir hali · 2020–2025</p><h1>Hal Fiyatları ve Gıda Enflasyonu</h1>
<p>Sebze-meyve sepeti TÜFE'den hızlı koştu. Özgür Nurettin Öztürk · 15 Aralık 2026</p></div></header>
<main>{govde("tr")}</main>
<footer>Kaynaklar: İzmir Büyükşehir Belediyesi Açık Veri Portalı (sebze-meyve hal fiyatları, 2020–2025); TCMB, Tüketici Fiyatları sayfası (TÜİK TÜFE aylık değişimleri).
Bu rapor <code>kod/01_hazirla.py → 04_rapor.py</code> ile yeniden üretilir.</footer></body></html>'''
(K / "rapor.html").write_text(html, encoding="utf8"); print(len(html))
