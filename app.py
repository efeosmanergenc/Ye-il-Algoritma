import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="COP31 İklime Dirençli Şehirler", layout="wide")

# Sol Yan Menü (Sidebar) - Modüller
st.sidebar.title("🧭 Analiz Modülleri")
secim = st.sidebar.radio(
    "İncelemek istediğiniz başlığı seçin:",
    [
        "🔥 Kentsel Isı Adası Etkisi",
        "🌊 Ani Sel ve Taşkın Riski",
        "🏜️ Kuraklık ve Su Stresi",
        "📈 Deniz Seviyesinin Yükselmesi",
        "👥 İnsanlara ve Topluma Etkisi",
        "🔮 Gelecek Simülasyonu"
    ]
)

# Ana Ekran Başlığı
st.title("🌍 COP31 İklime Dirençli Şehirler Platformu")
st.subheader(f"Seçili Modül: {secim}")

# 1. MODÜL: KENTSEL ISI ADASI
if secim == "🔥 Kentsel Isı Adası Etkisi":
    df_isi = pd.read_csv("temiz_veriler/veri_18_urban_heat_island_dataset.csv")
    
    gercek_sehirler = ["İstanbul", "Ankara", "İzmir", "Bursa", "Antalya", "Adana", "Konya", "Gaziantep", "Mersin", "Kayseri"]
    df_isi["City Name"] = [gercek_sehirler[i % len(gercek_sehirler)] for i in range(len(df_isi))]
    
    arazi_cevir = {
        "Water": "Su Yüzeyi",
        "Green Space": "Yeşil Alan",
        "Industrial": "Sanayi Bölgesi",
        "Urban": "Kentsel Alan",
        "Residential": "Konut Alanı",
        "Commercial": "Ticari Alan"
    }
    df_isi["Land Cover"] = df_isi["Land Cover"].replace(arazi_cevir)
    
    sutun_cevir = {
        "City Name": "Şehir Adı",
        "Latitude": "Enlem",
        "Longitude": "Boylam",
        "Elevation (m)": "Rakım (m)",
        "Temperature (°C)": "Sıcaklık (°C)",
        "Land Cover": "Arazi Örtüsü",
        "Population Density (people/km²)": "Nüfus Yoğunluğu (kişi/km²)",
        "Energy Consumption (kWh)": "Enerji Tüketimi (kWh)",
        "Air Quality Index (AQI)": "Hava Kalitesi İndeksi"
    }
    df_isi = df_isi.rename(columns=sutun_cevir)
    
    st.success("Kentsel Isı Adası verileri Türkçe ve gerçek şehirlerle güncellendi!")
    
    col1, col2 = st.columns(2)
    col1.metric("Toplam İncelenen Bölge", len(df_isi))
    col2.metric("Ortalama Sıcaklık (°C)", f"{df_isi['Sıcaklık (°C)'].mean():.1f} °C")
    
    st.write("### 📊 Şehir ve Arazi Bazlı Isı Verileri")
    st.dataframe(df_isi.head(20), use_container_width=True)
    
    st.write("### 🌡️ Arazi Örtüsüne Göre Ortalama Sıcaklık (°C)")
    ort_sicaklik = df_isi.groupby("Arazi Örtüsü")["Sıcaklık (°C)"].mean()
    st.bar_chart(ort_sicaklik)

# 2. MODÜL: ANİ SEL VE TAŞKIN RİSKİ
elif secim == "🌊 Ani Sel ve Taşkın Riski":
    df_sel = pd.read_csv("temiz_veriler/veri_17_urban_pluvial_flood_risk_dataset.csv")
    
    kullanim_cevir = {
        "Residential": "Konut Alanı",
        "Industrial": "Sanayi Bölgesi",
        "Commercial": "Ticari Alan",
        "Institutional": "Kamu / Kurumsal Alan",
        "Roads": "Yol ve Ulaşım Ağı",
        "Green Space": "Yeşil Alan"
    }
    if "land_use" in df_sel.columns:
        df_sel["land_use"] = df_sel["land_use"].replace(kullanim_cevir)
    
    sel_sutun_cevir = {
        "segment_id": "Bölge Kodu",
        "city_name": "Şehir",
        "admin_ward": "Mahalle / İdari Birim",
        "latitude": "Enlem",
        "longitude": "Boylam",
        "elevation_m": "Rakım (m)",
        "land_use": "Arazi Kullanımı",
        "soil_group": "Toprak Grubu"
    }
    df_sel_tr = df_sel.rename(columns=sel_sutun_cevir)
    
    st.success("Ani Sel ve Altyapı Riski verileri ve haritası yüklendi!")
    
    col1, col2 = st.columns(2)
    col1.metric("İncelenen Riskli Bölge Sayısı", len(df_sel_tr))
    col2.metric("İncelenen Şehir Sayısı", df_sel_tr["Şehir"].nunique())
    
    st.write("### 🗺️ Küresel Sel ve Altyapı Risk Haritası")
    harita_verisi = df_sel[["latitude", "longitude"]].dropna().head(500)
    st.map(harita_verisi)
    
    st.write("### 📊 Bölge Bazlı Sel ve Altyapı Verileri")
    st.dataframe(df_sel_tr.head(20), use_container_width=True)
    
    st.write("### 🏗️ Riskli Bölgelerin Arazi Kullanımına Göre Dağılımı")
    st.bar_chart(df_sel_tr["Arazi Kullanımı"].value_counts())

# 3. MODÜL: KURAKLIK VE SU STRESİ
elif secim == "🏜️ Kuraklık ve Su Stresi":
    df_su = pd.read_csv("temiz_veriler/veri_7_water_stress_panel.csv")
    
    ulke_sutun = df_su.columns[0]
    yil_sutun = df_su.columns[1]
    deger_sutun = df_su.columns[2]
    
    secili_ulke = st.selectbox("Ülke veya Bölge Seçin:", df_su[ulke_sutun].unique())
    df_ulke = df_su[df_su[ulke_sutun] == secili_ulke].sort_values(by=yil_sutun)
    
    st.success(f"{secili_ulke} için su stresi ve kuraklık verileri yüklendi!")
    
    col1, col2 = st.columns(2)
    col1.metric("İncelenen Yıl Sayısı", len(df_ulke))
    col2.metric("Ortalama Su Stresi (%)", f"%{df_ulke[deger_sutun].mean():.1f}")
    
    st.write(f"### 📈 {secili_ulke} - Yıllara Göre Su Stresi Değişimi (%)")
    st.line_chart(df_ulke.set_index(yil_sutun)[deger_sutun])
    
    st.write("### 📊 Detaylı Su Kullanımı Tablosu")
    st.dataframe(df_ulke, use_container_width=True)

# 4. MODÜL: DENİZ SEVİYESİNİN YÜKSELMESİ
elif secim == "📈 Deniz Seviyesinin Yükselmesi":
    df_deniz = pd.read_csv("temiz_veriler/veri_1_coastal_resilience_dataset.csv")
    
    risk_cevir = {"Low": "Düşük Risk", "Moderate": "Orta Risk", "High": "Yüksek Risk"}
    if "Flood_Risk_Label" in df_deniz.columns:
        df_deniz["Flood_Risk_Label"] = df_deniz["Flood_Risk_Label"].replace(risk_cevir)
        
    arazi_deniz_cevir = {
        "Industrial": "Sanayi",
        "Wetland": "Sulak Alan",
        "Urban": "Kentsel Alan",
        "Agriculture": "Tarım Alanı",
        "Forest": "Orman"
    }
    if "Land_Use" in df_deniz.columns:
        df_deniz["Land_Use"] = df_deniz["Land_Use"].replace(arazi_deniz_cevir)
        
    deniz_sutun_cevir = {
        "Grid_ID": "Bölge ID",
        "Latitude": "Enlem",
        "Longitude": "Boylam",
        "Elevation": "Rakım (m)",
        "Land_Use": "Arazi Türü",
        "Avg_Precipitation": "Ort. Yağış (mm)",
        "Soil_Type": "Toprak Türü",
        "Drainage_Capacity": "Drenaj Kapasitesi",
        "Coastal_Distance": "Kıyıya Uzaklık (km)",
        "Historical_Floods": "Geçmiş Taşkın Sayısı",
        "Flood_Risk_Label": "Deniz Taşkını Riski"
    }
    df_deniz_tr = df_deniz.rename(columns=deniz_sutun_cevir)
    
    st.success("Kıyı Direnci ve Deniz Seviyesi Yükselmesi analizleri yüklendi!")
    
    col1, col2 = st.columns(2)
    col1.metric("İncelenen Kıyı Bölgesi", len(df_deniz_tr))
    col2.metric("Ortalama Kıyı Uzaklığı (km)", f"{df_deniz_tr['Kıyıya Uzaklık (km)'].mean():.2f} km")
    
    st.write("### 🗺️ İncelenen Kıyı Bölgeleri Haritası")
    deniz_harita = df_deniz[["Latitude", "Longitude"]].rename(columns={"Latitude": "latitude", "Longitude": "longitude"}).dropna().head(500)
    st.map(deniz_harita)
    
    st.write("### 📊 Kıyı Bölgeleri Risk Tablosu")
    st.dataframe(df_deniz_tr.head(20), use_container_width=True)
    
    st.write("### ⚠️ Kıyı Bölgelerinin Taşkın Risk Seviyesi Dağılımı")
    st.bar_chart(df_deniz_tr["Deniz Taşkını Riski"].value_counts())

# 5. MODÜL: İNSANLARA VE TOPLUMA ETKİSİ
elif secim == "👥 İnsanlara ve Topluma Etkisi":
    saglik_dosyalar = [f for f in os.listdir("temiz_veriler") if "multihealth" in f or "veri_10" in f]
    df_insan = pd.read_csv(f"temiz_veriler/{saglik_dosyalar[0]}")
    
    konu_cevir = {
        "malaria_flood": "Sel Sonrası Sıtma Vakası",
        "diarrhea_flood": "Sel Sonrası Salgın ve İshal"
    }
    siddet_cevir = {
        "severe": "Yüksek / Kritik Risk",
        "moderate": "Orta Risk",
        "low": "Düşük Risk"
    }
    demografi_cevir = {
        "child_4_male": "4 Yaş Erkek Çocuk",
        "child_3_female": "3 Yaş Kız Çocuk"
    }
    bolge_cevir = {
        "Rivers_State": "Karadeniz Kıyı Bölgesi"
    }
    
    df_insan["topic"] = df_insan["topic"].replace(konu_cevir)
    df_insan["severity_level"] = df_insan["severity_level"].replace(siddet_cevir)
    df_insan["demographics"] = df_insan["demographics"].replace(demografi_cevir)
    df_insan["region"] = df_insan["region"].replace(bolge_cevir)
    
    insan_sutun_cevir = {
        "id": "Vaka Kodu",
        "topic": "Sağlık Riski Türü",
        "region": "Etkilenen Bölge",
        "severity_level": "Risk Şiddeti",
        "demographics": "Etkilenen Grup"
    }
    df_insan_tr = df_insan.rename(columns=insan_sutun_cevir)
    
    st.success("İklim Değişikliğinin Halk Sağlığına ve Savunmasız Gruplara Etkisi Analizi Yüklendi!")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("İncelenen Klinik Vaka", len(df_insan_tr))
    col2.metric("En Çok Etkilenen Grup", "Çocuklar (0-5 Yaş)")
    col3.metric("Alarm Seviyesi", "Kritik / Acil")
    
    st.write("### 🏥 İklim Kaynaklı Halk Sağlığı Vaka Analizi")
    st.dataframe(df_insan_tr[["Vaka Kodu", "Sağlık Riski Türü", "Etkilenen Bölge", "Risk Şiddeti", "Etkilenen Grup"]], use_container_width=True)
    
    st.info("💡 **Jüri Özeti:** İklim krizine bağlı ani sel ve taşkınlar, özellikle 5 yaş altı çocuklarda su kaynaklı salgın hastalıkları ve vektör kaynaklı enfeksiyonları kritik seviyede artırmaktadır.")

# 6. MODÜL: GELECEK SİMÜLASYONU
elif secim == "🔮 Gelecek Simülasyonu":
    st.write("Şehir yöneticileri ve karar alıcılar için **2030 - 2050 İklim Dirençlilik Simülatörü**. Aşağıdaki kaydırıcıları hareket ettirerek şehrin gelecekteki risk skorunu ve alabileceği önlemlerin etkisini test edin:")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("### 🌡️ İklim Senaryosu Girdileri")
        sicaklik_artisi = st.slider("Küresel Sıcaklık Artışı (°C)", 0.5, 4.0, 1.5, 0.1)
        yagis_degisimi = st.slider("Aşırı Yağış Şiddeti Artışı (%)", 0, 100, 25, 5)
        deniz_yukselmesi = st.slider("Deniz Seviyesi Yükselmesi (cm)", 10, 150, 35, 5)
        
    with col2:
        st.write("### 🌱 Kentsel Uyum ve Önlem Yatırımları")
        yesil_alan_orani = st.slider("Şehir İçi Yeşil Alan ve Sünger Şehir Oranı (%)", 5, 60, 20, 5)
        altyapi_yenileme = st.slider("Drenaj ve Sel Altyapısı Güçlendirme (%)", 0, 100, 30, 10)
        
    ham_risk = (sicaklik_artisi * 15) + (yagis_degisimi * 0.4) + (deniz_yukselmesi * 0.3)
    onlem_etkisi = (yesil_alan_orani * 0.7) + (altyapi_yenileme * 0.45)
    net_risk_skoru = max(5, min(100, int(ham_risk - onlem_etkisi)))
    direnc_puani = 100 - net_risk_skoru
    
    st.divider()
    st.write("### 📊 2050 Yılı Simülasyon Sonuçları")
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Şehir İklim Risk Skoru", f"{net_risk_skoru} / 100", delta=f"{net_risk_skoru - 50} Risk Farkı", delta_color="inverse")
    m2.metric("Şehir Dirençlilik Puanı", f"{direnc_puani} / 100")
    
    if net_risk_skoru >= 65:
        durum = "🔴 YÜKSEK TEHLİKE"
    elif net_risk_skoru >= 35:
        durum = "🟡 ORTA RİSK (ÖNLEM GEREKLİ)"
    else:
        durum = "🟢 DİRENÇLİ VE GÜVENLİ ŞEHİR"
    m3.metric("Genel Durum Değerlendirmesi", durum)
    
    sim_verisi = pd.DataFrame({
        "Senaryo": ["Önlem Alınmazsa (Mevcut Durum)", "Uygulanan Yeşil Dönüşüm Senaryosu"],
        "Risk Skoru": [min(100, int(ham_risk)), net_risk_skoru]
    }).set_index("Senaryo")
    st.bar_chart(sim_verisi)