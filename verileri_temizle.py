import csv
from pathlib import Path

kaynak_klasor = Path("hazir_veriler")
hedef_klasor = Path("temiz_veriler")
hedef_klasor.mkdir(exist_ok=True)

temizlenen = 0
for dosya in sorted(kaynak_klasor.glob("veri_*.csv")):
    with open(dosya, mode="r", encoding="utf-8", errors="replace", newline="") as f:
        satirlar = list(csv.reader(f))
    if not satirlar:
        continue
    baslik = satirlar[0]
    yeni_govde = [
        [hucre.strip() if hucre.strip() != "" else "Eksik" for hucre in satir]
        for satir in satirlar[1:]
    ]
    with open(hedef_klasor / dosya.name, mode="w", encoding="utf-8", newline="") as f:
        yazici = csv.writer(f)
        yazici.writerow(baslik)
        yazici.writerows(yeni_govde)
    temizlenen += 1

print(f"Tamamlandi! {temizlenen} dosya temiz_veriler klasorune kaydedildi.")