# 📓 YEŞİL ALGORİTMA — Kronolojik Ekip Prompt Book (Yapay Zekâ İş Akışı Günlüğü)

Bu belge, **Yeşil Algoritma (COP31 İklim Veri & Analiz Platformu)** projesinin geliştirme sürecinde ekip üyelerinin veri toplama, kataloglama, eksik veri temizliği, GitHub teslimi ve arayüz/tasarım aşamalarında kullandığı en kritik yapay zekâ istemlerini (prompt) ve doğrulamaları **kronolojik sırayla** bir araya getirir.

---

## 🛠️ Aşama 1: Veri Toplama, Keşifsel İnceleme & Tematik Kataloglama

### 1. Veri Kaynaklarının Toplanması ve Standartlaştırılması `[Sen — Veri & Katalog]`
* **Sıra / Zaman:** Aşama 1 — Adım 1 (Başlangıç)
* **Prompt Özeti:** *"COP31 iklim krizi temaları doğrultusunda indirdiğimiz farklı veri dosyalarını tek bir yerde toplayıp standart isimlerle (`veri_1`–`veri_19`) incelemeye hazır hâle getirecek bir Python betiği (`verileri_topla.py` / `verileri_ozetle.py`) yaz."*
* **Çıktı & Doğrulama:** 19 ayrı veri seti `hazir_veriler/` altında standart isimlerle toplandı ve temel satır/sütun yapıları kontrol edildi.

### 2. Analiz & Görselleştirme İhtiyacının Netleştirilmesi `[Ekip Arkadaşı — Analiz / Tasarım]`
* **Sıra / Zaman:** Aşama 1 — Adım 2
* **Prompt Özeti:** *"[Arkadaşının bu aşamada yapay zekâya sorduğu temel soruyu veya analiz/tasarım hedefini buraya ekle — örn.: toplanan iklim ve etki verilerinden hangi özet metriklerin ve grafik türlerinin ön yüzde öne çıkarılması gerektiğini soran prompt]"*
* **Çıktı & Doğrulama:** Konu bazlı özet görünümü ve tematik filtreleme yaklaşımı ekip içinde kararlaştırıldı.

### 3. 5 Ana İklim Temasına Göre Kataloglama (`veri_katalogu.csv`) `[Sen — Veri & Katalog]`
* **Sıra / Zaman:** Aşama 1 — Adım 3
* **Prompt Özeti:** *"19 veri setini 5 ana COP31 temasına (**Kentsel Isı Adası**, **Sel ve Taşkın**, **Kuraklık ve Su Stresi**, **Deniz Seviyesinin Yükselmesi**, **İnsanlara Etkisi**) eşleyen katalog betiklerini (`katalog_olustur.py`, `konu_ozeti.py`) oluştur ve sınıflandırılmamış kayıt bırakma."*
* **Çıktı & Doğrulama:** Tüm 19 veri seti incelenerek `hazir_veriler/veri_katalogu.csv` güncellendi; `"Incelenecek"` yer tutucuları kaldırıldı.

---

## 🧹 Aşama 2: Veri Kalitesi Denetimi & Eksik Hücre Temizliği

### 4. Boş Hücre Yoğunluğu Analizi (`veri_incele.py`) `[Sen — Veri & Katalog]`
* **Sıra / Zaman:** Aşama 2 — Adım 1
* **Prompt Özeti:** *"CSV dosyalarındaki satır, sütun ve boş hücre sayılarını raporlayan bir kontrol betiği (`veri_incele.py`) yaz."*
* **Çıktı & Doğrulama:** `veri_1` ve `veri_2` dosyalarında 0 boş hücre; `veri_5_water_access.csv` (10.036), `veri_6_water_resources.csv` (7.028) ve `veri_7_water_stress_panel.csv` (17.781) dosyalarında yüksek boş hücre sayısı tespit edildi.

### 5. Arayüz Uyumlu Veri Temizliği (`verileri_temizle.py` → `temiz_veriler/`) `[Sen — Veri & Katalog]`
* **Sıra / Zaman:** Aşama 2 — Adım 2
* **Prompt Özeti:** *"Ham dosyaları bozmadan tüm `veri_*.csv` dosyalarındaki boş hücreleri `'Eksik'` ile doldurup temizlenmiş kopyaları `temiz_veriler/` klasörüne kaydeden betiği (`verileri_temizle.py`) oluştur."*
* **Çıktı & Doğrulama:** Temizlenmiş veri setleri `temiz_veriler/` klasörüne aktarıldı; ön yüzde `NaN` ve boş hücre hatalarının önüne geçildi.

### 6. Ön Yüz Veri Tüketimi ve Tasarım Kurallarının Sorulması `[Ekip Arkadaşı — Front-End / Tasarım]`
* **Sıra / Zaman:** Aşama 2 — Adım 3
* **Prompt Özeti:** *"[Arkadaşının arayüz/tasarım için sorduğu promptu buraya ekle — örn.: temizlenmiş CSV'lerdeki 'Eksik' değerleri arayüz tablolarında ve grafiklerde nasıl işleyeceğini veya tema kartlarını nasıl kurgulayacağını soran prompt]"*
* **Çıktı & Doğrulama:** `"Eksik"` değerlerin arayüzde güvenli şekilde ele alınacağı ve tema seçiminin `veri_katalogu.csv` üzerinden besleneceği doğrulandı.

---

## 🖥️ Aşama 3: GitHub Depo Yapılandırması & Arayüz Teslimi

### 7. Depo Paketleme ve GitHub'a Gönderim `[Sen — Veri & Katalog]`
* **Sıra / Zaman:** Aşama 3 — Adım 1
* **Prompt Özeti:** *"Arayüz geliştirme için gerekli dosyaları (`temiz_veriler/`, `veri_katalogu.csv` ve `.py` betikleri) seçerek `Ye-il-Algoritma` GitHub deposuna aktar."*
* **Çıktı & Doğrulama:** Temiz veriler, `.py` betikleri ve `veri_katalogu.csv` repoya yüklendi; `README.md` ve `PROMPT_BOOK.md` ile dokümantasyon tamamlandı.

---

## 🚀 Aşama 4: Etkileşimli Arayüz Geliştirme (Sıradaki Adım)

### 8. Dashboard & Görselleştirme İstemleri `[Ekip Arkadaşı — Front-End / Tasarım]`
* **Sıra / Zaman:** Aşama 4 — Devam Eden / Sıradaki
* **Prompt Özeti:** *"[Arkadaşın arayüz kodunu yazarken yapay zekâya sorduğu ilk/ana promptu buraya eklenecek]"*
* **Çıktı & Doğrulama:** *[Arayüz bileşenleri ve grafikler doğrulandıkça buraya not düşülecek.]*
