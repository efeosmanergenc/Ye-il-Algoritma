import shutil
from pathlib import Path

ana_klasor = Path(".")
hedef_klasor = ana_klasor / "hazir_veriler"
hedef_klasor.mkdir(exist_ok=True)

sayac = 0
for csv_yolu in ana_klasor.rglob("*.csv"):
    if csv_yolu.parent == hedef_klasor:
        continue
    yeni_ad = f"veri_{sayac+1}_{csv_yolu.name.lower().replace(' ', '_')}"
    shutil.copy2(csv_yolu, hedef_klasor / yeni_ad)
    sayac += 1

print(f"Tamamlandi! {sayac} adet CSV dosyasi hazir_veriler klasorune kopyalandi.")