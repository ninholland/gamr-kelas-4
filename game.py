import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="What Are You Doing?", page_icon="✏️", layout="centered")

st.title("✏️ TEBAK KEGIATAN")
st.subheader("Materi: What are you doing?")
st.write("Pilih jawaban yang paling tepat sesuai petunjuk!")

# Data Soal
daftar_soal = [
    {
        "petunjuk": "📖 Ada buku di tangan. Mata sedang melihat tulisan.",
        "opsi": ["I am reading", "I am sleeping", "I am eating"],
        "kunci": "I am reading"
    },
    {
        "petunjuk": "🍚 Pegang sendok dan ada piring di atas meja.",
        "opsi": ["I am drinking", "I am eating", "I am running"],
        "kunci": "I am eating"
    },
    {
        "petunjuk": "✏️ Pegang pensil dan sedang menggores kertas.",
        "opsi": ["I am dancing", "I am sleeping", "I am writing"],
        "kunci": "I am writing"
    },
    {
        "petunjuk": "🛌 Mata merem dan berbaring di atas kasur.",
        "opsi": ["I am sleeping", "I am reading", "I am singing"],
        "kunci": "I am sleeping"
    },
    {
        "petunjuk": "🥛 Ada gelas berisi air manis di tangan.",
        "opsi": ["I am eating", "I am drinking", "I am playing"],
        "kunci": "I am drinking"
    }
]

# Inisialisasi State Skor dan Nomor Soal
if 'skor' not in st.session_state:
    st.session_state.skor = 0
if 'index' not in st.session_state:
    st.session_state.index = 0
if 'selesai' not in st.session_state:
    st.session_state.selesai = False

# Tampilan Kuis
if not st.session_state.selesai:
    soal_sekarang = daftar_soal[st.session_state.index]
    
    st.markdown(f"### Soal {st.session_state.index + 1} dari {len(daftar_soal)}")
    st.info(f"*Petunjuk:* {soal_sekarang['petunjuk']}")
    st.markdown("*What are you doing?*")
    
    # Form Pilihan Jawaban
    pilihan = st.radio("Pilih jawabanmu:", soal_sekarang["opsi"], key=f"radio_{st.session_state.index}")
    
    if st.button("Jawab 🚀"):
        if pilihan == soal_sekarang["kunci"]:
            st.success("🎉 HEBAT! Jawabanmu BENAR!")
            st.session_state.skor += 20
        else:
            st.error(f"❌ KURANG TEPAT! Jawaban yang benar: *{soal_sekarang['kunci']}*")
        
        # Lanjut Soal Berikutnya
        if st.session_state.index + 1 < len(daftar_soal):
            st.session_state.index += 1
            st.button("Soal Selanjutnya ➡️")
        else:
            st.session_state.selesai = True
            st.button("Lihat Hasil 🏆")

# Tampilan Hasil Akhir
else:
    st.balloons()
    st.header("🏆 GAME SELESAI! 🏆")
    st.write(f"Nilai Akhir Kamu: *{st.session_state.skor} / 100*")
    
    if st.session_state.skor == 100:
        st.success("Luar biasa! Semua jawaban benar! 🌟")
    elif st.session_state.skor >= 60:
        st.info("Bagus sekali! Tingkatkan lagi belajarnya! 👍")
    else:
        st.warning("Jangan berkecil hati, ayo coba lagi! 💪")
        
    if st.button("Main Lagi 🔄"):
        st.session_state.skor = 0
        st.session_state.index = 0
        st.session_state.selesai = False
        st.rerun()
