import streamlit as st
import math

# Fungsi untuk menghitung volume tabung
def hitung_volume_tabung(r, t):
    """
    Menghitung volume tabung.
    Menggunakan math.pi untuk nilai pi yang lebih akurat.
    """
    # Rumus Volume Tabung: V = pi * r^2 * t
    volume = math.pi * (r ** 2) * t
    return volume

# --- Tampilan Aplikasi Streamlit ---

st.title("📏 Penghitung Volume Tabung")
st.markdown("Aplikasi untuk menghitung volume tabung dengan rumus: $V = \pi r^2 t$")

# --- Input Nilai ---

# Input untuk jari-jari (r)
jari_jari = st.number_input(
    'Masukkan Jari-Jari Tabung (r):',
    min_value=0.01,
    value=5.0,
    step=0.5,
    format="%.2f"
)

# Input untuk tinggi (t)
tinggi = st.number_input(
    'Masukkan Tinggi Tabung (t):',
    min_value=0.01,
    value=10.0,
    step=0.5,
    format="%.2f"
)

# --- Perhitungan dan Output ---

# Tombol untuk memicu perhitungan
if st.button('Hitung Volume'):
    if jari_jari > 0 and tinggi > 0:
        # Panggil fungsi perhitungan
        hasil = hitung_volume_tabung(jari_jari, tinggi)
        
        # Tampilkan hasil
        st.success(f"### 🎉 Volume Tabung adalah: {hasil:.2f}")

        # Tampilkan detail perhitungan
        st.markdown("---")
        st.subheader("Detail Perhitungan")
        st.write(f"Jari-Jari (r): **{jari_jari}**")
        st.write(f"Tinggi (t): **{tinggi}**")
        
        # Menggunakan LaTeX untuk tampilan rumus yang lebih baik
        st.latex(f"V = \pi \\times {jari_jari}^2 \\times {tinggi}")
        st.info(f"Volume ≈ {math.pi:.4f} \\times {jari_jari**2:.2f} \\times {tinggi} \\approx {hasil:.2f}")

    else:
        st.error("Jari-jari dan tinggi harus bernilai positif.")

# Catatan: Tambahkan visualisasi sederhana
st.sidebar.markdown("Visualisasi Sederhana: 

[Image of a cylinder with labels for radius 'r' and height 'h' or 't']
")