# Veri

## 1. İzmir hal fiyatları

Kaynak: İzmir Büyükşehir Belediyesi Açık Veri Portalı (https://acikveri.bizizmir.com), "Sebze Meyve Hal Fiyatları" veri seti.

`veri/acik/` klasörüne konacak dosyalar:

| Dosya | Biçim |
|---|---|
| `izbb-sebzemeyve-hal-fiyatlari_2020.csv` … `_2024.csv` | `;` ayraçlı, UTF-8 (BOM'lu). Sütunlar: TARIH, MAL_TURU, MAL_ADI, BIRIM, ASGARI_UCRET, AZAMI_UCRET, ORTALAMA_UCRET |
| `hal_bulten_2025.csv` | 2025 günlük bülteni. `;` ayraçlı, Windows-1254 kodlamalı; her gün × mal tipi için iki sütunlu liste |

Portal 2023 ve 2024 dosyalarını yıl eki olmadan yayımlıyor; indirdikten sonra yıl ekiyle yeniden adlandırın.

## 2. TÜFE

Kaynak: TCMB, İstatistikler › Enflasyon Verileri › Tüketici Fiyatları (TÜİK verisi, 2025=100). Aylık ve yıllık % değişimler 2019-01 … 2025-12 arası `veri/tufe_tcmb.csv` dosyasına `ay,yillik,aylik` başlığıyla yazıldı. Analiz yalnızca aylık değişimleri zincirleyerek kullanır; zincirden hesaplanan yıllık oranlar yayımlanan yıllık oranlarla en fazla 0,04 puan farklıdır.

## Temizlik özeti

- ham_satir: 178445
- eksik_ya_da_sifir: 0
- asgari_azamiden_buyuk: 16
- tekrar: 2
- temiz_satir: 178427
- ortalama_ortadan_sapan: 0
- urun: 227
- ilk: 2020-01-02
- son: 2025-12-31
