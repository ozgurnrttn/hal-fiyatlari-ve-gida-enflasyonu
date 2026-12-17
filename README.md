# Hal Fiyatları ve Gıda Enflasyonu

İzmir Büyükşehir Belediyesi'nin açık veri olarak yayımladığı sebze-meyve hal fiyatlarının (2020–2025) TÜFE ile karşılaştırması.
Site sayfası: https://ozgurnurettinozturk.com/hal-fiyatlari-ve-gida-enflasyonu

<!-- ozet -->
## Özet

| | |
|---|---|
| **Sorun** | Sebze ve meyve fiyatları enflasyonun en gürültülü kalemi. Hal fiyatları genel enflasyondan ne kadar farklı seyretti ve aylık dalgalanmanın ne kadarı mevsimden geliyor? |
| **Yaklaşım** | İzmir Büyükşehir Belediyesi'nin açık hal verisinden 2020–2025 arası 178.445 fiyat satırını tek tabloya indirdim, 86 ürünlük bir hal sepeti kurdum ve TÜFE ile karşılaştırdım; ürünleri enflasyondan arındırıp mevsim etkisini ayrıca ölçtüm. |
| **Bulgu** | Hal sepeti altı yılda 11,8 kat, TÜFE 6,8 kat arttı; farkın büyük kısmı 2022'de açıldı. Ürünlerin 82'si enflasyondan arındırınca da pahalandı. Aynı ürün yılın iki ayı arasında iki buçuk kat fiyat değiştirebiliyor. |
| **Önerilen aksiyon** | Aylık gıda enflasyonu yorumlanırken mevsim etkisini ayırmak ve aynı ayı geçen yılla karşılaştırmak; tek bir ayın sıçramasından sonuç çıkarmamak. |
<!-- /ozet -->

## Rapor ne yapıyor?

- 2020–2024 yıllık CSV'leri ve 2025 günlük bülten dosyasını tek tabloya indirir (178.445 fiyat satırı, 1.832 işlem günü).
- Yıllar içinde farklı yazılan ürün adlarını tek anahtarla eşler; altı yılın hepsinde aynı birimle görülen **86 ürünlük** sabit sepeti kurar.
- Her ürünü bir yıl önceki aynı ayla karşılaştırıp ağırlıksız geometrik ortalama (Jevons) ile **hal sepeti endeksi** hesaplar ve TCMB'nin yayımladığı TÜFE aylık değişimleriyle karşılaştırır.
- Ürün bazında enflasyondan arındırılmış (reel) fiyat değişimi, mevsimsel fiyat endeksi ve iki tür oynaklık (aydan aya ve gün içi makas) çıkarır.

## Öne çıkan bulgular

- 2020'den 2025'e hal sepeti **11,8 kat**, TÜFE **6,8 kat** arttı.
- Beş yılın beşinde de hal sepeti TÜFE'den hızlı arttı; fark en çok 2022'de açıldı.
- 83 ürünün 82'si enflasyondan arındırıldıktan sonra da pahalandı; medyan reel artış %71,9. Reel olarak ucuzlayan tek ürün kuru sarımsak.
- Pembe domates en ucuz Eylül'de, en pahalı Nisan'da. Sivri biberin Mart fiyatı Mayıs fiyatının 2,6 katı.
- Aynı gün aynı üründe azami fiyat, asgari fiyatın yaklaşık 2,5 katı (medyan).
- Veri setindeki "ortalama fiyat" alanı satış hacmine göre ağırlıklı değil: bütün satırlarda asgari ile azaminin tam ortası.

### Yıllık değişim

| Yıl | Hal sepeti | TÜFE | Fark (puan) |
|---|---|---|---|
| 2021 | %21,2 | %19,6 | 1,6 |
| 2022 | %137,1 | %72,3 | 64,8 |
| 2023 | %85,5 | %53,9 | 31,7 |
| 2024 | %61,1 | %58,5 | 2,6 |
| 2025 | %38,0 | %34,9 | 3,2 |

### Reel değişim, 2020 → 2025 (en çok ve en az artan beşer ürün)

| Ürün | Reel | Nominal | Ortak ay |
|---|---|---|---|
| Erik can | %403 | %3.295 | 3 |
| Deniz börülcesi | %286 | %2.514 | 12 |
| Greyfurt | %213 | %2.016 | 12 |
| Erik anjelika | %197 | %1.958 | 6 |
| Malta eriği | %173 | %1.729 | 3 |
| Sarımsak kuru | %−7 | %527 | 12 |
| Karpuz | %12 | %661 | 8 |
| Domates tarla | %13 | %688 | 4 |
| Domates salçalık (rio) | %16 | %710 | 4 |
| Domates pembe | %18 | %699 | 12 |

## Dosyalar

| Dosya | İçerik |
|---|---|
| `kod/01_hazirla.py` | Ham dosyaları okur, temizler, tek tabloya indirir (`cikti/hal.pkl`, `cikti/hazirlik.json`) |
| `kod/02_analiz.py` | Sepet endeksi, reel değişim, mevsimsellik, oynaklık (`cikti/analiz.json`, `cikti/aylik_fiyat.csv`) |
| `kod/03_grafik.py` | SVG grafikler (`cikti/grafik.json`) |
| `kod/04_rapor.py` | Tek dosyalık çevrimdışı rapor (`rapor.html`) |
| `kod/_ad.py`, `kod/_govde.py`, `kod/stil.css` | Ürün adı eşleme, rapor metni, stil |
| `rapor.html` | Rapor |

Ham veri (`veri/`) ve ara `.pkl` dosyası depoya alınmadı; nasıl indirileceği `VERI.md` dosyasında.

## Çalıştırma

```
pip install -r requirements.txt
cd kod
python 01_hazirla.py && python 02_analiz.py && python 03_grafik.py && python 04_rapor.py
```

## Sınırlar

Hal fiyatı toptan fiyattır, market fiyatı değildir. Sepet ağırlıksızdır, TÜFE ise harcama payına göre ağırlıklıdır ve hizmetleri de içerir. Veri yalnızca İzmir haline aittir.
