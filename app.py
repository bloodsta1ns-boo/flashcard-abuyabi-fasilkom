
import streamlit as st
import random

st.set_page_config(
    page_title="Flashcard Komputer",
    page_icon="💻",
    layout="centered"
)

# =========================
# DATA ISTILAH KOMPUTER
# =========================

data = [
    ("Hardware", "Perangkat keras komputer yang dapat dilihat dan disentuh."),
    ("Software", "Program atau aplikasi yang digunakan untuk menjalankan komputer."),
    ("Brainware", "Manusia yang menggunakan atau mengoperasikan komputer."),
    ("CPU", "Central Processing Unit, berfungsi sebagai otak komputer."),
    ("RAM", "Memori sementara untuk menyimpan data saat komputer bekerja."),
    ("ROM", "Memori yang menyimpan data secara permanen."),
    ("Monitor", "Perangkat output untuk menampilkan informasi visual."),
    ("Keyboard", "Perangkat input untuk memasukkan teks dan perintah."),
    ("Mouse", "Perangkat input untuk menggerakkan pointer."),
    ("Motherboard", "Papan utama tempat komponen komputer terhubung."),
    ("Hard Disk", "Perangkat penyimpanan data permanen."),
    ("SSD", "Media penyimpanan data berbasis memori flash."),
    ("Operating System", "Sistem operasi yang mengatur perangkat keras dan lunak."),
    ("Windows", "Sistem operasi komputer buatan Microsoft."),
    ("Linux", "Sistem operasi open-source berbasis Unix."),
    ("Internet", "Jaringan global yang menghubungkan berbagai perangkat."),
    ("Browser", "Aplikasi untuk mengakses halaman web."),
    ("Website", "Kumpulan halaman informasi yang dapat diakses melalui internet."),
    ("Server", "Komputer atau sistem yang menyediakan layanan kepada perangkat lain."),
    ("Client", "Perangkat atau program yang meminta layanan dari server."),
    ("Database", "Kumpulan data yang disimpan secara terorganisir."),
    ("Cloud Computing", "Penggunaan layanan komputasi melalui internet."),
    ("Firewall", "Sistem keamanan untuk mengontrol lalu lintas jaringan."),
    ("Antivirus", "Program untuk mendeteksi dan menghapus malware."),
    ("Malware", "Perangkat lunak berbahaya yang dapat merusak sistem."),
    ("Virus", "Program berbahaya yang dapat menyebar dan menginfeksi file."),
    ("IP Address", "Alamat unik perangkat dalam jaringan komputer."),
    ("Wi-Fi", "Teknologi jaringan nirkabel untuk menghubungkan perangkat."),
    ("USB", "Standar koneksi untuk menghubungkan perangkat elektronik."),
    ("HTML", "Bahasa markup untuk membuat struktur halaman web.")
]

# =========================
# SESSION STATE
# =========================

if "index" not in st.session_state:
    st.session_state.index = 0

if "show_answer" not in st.session_state:
    st.session_state.show_answer = False

if "category" not in st.session_state:
    st.session_state.category = "Semua"

# =========================
# HEADER
# =========================

st.title("💻 Flashcard Istilah Komputer")
st.write("Belajar istilah teknologi informasi dengan cara yang mudah dan menyenangkan.")

st.divider()

# =========================
# NAVIGASI
# =========================

menu = st.radio(
    "Pilih menu:",
    ["📚 Kartu Belajar", "🔍 Cari Istilah", "📝 Kuis"],
    horizontal=True
)

st.divider()

# =========================
# KARTU BELAJAR
# =========================

if menu == "📚 Kartu Belajar":

    st.subheader("📖 Kartu Belajar Digital")

    categories = ["Semua", "Hardware", "Software", "Jaringan", "Lainnya"]

    category = st.selectbox(
        "Pilih kategori:",
        categories
    )

    filtered_data = []

    for item in data:
        term = item[0]

        if category == "Semua":
            filtered_data.append(item)
        elif category == "Hardware" and term in [
            "Hardware", "CPU", "RAM", "ROM", "Monitor",
            "Keyboard", "Mouse", "Motherboard", "Hard Disk",
            "SSD", "USB"
        ]:
            filtered_data.append(item)
        elif category == "Software" and term in [
            "Software", "Operating System", "Windows",
            "Linux", "Browser", "Antivirus"
        ]:
            filtered_data.append(item)
        elif category == "Jaringan" and term in [
            "Internet", "Server", "Client", "IP Address",
            "Wi-Fi", "Firewall"
        ]:
            filtered_data.append(item)
        elif category == "Lainnya" and term in [
            "Brainware", "Website", "Database",
            "Cloud Computing", "Malware", "Virus", "HTML"
        ]:
            filtered_data.append(item)

    if filtered_data:

        if st.session_state.index >= len(filtered_data):
            st.session_state.index = 0

        term, meaning = filtered_data[st.session_state.index]

        st.progress(
            (st.session_state.index + 1) / len(filtered_data)
        )

        st.caption(
            f"Kartu {st.session_state.index + 1} dari {len(filtered_data)}"
        )

        st.markdown(
            """
            <style>
            .flashcard {
                background: linear-gradient(135deg, #2563eb, #7c3aed);
                padding: 45px 20px;
                border-radius: 20px;
                text-align: center;
                color: white;
                min-height: 190px;
                display: flex;
                flex-direction: column;
                justify-content: center;
                box-shadow: 0 8px 25px rgba(0,0,0,0.15);
            }
            .flashcard h2 {
                font-size: 30px;
                color: white;
            }
            .flashcard p {
                font-size: 17px;
                color: white;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.show_answer:
            st.markdown(
                f"""
                <div class="flashcard">
                    <h2>📖 Pengertian</h2>
                    <p>{meaning}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div class="flashcard">
                    <h2>💡 {term}</h2>
                    <p>Apa pengertian istilah ini?</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        if st.button("🔄 Lihat Pengertian", use_container_width=True):
            st.session_state.show_answer = not st.session_state.show_answer
            st.rerun()

        col1, col2 = st.columns(2)

        with col1:
            if st.button("⬅ Sebelumnya", use_container_width=True):
                st.session_state.index = (
                    st.session_state.index - 1
                ) % len(filtered_data)
                st.session_state.show_answer = False
                st.rerun()

        with col2:
            if st.button("Berikutnya ➡", use_container_width=True):
                st.session_state.index = (
                    st.session_state.index + 1
                ) % len(filtered_data)
                st.session_state.show_answer = False
                st.rerun()

# =========================
# PENCARIAN ISTILAH
# =========================

elif menu == "🔍 Cari Istilah":

    st.subheader("🔎 Cari Istilah Komputer")

    keyword = st.text_input(
        "Masukkan istilah yang ingin dicari:",
        placeholder="Contoh: CPU, RAM, Internet..."
    )

    results = [
        item for item in data
        if keyword.lower() in item[0].lower()
    ]

    if keyword:
        if results:
            for term, meaning in results:
                with st.expander(f"💻 {term}"):
                    st.write(meaning)
        else:
            st.warning("Istilah tidak ditemukan.")

    else:
        st.info("Masukkan kata kunci untuk mencari istilah.")

# =========================
# KUIS
# =========================

elif menu == "📝 Kuis":

    st.subheader("🧠 Kuis Istilah Komputer")

    if "quiz_index" not in st.session_state:
        st.session_state.quiz_index = 0

    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0

    if "quiz_answered" not in st.session_state:
        st.session_state.quiz_answered = False

    if "quiz_options" not in st.session_state:
        st.session_state.quiz_options = None

    if "quiz_data" not in st.session_state:
        st.session_state.quiz_data = random.sample(data, 10)

    if st.session_state.quiz_index < 10:

        question = st.session_state.quiz_data[
            st.session_state.quiz_index
        ]

        correct_answer = question[1]

        if st.session_state.quiz_options is None:
            wrong_answers = [
                item[1] for item in data if item != question
            ]
            options = random.sample(wrong_answers, 3)
            options.append(correct_answer)
            random.shuffle(options)
            st.session_state.quiz_options = options

        st.progress((st.session_state.quiz_index + 1) / 10)

        st.write(
            f"Pertanyaan {st.session_state.quiz_index + 1} dari 10"
        )

        st.markdown(f"### Apa pengertian dari {question[0]}?")

        answer = st.radio(
            "Pilih jawaban:",
            st.session_state.quiz_options,
            index=None,
            key=f"answer_{st.session_state.quiz_index}"
        )

        if st.button("Periksa Jawaban", disabled=answer is None):
            st.session_state.quiz_answered = True
            st.session_state.correct = (answer == correct_answer)

            if st.session_state.correct:
                st.session_state.quiz_score += 1

            st.rerun()

        if st.session_state.quiz_answered:

            if st.session_state.correct:
                st.success("🎉 Benar! Jawaban kamu tepat.")
            else:
                st.error("❌ Kurang tepat!")

            st.info(f"Jawaban benar: {correct_answer}")

            if st.button("Pertanyaan Berikutnya ➡"):
                st.session_state.quiz_index += 1
                st.session_state.quiz_answered = False
                st.session_state.quiz_options = None
                st.rerun()

    else:

        st.success("🎊 Kuis selesai!")

        st.metric(
            "Skor Akhir",
            f"{st.session_state.quiz_score}/10"
        )

        st.write("Terima kasih sudah belajar!")

        if st.button("🔄 Ulangi Kuis"):
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.quiz_options = None
            st.session_state.quiz_data = random.sample(data, 10)
            st.rerun()

# =========================
# FOOTER
# =========================

st.divider()

st.caption("© 2026 Flashcard Istilah Komputer | Aplikasi Pembelajaran PTI")
