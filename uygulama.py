import streamlit as st
import pandas as pd
import plotly.express as px
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# ================================================
# SAYFA AYARLARI
# ================================================
st.set_page_config(
    page_title="Veri Analiz Asistani",
    page_icon="📊",
    layout="wide"
)

# ================================================
# BASLIK
# ================================================
st.title("📊 Yapay Zeka Destekli Veri Analiz Asistani")
st.markdown("Excel veya CSV dosyanizi yukleyin, yapay zeka ile analiz edin!")
st.divider()

# ================================================
# OPENAI ISTEMCI
# ================================================
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ================================================
# DOSYA YUKLEME
# ================================================
st.sidebar.title("⚙️ Ayarlar")
st.sidebar.markdown("### 📁 Dosya Yukle")

yuklenen_dosya = st.sidebar.file_uploader(
    "Excel veya CSV dosyasi secin",
    type=["xlsx", "xls", "csv"]
)

# ================================================
# VERİYİ OKU
# ================================================
if yuklenen_dosya is not None:
    
    # Dosya turune gore oku
    if yuklenen_dosya.name.endswith(".csv"):
        df = pd.read_csv(yuklened_dosya, encoding="utf-8-sig")
    else:
        df = pd.read_excel(yuklenen_dosya)
    
    # Session state'e kaydet
    st.session_state["df"] = df
    st.sidebar.success(f"✅ {yuklenen_dosya.name} yuklendi!")
    st.sidebar.info(f"📊 {df.shape[0]} satir, {df.shape[1]} sutun")

# ================================================
# ANA İÇERİK
# ================================================
if "df" not in st.session_state:
    st.info("👈 Sol taraftan bir Excel veya CSV dosyasi yukleyin!")
    
    # Ornek goster
    st.markdown("### 💡 Ne Yapabilirsiniz?")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 📁 Dosya Yukle")
        st.markdown("Excel veya CSV dosyanizi yukleyin")
    
    with col2:
        st.markdown("#### 📊 Analiz Et")
        st.markdown("Otomatik grafikler ve istatistikler")
    
    with col3:
        st.markdown("#### 🤖 Soru Sor")
        st.markdown("Yapay zeka ile veriye soru sorun")

else:
    df = st.session_state["df"]
    
    # ============================================
    # SEKMELER
    # ============================================
    sekme1, sekme2, sekme3, sekme4 = st.tabs([
        "📋 Veri",
        "📊 Grafikler", 
        "📈 Istatistikler",
        "🤖 Yapay Zeka"
    ])
    
    # ============================================
    # SEKME 1: VERİ
    # ============================================
    with sekme1:
        st.markdown("### 📋 Ham Veri")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Toplam Satir", df.shape[0])
        col2.metric("Toplam Sutun", df.shape[1])
        col3.metric("Eksik Deger", df.isnull().sum().sum())
        
        st.divider()
        
        # Veriyi goster
        st.dataframe(df, use_container_width=True)
        
        # Eksik deger raporu
        if df.isnull().sum().sum() > 0:
            st.markdown("### ❌ Eksik Degerler")
            eksik = df.isnull().sum()
            eksik = eksik[eksik > 0]
            st.dataframe(eksik.reset_index().rename(
                columns={"index": "Sutun", 0: "Eksik Sayi"}
            ))
    
    # ============================================
    # SEKME 2: GRAFİKLER
    # ============================================
    with sekme2:
        st.markdown("### 📊 Grafik Olustur")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            grafik_turu = st.selectbox(
                "Grafik Turu",
                ["Bar", "Pasta", "Scatter", "Histogram", "Box"]
            )
        
        with col2:
            x_sutun = st.selectbox("X Ekseni", df.columns.tolist())
        
        with col3:
            y_sutun = st.selectbox(
                "Y Ekseni",
                df.select_dtypes(include="number").columns.tolist()
            )
        
        renk_sutun = st.selectbox(
            "Renk (Opsiyonel)",
            ["Yok"] + df.columns.tolist()
        )
        
        renk = None if renk_sutun == "Yok" else renk_sutun
        
        if st.button("🎨 Grafik Olustur", type="primary"):
            if grafik_turu == "Bar":
                fig = px.bar(df, x=x_sutun, y=y_sutun, color=renk,
                            title=f"{x_sutun} vs {y_sutun}")
            elif grafik_turu == "Pasta":
                fig = px.pie(df, names=x_sutun, values=y_sutun,
                            title=f"{x_sutun} Dagilimi")
            elif grafik_turu == "Scatter":
                fig = px.scatter(df, x=x_sutun, y=y_sutun, color=renk,
                                title=f"{x_sutun} vs {y_sutun}")
            elif grafik_turu == "Histogram":
                fig = px.histogram(df, x=x_sutun, color=renk,
                                  title=f"{x_sutun} Dagilimi")
            elif grafik_turu == "Box":
                fig = px.box(df, x=x_sutun, y=y_sutun, color=renk,
                            title=f"{x_sutun} vs {y_sutun}")
            
            st.plotly_chart(fig, use_container_width=True)
        
        # Otomatik grafikler
        st.divider()
        st.markdown("### 🤖 Otomatik Grafikler")
        
        sayisal_sutunlar = df.select_dtypes(include="number").columns.tolist()
        kategorik_sutunlar = df.select_dtypes(exclude="number").columns.tolist()
        
        if sayisal_sutunlar and kategorik_sutunlar:
            col1, col2 = st.columns(2)
            
            with col1:
                fig1 = px.histogram(
                    df, x=sayisal_sutunlar[0],
                    title=f"{sayisal_sutunlar[0]} Dagilimi",
                    color_discrete_sequence=["#2196F3"]
                )
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                if len(sayisal_sutunlar) > 1:
                    fig2 = px.scatter(
                        df,
                        x=sayisal_sutunlar[0],
                        y=sayisal_sutunlar[1],
                        color=kategorik_sutunlar[0] if kategorik_sutunlar else None,
                        title=f"{sayisal_sutunlar[0]} vs {sayisal_sutunlar[1]}"
                    )
                    st.plotly_chart(fig2, use_container_width=True)
    
    # ============================================
    # SEKME 3: İSTATİSTİKLER
    # ============================================
    with sekme3:
        st.markdown("### 📈 Temel Istatistikler")
        st.dataframe(
            df.describe().round(2),
            use_container_width=True
        )
        
        st.divider()
        
        # Kategorik sutun secilince grupla
        kategorik = df.select_dtypes(exclude="number").columns.tolist()
        sayisal = df.select_dtypes(include="number").columns.tolist()
        
        if kategorik and sayisal:
            st.markdown("### 🗂️ Gruplama Analizi")
            
            col1, col2 = st.columns(2)
            with col1:
                grup_sutun = st.selectbox("Gruplama Sutunu", kategorik)
            with col2:
                deger_sutun = st.selectbox("Deger Sutunu", sayisal)
            
            grup_analiz = df.groupby(grup_sutun)[deger_sutun].agg([
                "sum", "mean", "min", "max", "count"
            ]).round(2)
            
            grup_analiz.columns = ["Toplam", "Ortalama", "Min", "Max", "Sayi"]
            st.dataframe(grup_analiz, use_container_width=True)
            
            # Grafik
            fig = px.bar(
                grup_analiz.reset_index(),
                x=grup_sutun,
                y="Toplam",
                title=f"{grup_sutun} Gore {deger_sutun} Toplami",
                color=grup_sutun
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # ============================================
    # SEKME 4: YAPAY ZEKA
    # ============================================
    with sekme4:
        st.markdown("### 🤖 Yapay Zeka ile Veri Analizi")
        
        # Veri ozetini hazirla
        veri_ozeti = f"""
Veri Ozeti:
- Satir sayisi: {df.shape[0]}
- Sutun sayisi: {df.shape[1]}
- Sutunlar: {df.columns.tolist()}

Istatistikler:
{df.describe().to_string()}

Ilk 5 satir:
{df.head().to_string()}
        """
        
        # Hazir sorular
        st.markdown("#### 💡 Hazir Sorular")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Genel Analiz"):
                st.session_state["soru"] = "Bu veriyi analiz et ve en onemli 3 icgoruyu soyle"
        
        with col2:
            if st.button("📈 Trend Analizi"):
                st.session_state["soru"] = "Bu verideki trendleri ve patterns analiz et"
        
        with col3:
            if st.button("💡 Oneri"):
                st.session_state["soru"] = "Bu veriye gore ne yapilmali? Somut oneriler ver"
        
        st.divider()
        
        # Konusma gecmisi
        if "mesajlar" not in st.session_state:
            st.session_state["mesajlar"] = []
        
        # Gecmis mesajlari goster
        for mesaj in st.session_state["mesajlar"]:
            with st.chat_message(mesaj["role"]):
                st.write(mesaj["content"])
        
        # Hazir soru varsa otomatik gonder
        if "soru" in st.session_state and st.session_state["soru"]:
            soru = st.session_state["soru"]
            st.session_state["soru"] = ""
        else:
            soru = st.chat_input("Veriniz hakkinda bir soru sorun...")
        
        if soru:
            # Kullanici mesajini goster
            with st.chat_message("user"):
                st.write(soru)
            
            st.session_state["mesajlar"].append({
                "role": "user",
                "content": soru
            })
            
            # GPT cevabi
            with st.chat_message("assistant"):
                with st.spinner("Analiz ediliyor..."):
                    
                    gecmis = [
                        {
                            "role": "system",
                            "content": f"""Sen deneyimli bir veri analistisin.
                            Asagidaki veri ozetini kullanarak kullanicinin sorularini
                            Turkce, net ve uygulanabilir sekilde cevapla.
                            
                            {veri_ozeti}"""
                        }
                    ]
                    
                    for m in st.session_state["mesajlar"]:
                        gecmis.append(m)
                    
                    cevap = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=gecmis
                    )
                    
                    asistan_cevabi = cevap.choices[0].message.content
                    st.write(asistan_cevabi)
                    
                    st.session_state["mesajlar"].append({
                        "role": "assistant",
                        "content": asistan_cevabi
                    })
        
        # Gecmisi temizle
        if st.button("🗑️ Konusmay Temizle"):
            st.session_state["mesajlar"] = []
            st.rerun()