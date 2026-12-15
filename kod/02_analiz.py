"""Hal sepeti endeksi, TUFE karsilastirmasi, reel degisim, mevsimsellik, oynaklik -> cikti/analiz.json"""
import json, numpy as np, pandas as pd
from pathlib import Path
from _ad import anahtar, guzel
K = Path(__file__).resolve().parents[1]; C = K / "cikti"
d = pd.read_pickle(C / "hal.pkl"); d["k"] = d.urun.map(anahtar)
# sabit kapsam: alti yilin hepsinde ayni birimle gorulen urunler
g = d.groupby(["k", "birim"]).yil.nunique(); SABIT = g[g == 6].index
d = d.set_index(["k", "birim"]).loc[SABIT].reset_index()
ADI = d.groupby(["k", "birim"]).urun.agg(lambda s: s.value_counts().index[0]).map(guzel)
TUR = d.groupby(["k", "birim"]).tur.agg(lambda s: s.mode()[0])
d["id"] = list(zip(d.k, d.birim))

# TUFE: aylik degisimlerden endeks, Aralik 2019 = 100
t = pd.read_csv(K / "veri" / "tufe_tcmb.csv"); t["e"] = 100 * (1 + t.aylik / 100).cumprod()
t["e"] = t.e / t.loc[t.ay == "2019-12", "e"].iloc[0] * 100
t["donem"] = pd.PeriodIndex(t.ay, freq="M"); TUFE = t.set_index("donem").e

# urun x ay fiyat: gunluk ortalama fiyatlarin medyani
d["donem"] = d.tarih.dt.to_period("M")
P = d.groupby(["id", "donem"]).ort.median().unstack()          # satir urun, sutun ay
gun = d.groupby(["id", "donem"]).size().unstack()
P = P.where(gun >= 5)                                            # ayda en az 5 islem gunu
ay = P.columns

# --- Hal sepeti endeksi: her urunu bir yil onceki AYNI ayla karsilastir (mevsimsel giris-cikis kaymasi olmasin)
#     aylik yillik degisim = (urun, ay) ciftlerinin Jevons ortalamasi; yillik degisim = o yilin tum ciftleri
T = TUFE.reindex(ay)
yoy, n_esl = {}, []
for b in ay[12:]:
    r = np.log(P[b] / P[b - 12]).dropna(); n_esl.append(len(r)); yoy[b] = float(np.expm1(r.mean()) * 100)
yoy = pd.Series(yoy); tyoy = (T / T.shift(12) - 1).dropna() * 100
yillik, seviye = [], {2020: 100.0}
for y in range(2021, 2026):
    r = pd.concat([np.log(P[pd.Period(f"{y}-{m:02d}", "M")] / P[pd.Period(f"{y-1}-{m:02d}", "M")]) for m in range(1, 13)]).dropna()
    h = float(np.expm1(r.mean()) * 100)
    tt = float(T[[p for p in ay if p.year == y]].mean() / T[[p for p in ay if p.year == y - 1]].mean() * 100 - 100)
    seviye[y] = seviye[y - 1] * (1 + h / 100)
    yillik.append({"yil": y, "hal_deg": h, "tufe_deg": tt, "cift": int(len(r))})
tseviye = {y: float(T[[p for p in ay if p.year == y]].mean() / T[[p for p in ay if p.year == 2020]].mean() * 100) for y in range(2020, 2026)}
toplam = {"hal": seviye[2025] / 100, "tufe": tseviye[2025] / 100}
# --- 2020 -> 2025 reel degisim (yillik ortalama fiyat / yillik ortalama TUFE)
R = P.div(T, axis=1) * 100                                     # Aralik 2019 lirasiyla
Ry = R.T.groupby(R.columns.year).mean().T
reel, nom, nay = {}, {}, {}
for i in P.index:                                   # yalnizca iki yilda da gorulen aylar
    m = [mm for mm in range(1, 13) if pd.notna(P.at[i, pd.Period(f"2020-{mm:02d}", "M")]) and pd.notna(P.at[i, pd.Period(f"2025-{mm:02d}", "M")])]
    if len(m) < 3: continue
    a = np.array([P.at[i, pd.Period(f"2020-{mm:02d}", "M")] for mm in m]); b = np.array([P.at[i, pd.Period(f"2025-{mm:02d}", "M")] for mm in m])
    ta = np.array([T[pd.Period(f"2020-{mm:02d}", "M")] for mm in m]); tb = np.array([T[pd.Period(f"2025-{mm:02d}", "M")] for mm in m])
    nom[i] = float(np.expm1(np.log(b / a).mean())); reel[i] = float(np.expm1(np.log((b / tb) / (a / ta)).mean())); nay[i] = len(m)
reel = pd.Series(reel).sort_values(); nom = pd.Series(nom); ok = reel.index
# --- mevsimsellik: reel fiyat / o yilin reel ortalamasi, yillar boyunca geometrik ortalama
lr = np.log(R); yo = lr.T.groupby(lr.columns.year).transform("mean").T
s = (lr - yo).T.groupby(lr.columns.month).mean().T              # urun x ay (log)
ycnt = P.notna().T.groupby(P.columns.year).sum().T
yil_tam = (ycnt >= 11).sum(axis=1) >= 5                          # en az 5 yil, yilin 11 ayinda var
S = np.exp(s[yil_tam])
mev = pd.DataFrame({"ucuz_ay": S.idxmin(axis=1), "pahali_ay": S.idxmax(axis=1), "en_dusuk": S.min(axis=1), "en_yuksek": S.max(axis=1)})
mev["genlik"] = mev.en_yuksek / mev.en_dusuk

# --- oynaklik: hal ici makas ve aydan aya reel degisim
d["makas"] = (d.azami - d.asgari) / d.ort
mak = d.groupby("id").makas.median()
ayl = np.log(R).diff(axis=1)
oyn = ayl.std(axis=1)[ayl.notna().sum(axis=1) >= 40]

def kayit(i, **e): return {"ad": ADI[i], "birim": i[1], "tur": TUR[i], **{k: (round(float(v), 4) if isinstance(v, (float, np.floating)) else v) for k, v in e.items()}}
out = {
 "kapsam": {"urun": len(SABIT), "gun": int(d.tarih.nunique()), "satir": len(d), "ay": len(ay), "ilk_ay": str(ay[0]), "son_ay": str(ay[-1]),
            "tur": {k: int(v) for k, v in TUR.value_counts().items()}, "eslesen_urun_medyan": float(np.median(n_esl)), "eslesen_urun_min": int(min(n_esl))},
 "endeks": {"ay": [str(p) for p in yoy.index], "hal_yoy": [round(x, 2) for x in yoy], "tufe_yoy": [round(float(tyoy[p]), 2) for p in yoy.index]},
 "seviye": {"hal": {str(k): round(v, 2) for k, v in seviye.items()}, "tufe": {str(k): round(v, 2) for k, v in tseviye.items()}},
 "yillik": [{k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()} for r in yillik],
 "toplam": {k: round(float(v), 4) for k, v in toplam.items()},
 "reel": {"n": int(len(ok)), "medyan": float(reel.median()), "artan": int((reel > 0).sum()),
          "en_cok_artan": [kayit(i, reel=reel[i], nominal=nom[i], ay=nay[i]) for i in reel.index[::-1][:10]],
          "en_cok_dusen": [kayit(i, reel=reel[i], nominal=nom[i], ay=nay[i]) for i in reel.index[:10]],
          "tum": [kayit(i, reel=reel[i], nominal=nom[i], ay=nay[i]) for i in reel.index]},
 "mevsim": {"n": int(len(mev)), "urun": [kayit(i, ucuz_ay=int(r.ucuz_ay), pahali_ay=int(r.pahali_ay), genlik=r.genlik,
             aylar=[round(float(x), 4) for x in S.loc[[i]].values[0]]) for i, r in mev.sort_values("genlik", ascending=False).iterrows()]},
 "oynaklik": {"makas_medyan": float(mak.median()),
              "en_oynak": [kayit(i, aylik_std=oyn[i], makas=mak[i]) for i in oyn.sort_values(ascending=False).index[:10]],
              "en_sakin": [kayit(i, aylik_std=oyn[i], makas=mak[i]) for i in oyn.sort_values().index[:10]],
              "tur_medyan": {k: float(oyn[[i for i in oyn.index if TUR[i] == k]].median()) for k in ("SEBZE", "MEYVE", "İTHAL")}},
}
json.dump(out, open(C / "analiz.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
P.index = [ADI[i] + " (" + i[1].lower() + ")" for i in P.index]; P.columns = [str(c) for c in P.columns]
P.round(2).to_csv(C / "aylik_fiyat.csv", encoding="utf-8-sig")
print(json.dumps({k: out[k] for k in ("kapsam", "yillik", "toplam")}, ensure_ascii=False, indent=1))
print("reel medyan", out["reel"]["medyan"], out["reel"]["artan"], "/", out["reel"]["n"])
for k in ("en_cok_artan", "en_cok_dusen"): print(k, [(r["ad"], round(r["reel"] * 100), round(r["nominal"] * 100)) for r in out["reel"][k]])
print([(r["ad"], r["ucuz_ay"], r["pahali_ay"], round(r["genlik"], 2)) for r in out["mevsim"]["urun"][:15]], out["mevsim"]["n"])
print(out["oynaklik"]["tur_medyan"], out["oynaklik"]["makas_medyan"], [(r["ad"], round(r["aylik_std"], 3)) for r in out["oynaklik"]["en_oynak"]], [(r["ad"], round(r["aylik_std"], 3)) for r in out["oynaklik"]["en_sakin"]])
