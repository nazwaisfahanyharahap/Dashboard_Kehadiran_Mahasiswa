
import streamlit as st
import pandas as pd

# Pengaturan halaman
st.set_page_config(
    page_title="Dashboard Kehadiran Mahasiswa",
    page_icon="📚",
    layout="wide"
)

# Mengatur tampilan
st.markdown("""
<style>
.stApp {
    background-color: #F3F7FC;
}
h1, h2, h3 {
    color: #183B63;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCE7F3;
}
</style>
""", unsafe_allow_html=True)

# Judul dashboard
st.title("📚 Dashboard Kehadiran Mahasiswa")
st.write("Informasi dan pemantauan kehadiran mahasiswa.")

# Membaca data CSV
df = pd.read_csv("kehadiran.csv")

# Sidebar
st.sidebar.title("Filter Data")
prodi = st.sidebar.selectbox(
    "Pilih Program Studi",
    ["Semua"] + list(df["Program Studi"].unique())
)

kelas = st.sidebar.selectbox(
    "Pilih Kelas",
    ["Semua"] + list(df["Kelas"].unique())
)

# Filter data
data = df.copy()

if prodi != "Semua":
    data = data[data["Program Studi"] == prodi]

if kelas != "Semua":
    data = data[data["Kelas"] == kelas]

# Menghitung data
total = len(data)
hadir = len(data[data["Status"] == "Hadir"])
izin = len(data[data["Status"] == "Izin"])
persentase = (hadir / total * 100) if total > 0 else 0

# Kartu ringkasan
st.subheader("Ringkasan Kehadiran")

kolom1, kolom2, kolom3 = st.columns(3)

kolom1.metric("Total Mahasiswa", total)
kolom2.metric("Jumlah Hadir", hadir)
kolom3.metric("Persentase Hadir", f"{persentase:.1f}%")

st.divider()

# Tab tabel dan grafik
tab1, tab2 = st.tabs(["📋 Data Mahasiswa", "📊 Grafik Kehadiran"])

with tab1:
    st.subheader("Tabel Kehadiran")
    st.dataframe(data, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Jumlah Setiap Status Kehadiran")

    jumlah_status = data["Status"].value_counts()

    st.bar_chart(jumlah_status)

    st.subheader("Rincian Status")
    st.write(jumlah_status)

# Pesan jika data kosong
if data.empty:
    st.warning("Data mahasiswa tidak ditemukan.")
