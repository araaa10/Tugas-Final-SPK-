import streamlit as st

def tampilkan_home():

    # ===========================
    # HEADER
    # ===========================
    st.markdown("""
    <div style="
        background:white;
        padding:20px;
        border-radius:18px;
        margin-bottom:20px;
    ">
        <h2 style="
            text-align:center;
            color:#ff4f81;
            margin:0;
            font-size:36px;
        ">
        🖨 Sistem Pendukung Keputusan Pemilihan Printer Terbaik
        </h2>
    </div>
    """, unsafe_allow_html=True)

    kiri, kanan = st.columns([1,2])

    # ===========================
    # KOLOM KIRI
    # ===========================
    with kiri:

        st.markdown("""
        <div style="
            background:#f7b6c8;
            padding:25px;
            border-radius:20px;
            min-height:470px;
        ">

        <h2 style="
            color:white;
            margin-top:0;
            margin-bottom:18px;
        ">
        Apa itu Metode SAW?
        </h2>

        <p style="
            color:white;
            font-size:16px;
            line-height:1.8;
            text-align:justify;
            margin:0;
        ">

        <b>Simple Additive Weighting (SAW)</b> merupakan metode Sistem Pendukung
        Keputusan yang digunakan untuk menentukan alternatif terbaik berdasarkan
        bobot setiap kriteria.

        Metode ini mampu memberikan rekomendasi secara objektif sehingga
        membantu pengguna memilih printer yang paling sesuai dengan kebutuhan.

        Dalam sistem ini metode SAW digunakan sebagai dasar perhitungan untuk
        memperoleh hasil peringkat printer terbaik.

        </p>

        </div>
        """, unsafe_allow_html=True)

    # ===========================
    # KOLOM KANAN
    # ===========================
    with kanan:

        st.markdown("""
        <div style="
            background:white;
            padding:25px;
            border-radius:20px;
            box-shadow:0px 5px 15px rgba(0,0,0,.10);
            min-height:470px;
        ">

        <h1 style="
            color:#ff4f81;
            font-size:30px;
            font-weight:bold;
            line-height:1.2;
            margin:0;
            padding:0;
        ">
        SPK PEMILIHAN PRINTER TERBAIK
        </h1>

        <p style="
            color:#555;
            font-size:15px;
            line-height:1.7;
            text-align:justify;
            margin-top:8px;
            margin-bottom:12px;
        ">

        Sistem Pendukung Keputusan (SPK) Pemilihan Printer Terbaik menggunakan
        metode <b>Simple Additive Weighting (SAW)</b> dibuat untuk membantu
        pengguna menentukan printer terbaik berdasarkan beberapa kriteria
        sehingga proses pengambilan keputusan menjadi lebih cepat, objektif,
        dan akurat.

        </p>

        <hr style="
            border:1px solid #f7b6c8;
            margin:12px 0 15px 0;
        ">

        <h3 style="
            color:#ff4f81;
            font-size:24px;
            margin:0 0 10px 0;
        ">
        Latar Belakang
        </h3>

        <p style="
            color:#555;
            font-size:15px;
            line-height:1.8;
            text-align:justify;
            margin:0;
        ">

        Perkembangan teknologi percetakan saat ini menghadirkan berbagai jenis
        printer dengan spesifikasi, harga, dan fitur yang beragam. Banyaknya
        pilihan printer sering membuat pengguna mengalami kesulitan dalam
        menentukan printer yang sesuai dengan kebutuhan. Oleh karena itu
        diperlukan sebuah Sistem Pendukung Keputusan yang mampu memberikan
        rekomendasi printer terbaik berdasarkan beberapa kriteria sehingga proses
        pemilihan menjadi lebih mudah, cepat, dan objektif. Sistem ini dibangun
        menggunakan metode <b>Simple Additive Weighting (SAW)</b> yang mampu
        melakukan proses perhitungan berdasarkan nilai bobot setiap kriteria
        untuk menghasilkan rekomendasi printer terbaik.

        </p>

        </div>
        """, unsafe_allow_html=True)