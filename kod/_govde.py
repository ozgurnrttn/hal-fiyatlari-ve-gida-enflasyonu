"""Rapor ve site sayfasi icin ortak metin govdesi (TR / EN). Rakamlar cikti/*.json'dan okunur."""
import json
from pathlib import Path
K = Path(__file__).resolve().parents[1]
A = json.load(open(K / "cikti" / "analiz.json", encoding="utf8")); G = json.load(open(K / "cikti" / "grafik.json", encoding="utf8"))
H = json.load(open(K / "cikti" / "hazirlik.json", encoding="utf8"))
def tr(x, n=1): return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".").replace("-", "−")
def en(x, n=1): return f"{x:,.{n}f}".replace("-", "−")
AYT = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
AYE = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
from _ad import EN_AD
Y = A["yillik"]; S = A["seviye"]; E = A["endeks"]; R = A["reel"]; M = {r["ad"]: r for r in A["mevsim"]["urun"]}; O = A["oynaklik"]
ust = sum(h > t for h, t in zip(E["hal_yoy"], E["tufe_yoy"])); n_ay = len(E["ay"])
zi = max(range(n_ay), key=lambda i: E["hal_yoy"][i]); zay = E["ay"][zi]
def fig(baslik, svg): return f'<figure class="post-visual"><figcaption class="post-visual-title">{baslik}</figcaption><div class="hal-chart">{svg}</div></figure>'
def birim(b, dil): return {"KG": "kg", "ADET": "adet" if dil == "tr" else "piece", "BAĞ": "bağ" if dil == "tr" else "bunch"}[b]

def govde(dil):
    g = G[dil]; T = dil == "tr"; f = tr if T else en; p = (lambda x, n=1: "%" + tr(x, n)) if T else (lambda x, n=1: en(x, n) + "%")
    ad = (lambda a: a) if T else (lambda a: EN_AD.get(a, a))
    hal, tuf = S["hal"]["2025"] / 100, S["tufe"]["2025"] / 100
    dp, ds, bs = M["Domates pembe"], M["Domates salkım"], M["Biber sivri"]
    ay = AYT if T else AYE
    yt = "".join(f'<tr><th scope="row">{r["yil"]}</th><td>{p(r["hal_deg"])}</td><td>{p(r["tufe_deg"])}</td><td>{("+" if r["hal_deg"]>r["tufe_deg"] else "")}{f(r["hal_deg"]-r["tufe_deg"])}</td><td>{f(r["cift"],0)}</td></tr>' for r in Y)
    def osat(L): return "".join(f'<tr><th scope="row">{ad(r["ad"])} <span class="sg-u">/{birim(r["birim"],dil)}</span></th><td>{p(r["aylik_std"]*100,0)}</td><td>{f(r["makas"],2)}</td></tr>' for r in L[:5])
    tm = sum(r["genlik"] for r in A["mevsim"]["urun"]); import statistics; mg = statistics.median(r["genlik"] for r in A["mevsim"]["urun"])
    sar = R["en_cok_dusen"][0]; ec = R["en_cok_artan"][0]
    if T: return f'''
<p id="giris">Sebze ve meyve fiyatları enflasyonun en gürültülü kalemi: bir ay domates yüzde elli artar, ertesi ay yarıya iner. Bu projede İzmir Büyükşehir Belediyesi'nin açık veri olarak yayımladığı hal fiyatlarını <strong>2020'nin ilk iş gününden 2025'in son gününe kadar</strong> tek tabloya indirdim ve TÜFE ile karşılaştırdım. Altı yılın özeti tek satır: <strong>hal sepeti {f(hal)} kat, TÜFE {f(tuf)} kat</strong> arttı.</p>
<div class="stat-grid">
<div class="stat-item"><strong>{f(hal)}× / {f(tuf)}×</strong><span>2020'den 2025'e hal sepeti ve TÜFE</span></div>
<div class="stat-item"><strong>{p(Y[1]["hal_deg"])}</strong><span>2022'de hal sepetinin yıllık artışı (TÜFE {p(Y[1]["tufe_deg"])})</span></div>
<div class="stat-item"><strong>{R["artan"]} / {R["n"]}</strong><span>Enflasyondan arındırınca bile pahalanan ürün</span></div>
<div class="stat-item"><strong>{f(bs["genlik"])}×</strong><span>Sivri biberin Mart fiyatı, Mayıs fiyatına göre</span></div>
</div>
<h2 id="veri">Veri ve kapsam</h2>
<p>Kaynak, İzmir Büyükşehir Belediyesi Açık Veri Portalı'ndaki <strong>sebze-meyve hal fiyatları</strong>: her iş günü, her ürün için asgari, azami ve ortalama fiyat. 2020–2024 yıllık CSV dosyaları olarak, 2025 ise günlük bülten biçiminde (iki sütunlu sayfa düzeni, Türkçe Windows kodlaması) yayımlanıyor. İkisini aynı tabloya indirdim: <strong>{f(H["ham_satir"],0)} fiyat satırı</strong>, {f(len(H["yil"]),0)} yıl, {f(sum(v["gun"] for v in H["yil"].values()),0)} işlem günü.</p>
<p>Temizlikte az şey çıktı: asgari fiyatı azamiden büyük {H["asgari_azamiden_buyuk"]} satır ve {H["tekrar"]} tekrar. Asıl sorun ürün adlarıydı. Aynı ürün yıllar içinde &ldquo;BİBER SİVRİ&rdquo;, &ldquo;Biber Sivri&rdquo;, &ldquo;BIBER  SIVRI&rdquo; gibi farklı yazılıyor; harfleri ve boşlukları tek biçime indiren bir anahtarla eşledim. Altı yılın hepsinde aynı birimle görünen <strong>{A["kapsam"]["urun"]} ürün</strong> ({A["kapsam"]["tur"]["SEBZE"]} sebze, {A["kapsam"]["tur"]["MEYVE"]} meyve, {A["kapsam"]["tur"].get("İTHAL",0)} ithal) analizin sabit sepetini oluşturuyor: {f(A["kapsam"]["satir"],0)} satır.</p>
<p>Bir tuzak: veri setindeki &ldquo;ortalama fiyat&rdquo; alanı, satış hacmine göre ağırlıklı bir ortalama <strong>değil</strong>. Bütün satırlarda asgari ile azaminin tam ortası. Yani hangi fiyattan ne kadar mal satıldığını bilmiyoruz; bu analiz fiyat aralığının orta noktasını izliyor.</p>
<h2 id="yontem">Hal sepeti endeksi nasıl kuruldu?</h2>
<p>Her ürün için aylık fiyat, o ayın günlük fiyatlarının medyanı (en az beş işlem günü olan aylar). Sonra her ürünün fiyatını <strong>bir yıl önceki aynı ayla</strong> karşılaştırdım ve bu oranların ağırlıksız geometrik ortalamasını aldım (Jevons endeksi). Aydan aya zincirleme yerine aynı ayla karşılaştırmanın nedeni mevsimsellik: kiraz yalnızca yazın, mandalina yalnızca kışın halde. Ardışık aylarda sepetin içeriği değişir ve endeks kendi kendine sıçrar.</p>
<p>TÜFE için TCMB'nin yayımladığı aylık değişimleri zincirledim. Zincirden hesaplanan yıllık oranlar, yayımlanan yıllık oranlarla en fazla 0,04 puan farklı; seri tutarlı.</p>
<h2 id="yillik">Hal sepeti her yıl TÜFE'nin önünde</h2>
{fig("Yıllık değişim: hal sepeti ve TÜFE", g["yillik"])}
<div class="table-wrap"><table class="sg-num"><thead><tr><th scope="col">Yıl</th><th scope="col">Hal sepeti</th><th scope="col">TÜFE</th><th scope="col">Fark (puan)</th><th scope="col">Ürün-ay eşleşmesi</th></tr></thead><tbody>{yt}</tbody></table></div>
<p>Beş yılın beşinde de hal sepeti TÜFE'den hızlı arttı; ama fark aynı değil. 2021'de neredeyse başa baş, <strong>2022'de {f(Y[1]["hal_deg"]-Y[1]["tufe_deg"])} puan</strong> önde. Kur şokunun, gübre ve mazot fiyatlarının aynı yıla denk geldiği dönem bu. 2023'te fark hâlâ {f(Y[2]["hal_deg"]-Y[2]["tufe_deg"])} puan. 2024 ve 2025'te fark birkaç puana iniyor. Birikimli etki büyük: 2025 ortalama fiyatları 2020'nin <strong>{f(hal)} katı</strong>; TÜFE'de bu çarpan {f(tuf)}.</p>
{fig("Aylık bakış: bir yıl önceki aynı aya göre değişim", g["aylik"])}
<p>Aylık seride gürültü büyük. {n_ay} ayın {ust}'inde hal sepetinin yıllık artışı TÜFE'yi geçiyor. Zirve {AYT[int(zay[5:])-1]} {zay[:4]}: <strong>{p(E["hal_yoy"][zi])}</strong>. 2025'in son aylarında artış TÜFE'nin altına iniyor; Aralık 2025'te {p(E["hal_yoy"][-1])}. Tek aylık değerlere bakarak &ldquo;gıda enflasyonu bitti&rdquo; ya da &ldquo;patladı&rdquo; demek bu yüzden riskli.</p>
<h2 id="reel">Hangi ürün gerçekten pahalandı?</h2>
<p>Nominal artış enflasyonun içinde kaybolur. Her ürün için 2020 ve 2025'te ikisinde de görülen ayları eşleştirip fiyatı TÜFE'ye böldüm; sonuç, ürünün <strong>genel fiyatlara göre</strong> ne kadar pahalandığı. {R["n"]} ürünün {R["artan"]}'si enflasyondan arındırıldıktan sonra da pahalanmış; medyan reel artış <strong>{p(R["medyan"]*100)}</strong>.</p>
{fig("Enflasyondan arındırılmış fiyat değişimi, 2020 → 2025 (en çok artan ve en az artan 10 ürün)", g["reel"])}
<p>Reel olarak ucuzlayan tek ürün kuru sarımsak ({p(sar["reel"]*100,0)}). Domatesin üç türü, karpuz ve taze soğan listenin en altında: bunlar da pahalandı, ama TÜFE'ye yakın hızda. Listenin başındaki can eriği yalnızca {ec["ay"]} ortak ayla hesaplanıyor; sezonu kısa ürünlerde bu oranları gösterge olarak okumak gerekiyor.</p>
<h2 id="mevsim">Domates hangi ay ucuz?</h2>
<p>Mevsim etkisini enflasyondan ayırmak için her ürünün reel fiyatını kendi yıl ortalamasına böldüm ve altı yılın aynı aylarını ortaladım. Aşağıdaki tabloda sıfır, ürünün yıl ortalaması; artı değerler pahalı, eksi değerler ucuz ay.</p>
{fig("Mevsimsel fiyat endeksi: yıl ortalamasından sapma (%)", g["mevsim"])}
<p>Pembe domates en ucuz <strong>Eylül'de</strong> (yıl ortalamasının {p((1-min(dp["aylar"]))*100,0)} altında), en pahalı <strong>Nisan'da</strong> ({p((max(dp["aylar"])-1)*100,0)} üstünde). Salkım domateste ucuz ay Haziran. Mevsimin en sert olduğu ürünler örtü altı sebzeleri: sivri biber Mart'ta Mayıs'ın <strong>{f(bs["genlik"])} katı</strong>, salatalık ve patlıcan Şubat'ta yaz fiyatının iki katından fazla. Maydanoz gibi yıl boyu yetişen yeşilliklerde fark yüzde on civarında kalıyor. Sabit sepetteki tipik bir ürün için en pahalı ay, en ucuz ayın {f(mg,2)} katı.</p>
<h2 id="oynaklik">Oynaklık: aynı gün, aynı ürün, iki buçuk kat fark</h2>
<p>İki ayrı oynaklık var. Birincisi zaman içinde: aydan aya reel fiyat değişiminin standart sapması. Sebzelerde medyan <strong>{p(O["tur_medyan"]["SEBZE"]*100,0)}</strong>, meyvelerde {p(O["tur_medyan"]["MEYVE"]*100,0)}, ithal ürünlerde {p(O["tur_medyan"]["İTHAL"]*100,0)}. Depolanabilen ve yıl boyu ithal edilen ürünler sakin; açık tarlada yetişen ve hızla bozulan ürünler oynak.</p>
<div class="table-wrap"><table class="sg-num"><thead><tr><th scope="col">En oynak 5 ürün</th><th scope="col">Aylık reel değişim (std)</th><th scope="col">Gün içi makas</th></tr></thead><tbody>{osat(O["en_oynak"])}</tbody></table></div>
<div class="table-wrap"><table class="sg-num"><thead><tr><th scope="col">En sakin 5 ürün</th><th scope="col">Aylık reel değişim (std)</th><th scope="col">Gün içi makas</th></tr></thead><tbody>{osat(O["en_sakin"])}</tbody></table></div>
<p>İkincisi aynı gün içinde: azami ile asgari fiyat arasındaki farkın ortalamaya oranı. Medyan değer {f(O["makas_medyan"],2)}; yani aynı gün, aynı halde aynı ürünün en pahalısı en ucuzunun yaklaşık <strong>iki buçuk katı</strong>. Bu fark kalite ve boy farkını gösteriyor. Tek bir &ldquo;domates fiyatı&rdquo; konuşmak bu yüzden yanıltıcı.</p>
<h2 id="sinirlar">Bu analiz neyi söylemiyor?</h2>
<ul>
<li><strong>Hal fiyatı, market fiyatı değil.</strong> Toptan fiyat; nakliye, fire ve perakende marjı eklenmemiş. Market raflarındaki artış farklı olabilir.</li>
<li><strong>Sepet ağırlıksız.</strong> Maydanoz ile domates aynı ağırlıkta. TÜFE ise harcama payına göre ağırlıklı ve hizmetleri de içeriyor. Daha adil bir karşılaştırma TÜİK'in taze meyve-sebze alt endeksiyle yapılır.</li>
<li><strong>Tek şehir.</strong> İzmir halinin fiyatları Türkiye geneli için gösterge, ama aynısı değil.</li>
<li><strong>Ortalama fiyat bir orta nokta.</strong> Satış hacmi verisi olmadığı için hangi fiyattan ne kadar satıldığı bilinmiyor.</li>
</ul>
<h2 id="sonuc">Sonuç</h2>
<p>Altı yıllık hal verisi üç şeyi açıkça gösteriyor. Sebze-meyve fiyatları bu dönemde genel enflasyondan hızlı arttı ve farkın büyük kısmı 2022'de açıldı. Ürünlerin neredeyse hepsi reel olarak pahalandı; ucuzlayan tek ürün kuru sarımsak. Mevsim etkisi o kadar büyük ki aynı ürün yılın iki ayı arasında iki buçuk kat fiyat değiştirebiliyor; aylık enflasyon yorumlarında bunu hesaba katmak gerekiyor.</p>
<p>Teslimat tek dosyalık, çevrimdışı çalışan bir HTML rapor ve kaynak dosyalardan dört Python betiğiyle yeniden üretilebilen çıktılar.</p>
'''
    return f'''
<p id="en-intro">Fruit and vegetable prices are the noisiest item in inflation: tomatoes rise by half one month and halve the next. In this project I combined the wholesale market prices published as open data by İzmir Metropolitan Municipality, <strong>from the first trading day of 2020 to the last day of 2025</strong>, into one table and compared them with the CPI. Six years in one line: <strong>the wholesale basket rose {f(hal)}-fold, the CPI {f(tuf)}-fold</strong>.</p>
<div class="stat-grid">
<div class="stat-item"><strong>{f(hal)}× / {f(tuf)}×</strong><span>Wholesale basket and CPI, 2020 to 2025</span></div>
<div class="stat-item"><strong>{p(Y[1]["hal_deg"])}</strong><span>Basket's annual rise in 2022 (CPI {p(Y[1]["tufe_deg"])})</span></div>
<div class="stat-item"><strong>{R["artan"]} / {R["n"]}</strong><span>Items dearer even after removing inflation</span></div>
<div class="stat-item"><strong>{f(bs["genlik"])}×</strong><span>Green pepper's March price vs its May price</span></div>
</div>
<h2 id="en-data">Data and scope</h2>
<p>The source is the <strong>fruit and vegetable wholesale market prices</strong> on İzmir Metropolitan Municipality's open data portal: minimum, maximum and average price for every item on every trading day. 2020–2024 come as yearly CSV files; 2025 comes as a daily bulletin (two-column page layout, Turkish Windows encoding). I brought both into one table: <strong>{f(H["ham_satir"],0)} price rows</strong>, {len(H["yil"])} years, {f(sum(v["gun"] for v in H["yil"].values()),0)} trading days.</p>
<p>Cleaning removed little: {H["asgari_azamiden_buyuk"]} rows whose minimum exceeded the maximum and {H["tekrar"]} duplicates. The real problem was item names: the same item is spelt differently across years, so I matched them with a key that normalises letters and spaces. The <strong>{A["kapsam"]["urun"]} items</strong> seen in all six years with the same unit ({A["kapsam"]["tur"]["SEBZE"]} vegetables, {A["kapsam"]["tur"]["MEYVE"]} fruits, {A["kapsam"]["tur"].get("İTHAL",0)} imported) form the fixed basket: {f(A["kapsam"]["satir"],0)} rows.</p>
<p>One trap: the dataset's &ldquo;average price&rdquo; field is <strong>not</strong> volume-weighted. In every row it is exactly the midpoint of the minimum and maximum. We do not know how much was sold at which price; this analysis tracks the midpoint of the price range.</p>
<h2 id="en-method">How the basket index was built</h2>
<p>Each item's monthly price is the median of that month's daily prices (months with at least five trading days). I then compared each item's price with <strong>the same month a year earlier</strong> and took the unweighted geometric mean of those ratios (a Jevons index). Same-month comparison rather than month-to-month chaining avoids seasonality artefacts: cherries are only in the market in summer, mandarins only in winter, so the basket's contents change between consecutive months.</p>
<p>For the CPI I chained the monthly changes published by the Central Bank of Türkiye. Annual rates computed from the chain differ from the published annual rates by at most 0.04 points.</p>
<h2 id="en-annual">The basket outran the CPI every year</h2>
{fig("Annual change: wholesale basket and CPI", g["yillik"])}
<p>The basket rose faster than the CPI in all five years, but by very different margins: almost level in 2021, <strong>{f(Y[1]["hal_deg"]-Y[1]["tufe_deg"])} points ahead in 2022</strong>, when the currency shock and fertiliser and diesel prices hit together, still {f(Y[2]["hal_deg"]-Y[2]["tufe_deg"])} points ahead in 2023, and only a few points ahead in 2024 and 2025. The cumulative effect is large: average 2025 prices are <strong>{f(hal)} times</strong> those of 2020, against {f(tuf)} for the CPI.</p>
{fig("Monthly view: change against the same month a year earlier", g["aylik"])}
<p>The monthly series is noisy. In {ust} of {n_ay} months the basket's annual rise exceeds the CPI's. The peak is {AYE[int(zay[5:])-1]} {zay[:4]}: <strong>{p(E["hal_yoy"][zi])}</strong>. In the last months of 2025 the rise falls below the CPI; {p(E["hal_yoy"][-1])} in December 2025. Reading single months as &ldquo;food inflation is over&rdquo; or &ldquo;has exploded&rdquo; is risky.</p>
<h2 id="en-real">Which items really got dearer?</h2>
<p>Nominal rises disappear inside inflation. For each item I matched the months seen in both 2020 and 2025 and divided the price by the CPI: the result is how much dearer the item became <strong>relative to prices in general</strong>. {R["artan"]} of {R["n"]} items rose even after removing inflation; the median real rise is <strong>{p(R["medyan"]*100)}</strong>.</p>
{fig("Inflation-adjusted price change, 2020 → 2025 (10 largest and 10 smallest rises)", g["reel"])}
<p>The only item that got cheaper in real terms is dry garlic ({p(sar["reel"]*100,0)}). Three kinds of tomato, watermelon and spring onion sit at the bottom: they too rose, but close to the CPI. Green plum at the top is computed from only {ec["ay"]} shared months; for short-season items these ratios are indicative.</p>
<h2 id="en-season">When are tomatoes cheap?</h2>
<p>To separate seasonality from inflation I divided each item's real price by its own yearly average and averaged the same months across the six years. Zero is the item's yearly average; positive values are dear months, negative values cheap ones.</p>
{fig("Seasonal price index: deviation from the yearly average (%)", g["mevsim"])}
<p>Pink tomatoes are cheapest in <strong>September</strong> ({p((1-min(dp["aylar"]))*100,0)} below the yearly average) and dearest in <strong>April</strong> ({p((max(dp["aylar"])-1)*100,0)} above). For vine tomatoes the cheap month is June. Greenhouse vegetables have the sharpest seasons: green pepper in March costs <strong>{f(bs["genlik"])} times</strong> its May price, cucumber and aubergine in February more than twice their summer price. For year-round greens such as parsley the gap stays around ten per cent. For a typical item in the basket, the dearest month costs {f(mg,2)} times the cheapest.</p>
<h2 id="en-vol">Volatility: same day, same item, two and a half times</h2>
<p>There are two kinds of volatility. The first is over time: the standard deviation of month-to-month real price changes. The median is <strong>{p(O["tur_medyan"]["SEBZE"]*100,0)}</strong> for vegetables, {p(O["tur_medyan"]["MEYVE"]*100,0)} for fruit and {p(O["tur_medyan"]["İTHAL"]*100,0)} for imported items. Storable, year-round imported items are calm; perishable open-field crops are volatile.</p>
<div class="table-wrap"><table class="sg-num"><thead><tr><th scope="col">5 most volatile items</th><th scope="col">Monthly real change (sd)</th><th scope="col">Intraday spread</th></tr></thead><tbody>{osat(O["en_oynak"])}</tbody></table></div>
<div class="table-wrap"><table class="sg-num"><thead><tr><th scope="col">5 calmest items</th><th scope="col">Monthly real change (sd)</th><th scope="col">Intraday spread</th></tr></thead><tbody>{osat(O["en_sakin"])}</tbody></table></div>
<p>The second is within a day: the gap between maximum and minimum price relative to the average. The median is {f(O["makas_medyan"],2)}, meaning that on the same day, in the same market, the dearest lot of an item costs about <strong>two and a half times</strong> the cheapest. That gap reflects quality and size grades, which is why talking about one &ldquo;tomato price&rdquo; is misleading.</p>
<h2 id="en-limits">What this analysis does not say</h2>
<ul>
<li><strong>Wholesale is not retail.</strong> Transport, waste and retail margins are not included; supermarket prices may move differently.</li>
<li><strong>The basket is unweighted.</strong> Parsley weighs as much as tomatoes. The CPI is weighted by spending and includes services; a fairer comparison would use TurkStat's fresh fruit and vegetable sub-index.</li>
<li><strong>One city.</strong> İzmir's market is indicative of Türkiye, not identical to it.</li>
<li><strong>The average price is a midpoint.</strong> Without sales volumes we do not know how much sold at which price.</li>
</ul>
<h2 id="en-conclusion">Conclusion</h2>
<p>Six years of market data show three things clearly. Fruit and vegetable prices rose faster than general inflation, and most of the gap opened in 2022. Almost every item got dearer in real terms; the only exception is dry garlic. Seasonality is so strong that the same item can change price two-and-a-half-fold between two months of the year, which monthly inflation commentary needs to account for.</p>
<p>The deliverable is a single-file, offline HTML report plus outputs reproducible from the source files with four Python scripts.</p>
'''
