"""Izmir BB hal fiyatlari: 2020-2024 yillik CSV + 2025 gunluk bulten -> tek tablo (cikti/hal.pkl)."""
import re, json, glob, pandas as pd, numpy as np
from pathlib import Path
K = Path(__file__).resolve().parents[1]; V = K / "veri" / "acik"; C = K / "cikti"

TR = str.maketrans("ıiçğöşü", "IİÇĞÖŞÜ")
def ad(s):                                    # urun adini tek bicime getir
    s = re.sub(r"\s+", " ", str(s).translate(TR).upper().strip())
    return s.replace("( ", "(").replace(" )", ")")
def sayi(x):
    x = str(x).strip().replace(",", ".")
    try: return float(x)
    except ValueError: return np.nan
TUR = {"SEBZE": "SEBZE", "MEYVE": "MEYVE", "İTHAL": "İTHAL", "İTHAL..": "İTHAL"}

parca = []
for f in sorted(glob.glob(str(V / "izbb-sebzemeyve-hal-fiyatlari_20*.csv"))):
    d = pd.read_csv(f, sep=";", encoding="utf-8-sig", dtype=str)
    parca.append(pd.DataFrame({"tarih": pd.to_datetime(d.TARIH), "tur": d.MAL_TURU.map(lambda s: TUR[ad(s)]),
        "urun": d.MAL_ADI.map(ad), "birim": d.BIRIM.map(ad), "asgari": d.ASGARI_UCRET.map(sayi),
        "azami": d.AZAMI_UCRET.map(sayi), "ort": d.ORTALAMA_UCRET.map(sayi), "kaynak": Path(f).name}))

# 2025: bulten bicimi (her gun x mal tipi icin iki sutunlu liste), cp1254
satir, tarih, tur = [], None, None
for l in open(V / "hal_bulten_2025.csv", encoding="cp1254").read().splitlines():
    a = l.split(";")
    if l.startswith("Bülten Tarihi"): tarih = pd.to_datetime(a[4], format="%d.%m.%Y"); continue
    if l.startswith("Mal Tipi"): tur = TUR[ad(a[4])]; continue
    if not a[0].strip().isdigit(): continue
    for u, b, lo, hi, o in ((a[1], a[5], a[6], a[8], a[9]), (a[12] if len(a) > 12 else "", a[14] if len(a) > 14 else "",
                             a[15] if len(a) > 15 else "", a[16] if len(a) > 16 else "", a[17] if len(a) > 17 else "")):
        if u.strip(): satir.append((tarih, tur, ad(u), ad(b), sayi(lo), sayi(hi), sayi(o), "hal_bulten_2025.csv"))
parca.append(pd.DataFrame(satir, columns=["tarih", "tur", "urun", "birim", "asgari", "azami", "ort", "kaynak"]))
d = pd.concat(parca, ignore_index=True)

ham = len(d)
eksik = d.ort.isna() | (d.ort <= 0)
ters = d.asgari > d.azami
tekrar = d.duplicated(["tarih", "tur", "urun", "birim"])
d = d[~eksik & ~ters & ~tekrar].copy()
# ortalama, asgari-azami ortasindan cok saparsa giris hatasi say
sap = (d.ort - (d.asgari + d.azami) / 2).abs() > 0.01 + 0.02 * d.ort
d["yil"] = d.tarih.dt.year; d["ay"] = d.tarih.dt.month
d.to_pickle(C / "hal.pkl")
ozet = {"ham_satir": ham, "eksik_ya_da_sifir": int(eksik.sum()), "asgari_azamiden_buyuk": int(ters.sum()), "tekrar": int(tekrar.sum()),
        "temiz_satir": len(d), "ortalama_ortadan_sapan": int(sap.sum()), "urun": int(d.urun.nunique()),
        "yil": {int(y): {"satir": int(len(g)), "gun": int(g.tarih.nunique()), "urun": int(g.urun.nunique())} for y, g in d.groupby("yil")},
        "tur": d.tur.value_counts().to_dict(), "birim": d.birim.value_counts().to_dict(),
        "ilk": str(d.tarih.min().date()), "son": str(d.tarih.max().date())}
json.dump(ozet, open(C / "hazirlik.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(json.dumps(ozet, ensure_ascii=False, indent=1))
