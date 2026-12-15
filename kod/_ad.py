"""Urun adlari: eslestirme anahtari ve okunur Turkce ad."""
import re
F = str.maketrans("İŞĞÜÖÇ", "ISGUOC")
def anahtar(s): return re.sub(r"[^A-Z0-9]", "", s.translate(F))
KEL = {"BIBER": "Biber", "SIVRI": "sivri", "DOLMA": "dolma", "KIRMIZI": "kırmızı", "KIL": "kıl", "ACI": "acı", "CILEK": "Çilek",
 "SOGAN": "Soğan", "TAZE": "taze", "KURU": "kuru", "PATLICAN": "Patlıcan", "UZUN": "uzun", "TOPAN": "topan", "ISPANAK": "Ispanak",
 "HAVUC": "Havuç", "LAHANA": "Lahana", "BEYAZ": "beyaz", "KABAK": "Kabak", "BAL": "bal", "SARIMSAK": "Sarımsak", "MUZ": "Muz",
 "ITHAL": "ithal", "YERLI": "yerli", "ELMA": "Elma", "STARKING": "Starking", "GOLDEN": "Golden", "AMASYA": "Amasya", "ARJANTIN": "arjantin",
 "ARMUT": "Armut", "DEVECI": "Deveci", "S.MARIA": "Santa Maria", "DOMATES": "Domates", "PEMBE": "pembe", "CHERRY": "çeri", "BEEF": "beef",
 "SALKIM": "salkım", "MARUL": "Marul", "KIVIRCIK": "kıvırcık", "AYSBERG": "aysberg", "LOLOROSSO": "lolorosso", "PAZI": "Pazı",
 "MANTAR": "Mantar", "TURP": "Turp", "PANCAR": "Pancar", "SALATALIK": "Salatalık", "SILOR": "silor", "ANANAS": "Ananas", "GREYFURT": "Greyfurt",
 "FASULYE": "Fasulye", "CALI": "çalı", "AYSE": "ayşe", "PATATES": "Patates", "CALMA": "çalma", "BROKOLI": "Brokoli", "DENIZ": "Deniz",
 "BORULCESI": "börülcesi", "BORULCE": "Börülce", "KEREVIZ": "Kereviz", "PIRASA": "Pırasa", "KARNABAHAR": "Karnabahar", "LIMON": "Limon",
 "LAMAS": "Lamas", "KARPUZ": "Karpuz", "HINDISTAN": "Hindistan", "CEVIZI": "cevizi", "AYVA": "Ayva", "NAR": "Nar", "MANDALINA": "Mandalina",
 "ERIK": "Erik", "ANJELIKA": "anjelika", "SALCALIK(RIO)": "salçalık (rio)", "YERELMASI": "Yerelması", "CAN": "can", "TARLA": "tarla", "MALTA": "Malta eriği", "ACUR": "Acur", "PEMBE": "pembe", "UZUM": "Üzüm", "SIYAH": "siyah", "YENI": "yeni", "(MAYER)": "(Mayer)", "PORTAKAL": "Portakal",
 "WASHINGTON": "Washington", "BURUKSEL": "Brüksel", "BAKLA": "Bakla", "NEKTARIN": "Nektarin", "SEFTALI": "Şeftali", "DARI(ADET)": "Mısır",
 "AVAKADO": "Avokado", "Y.DEREOTU": "Dereotu", "Y.NANE": "Nane", "Y.ROKA": "Roka", "Y.MAYDONOZ": "Maydanoz", "Y.TERE": "Tere",
 "KAVUN": "Kavun", "KIVI": "Kivi", "INCIR": "İncir", "KIRAZ": "Kiraz", "KAYISI": "Kayısı", "VISNE": "Vişne", "BAMYA": "Bamya", "BEZELYE": "Bezelye",
 "ENGINAR": "Enginar", "BARBUNYA": "Barbunya", "SEMIZ": "Semiz", "OTU": "otu", "KESTANE": "Kestane", "TERE": "Tere", "HURMA": "Hurma",
 "CENNET": "Cennet", "ELMASI": "elması", "MUSMULA": "Muşmula", "DUT": "Dut", "KOK": "kök", "ROKA": "Roka", "YAPRAK": "Yaprak", "ZENCEFIL": "Zencefil"}
def guzel(s):
    t = s.translate(F).replace("  ", " ")
    w = [KEL.get(x, x.capitalize()) for x in t.split(" ")]
    return " ".join(w)

EN_AD = {"Karpuz": "Watermelon", "Deniz börülcesi": "Samphire", "Fasulye çalı": "Runner beans", "Brokoli": "Broccoli", "Karnabahar": "Cauliflower",
 "Muz ithal": "Banana (imported)", "Elma Amasya": "Apple (Amasya)", "Armut Santa Maria": "Pear (Santa Maria)", "Maydanoz": "Parsley", "Armut Deveci": "Pear (Deveci)",
 "Biber sivri": "Green pepper (sivri)", "Patlıcan uzun": "Aubergine (long)", "Salatalık silor": "Cucumber", "Çilek": "Strawberry", "Domates pembe": "Tomato (pink)",
 "Domates salkım": "Tomato (vine)", "Ispanak": "Spinach", "Lahana beyaz": "White cabbage", "Kabak taze": "Courgette", "Soğan kuru": "Onion (dry)", "Elma Golden": "Apple (Golden)",
 "Erik can": "Green plum", "Greyfurt": "Grapefruit", "Erik anjelika": "Plum (Angeleno)", "Malta eriği": "Loquat", "Acur": "Armenian cucumber", "Nektarin beyaz": "Nectarine (white)",
 "Şeftali": "Peach", "Kabak bal": "Pumpkin", "Yerelması": "Jerusalem artichoke", "Sarımsak kuru": "Garlic (dry)", "Domates tarla": "Tomato (field)",
 "Domates salçalık (rio)": "Tomato (paste, rio)", "Biber dolma": "Bell pepper", "Soğan taze": "Spring onion", "Biber kıl acı": "Hot pepper (thin)"}
