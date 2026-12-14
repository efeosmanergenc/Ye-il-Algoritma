# 📓 YEŞİL ALGORİTMA — Kronolojik Ekip Prompt Book (Yapay Zekâ İş Akışı Günlüğü)

Bu belge, **Yeşil Algoritma (COP31 İklim Veri & Risk Platformu)** projesinin geliştirme sürecinde veri mühendisliği, eksik veri temizliği, kataloglama ve GitHub arayüz teslimi aşamalarında kullanılan en kritik yapay zekâ komutlarını (prompt) ve ekip doğrulamalarını kronolojik sırayla özetler.

---

## 🛠️ Aşama 1: Veri Toplama, Keşifsel İnceleme & Tematik Kataloglama

### 1. Çok Kaynaklı İklim Veri Setlerinin Toplanması ve Birleştirilmesi
* **Prompt Özeti:** *"COP31 iklim krizi temaları doğrultusunda farklı kaynaklardan indirdiğimiz ham veri dosyalarını tek bir çalışma klasöründe toplayıp standart bir isimlendirme düzeniyle (`veri_1`–`veri_19`) incelemeye hazır hâle getirecek bir Python betiği (`verileri_topla.py` / `verileri_ozetle.py`) yaz."*
* **Çıktı & Doğrulama:** Farklı klasörlerde dağılmış 19 ayrı iklim, su stresi, kıyı dayanıklılığı, hava kalitesi ve halk sağlığı veri seti `hazir_veriler/` altında standart isimlerle toplandı ve temel satır/sütun yapıları doğrulandı.

### 2. 5 Ana İklim Temasına Göre Kataloglama (`veri_katalogu.csv`)
* **Prompt Özeti:** *"Toplanan 19 veri setini analiz ederek 5 ana COP31 temasına (**Kentsel Isı Adası**, **Sel ve Taşkın**, **Kuraklık ve Su Stresi**, **Deniz Seviyesinin Yükselmesi**, **İnsanlara Etkisi**) eşleyen bir katalog yapısı (`katalog_olustur.py` ve `konu_ozeti.py`) oluştur; sınıflandırılmamış dosya kalmamasını sağla."*
* **Çıktı & Doğrulama:** Tüm 19 veri seti tek tek incelenerek `hazir_veriler/veri_katalogu.csv` dosyası güncellendi; başlangıçtaki `"Incelenecek"` yer tutucuları kaldırılarak her veri seti 5 temadan birine kesin olarak atandı.

---

## 🧹 Aşama 2: Veri Kalitesi Denetimi & Eksik Hücre Temizliği

### 3. Eksik Hücre Yoğunluğu Analizi (`veri_incele.py`)
* **Prompt Özeti:** *"Katalogdaki tüm CSV dosyalarını tarayarak her dosyanın satır sayısını, sütun sayısını ve boş hücre miktarını terminalde raporlayan bir kontrol betiği (`veri_incele.py`) hazırla."*
* **Çıktı & Doğrulama:** `veri_incele.py` çalıştırılarak veri setlerindeki boş hücre dağılımı tespit edildi (`veri_1_coastal_resilience_dataset.csv` ve `veri_2_global_sea_level_rise.csv` dosyalarında 0 boş hücre bulunurken; `veri_5_water_access.csv` dosyasında 10.036, `veri_6_water_resources.csv` dosyasında 7.028 ve `veri_7_water_stress_panel.csv` dosyasında 17.781 boş hücre olduğu doğrulandı).

### 4. Arayüz Uyumlu Veri Temizliği (`verileri_temizle.py` → `temiz_veriler/`)
* **Prompt Özeti:** *"Orijinal ham dosyaları bozmadan tüm `veri_*.csv` dosyalarındaki boş hücreleri standart `'Eksik'` etiketiyle dolduran ve temizlenmiş kopyaları ayrı bir `temiz_veriler/` klasörüne aktaran Python betiğini (`verileri_temizle.py`) yaz."*
* **Çıktı & Doğrulama:** `verileri_temizle.py` çalıştırılarak arayüz ve grafik kodlarında `NaN` / `ValueError` hatalarını önleyen temizlenmiş veri setleri `temiz_veriler/` klasörüne aktarıldı ve dosya bütünlüğü doğrulandı.

---

## 🖥️ Aşama 3: GitHub Depo Yapılandırması & Arayüz Ekibine Teslim

### 5. Ön Yüz (Front-End) Geliştirme İçin Depo Paketleme ve Teslim
* **Prompt Özeti:** *"Temizlenmiş veri setlerini (`temiz_veriler/`), tema-dosya eşleştirme tablosunu (`veri_katalogu.csv`) ve veri işleme betiklerini (`katalog_olustur.py`, `konu_ozeti.py`, `veri_incele.py`, `verileri_temizle.py`, `verileri_topla.py`, `verileri_ozetle.py`) ekip arkadaşımızın arayüz ve tasarım geliştirmede doğrudan kullanabileceği temiz bir yapıyla GitHub deposuna (`Ye-il-Algoritma`) aktar."*
* **Çıktı & Doğrulama:** Ham veri kopyaları dışarıda bırakılarak yalnızca temizlenmiş veriler, katalog ve betikler repoya yüklendi; arayüz ekibinin 5 iklim temasına göre doğrudan veri çekebileceği yapı hazırlandı.

---

## 🚀 Sonraki Aşama (Geliştirme Planı)
* **Aşama 4 — Etkileşimli İklim Risk & Analiz Arayüzü:** `veri_katalogu.csv` üzerinden 5 temayı filtreleyen, `temiz_veriler/` içindeki veri setlerini görselleştiren ve karar destek çıktıları üreten arayüzün yayına alınması.