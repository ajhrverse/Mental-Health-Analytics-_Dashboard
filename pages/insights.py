import streamlit as st
import pandas as pd
import numpy as np
import os

# SIDEBAR
# ==========================
st.sidebar.title("🧠 MindScope Analytics")

st.sidebar.markdown("---")

# st.sidebar.success(
#     "Dataset Loaded Successfully"
# )

st.sidebar.markdown(
    """
    ### Dataset
    
    Teen Mental Health Dataset
    """
)

st.sidebar.markdown("---")

# st.sidebar.info(
#     "Overview dan Insights tersedia melalui folder pages/"
# )


# 1. Konfigurasi Halaman Modul
st.set_page_config(page_title="AI Insights - Nebula Mind", page_icon="✨", layout="wide")

# 2. Injeksi Style Glassmorphism
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #121212 0%, #0B1026 100%); color: #FFFFFF; }
.glass-card { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(12px); border-radius: 20px; border: 1px solid rgba(108, 99, 255, 0.15); padding: 24px; margin-bottom: 20px; }
hr { border: 0; height: 1px; background: linear-gradient(to right, rgba(108, 99, 255, 0), rgba(108, 99, 255, 0.5), rgba(108, 99, 255, 0)); margin: 15px 0; }
</style>
""", unsafe_allow_html=True)

st.title("✨ Insight ")

# ====================================================================
# PERUBAHAN DI SINI: Otomatis memuat file lokal tanpa perlu upload/session_state
# ====================================================================
PATH_DATASET = "Dataset/Teen_Mental_Health_Dataset_clean.csv"

@st.cache_data
def load_data_auto():
    # Memastikan file ada di folder sebelum dibaca
    if os.path.exists(PATH_DATASET):
        return pd.read_csv(PATH_DATASET)
    else:
        return None

# Panggil fungsi load data otomatis
df = load_data_auto()

if df is None:
    st.error(f"❌ File tidak ditemukan di path: `{PATH_DATASET}`. Pastikan file CSV diletakkan di folder yang benar.")
else:
    # Simpan ke session_state hanya sebagai backup jika halaman lain membutuhkan
    st.session_state['df'] = df
    
    # ==========================================
    # KARTU 1: Diagnostik Kualitas Data
    # ==========================================
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🛑 Anomalies & Quality Control Diagnostics")
    st.write(f"▪️ **Missing Values Check:** Dataset saat ini menyimpan sebanyak **{df.isna().sum().sum()}** baris bernilai kosong.")
    st.write(f"▪️ **Duplicate Index Check:** Ditemukan **{df.duplicated().sum()}** baris entitas record duplikat terdeteksi.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ==========================================
    # KARTU 2: Ringkasan Fitur Numerik
    # ==========================================
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🔢 Numeric Features Key Insights Matrix")
    num_cols = df.select_dtypes(include=[np.number]).columns
    
    for col in num_cols:
        st.write(f"📊 **Kolom `{col}`**:")
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        col_m1.write(f"Rata-rata (Mean): **{df[col].mean():.2f}**")
        col_m2.write(f"Nilai Tengah (Median): **{df[col].median():.2f}**")
        col_m3.write(f"Nilai Terendah (Min): **{df[col].min():.2f}**")
        col_m4.write(f"Nilai Tertinggi (Max): **{df[col].max():.2f}**")
        st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================
    # KARTU 3: Analisis Korelasi Tertinggi
    # ==========================================
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### ⚡ Critical Path Correlation Insights")
    
    if len(num_cols) > 1:
        corr_mat = df[num_cols].corr().abs()
        corr_values = corr_mat.to_numpy().copy()
        np.fill_diagonal(corr_values, 0)
        corr_mat_clean = pd.DataFrame(corr_values, index=corr_mat.index, columns=corr_mat.columns)
        
        max_corr_idx = corr_mat_clean.unstack().idxmax()
        max_corr_val = corr_mat_clean.unstack().max()
        
        st.success(f"🔥 **Korelasi Linier Tertinggi:** Kolom **{max_corr_idx[0]}** dan **{max_corr_idx[1]}** memiliki nilai koefisien korelasi tertinggi sebesar **{max_corr_val:.2f}**.")
    else:
        st.info("Fitur angka tidak mencukupi untuk dihitung korelasi antarkolomnya.")
    st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================
    # KARTU 4: Behavioral & Mental Health Deep Dive
    # ==========================================
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 🧠 Behavioral & Mental Health Deep Dive")
    
    col_insight1, col_insight2, col_insight3 = st.columns(3)
    
    with col_insight1:
        avg_sm = df['daily_social_media_hours'].mean() if 'daily_social_media_hours' in df.columns else 0
        st.metric(label="Rata-rata Durasi Media Sosial", value=f"{avg_sm:.1f} Jam")
        st.caption("Aktivitas harian rata-rata remaja di platform digital.")
        
    with col_insight2:
        avg_sleep = df['sleep_hours'].mean() if 'sleep_hours' in df.columns else 0
        st.metric(label="Rata-rata Waktu Tidur", value=f"{avg_sleep:.1f} Jam")
        st.caption("Durasi istirahat malam yang berhasil dipenuhi.")
        
    with col_insight3:
        if 'gender' in df.columns:
            gender_counts = df['gender'].value_counts(normalize=True) * 100
            dominant_gender = gender_counts.idxmax()
            dominant_pct = gender_counts.max()
            st.metric(label="Gender Terbanyak", value=f"{dominant_gender.capitalize()}", delta=f"{dominant_pct:.1f}%")
            st.caption("Proporsi gender dominan dalam dataset.")
            
    st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================
    # KARTU 5: High-Risk Mental Health Indicators
    # ==========================================
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### ⚠️ Automated High-Risk Population Diagnostics")
    
    if 'addiction_level_group' in df.columns:
        addiction_risk = (df['addiction_level_group'] == 'Kecanduan akut').sum() / len(df) * 100
        st.error(f"🚨 **Alert - Tingkat Kecanduan:** Sebesar **{addiction_risk:.1f}%** dari total populasi remaja terdeteksi masuk ke dalam kelompok **Kecanduan akut** terhadap gawai/media sosial.")
    
    if 'screen_time_before_sleep' in df.columns:
        avg_screen_bedtime = df['screen_time_before_sleep'].mean()
        st.warning(f"🌙 **Kualitas Tidur:** Remaja menghabiskan rata-rata **{avg_screen_bedtime:.1f} jam** menatap layar tepat sebelum tidur, memicu potensi gangguan ritme sirkadian.")
        
    if 'depression_label' in df.columns:
        depressed_pct = (df['depression_label'] == 'terindikasi depresi').sum() / len(df) * 100
        if depressed_pct > 0:
            st.info(f"🔮 **AI Trend Analysis:** Sebanyak **{depressed_pct:.1f}%** remaja secara aktif **terindikasi depresi**. Diperlukan perhatian khusus pada korelasi penunjang seperti tingkat stres dan performa akademik.")
            
    st.markdown('</div>', unsafe_allow_html=True)