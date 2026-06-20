import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# KONEKSI DATABASE
# ==========================
conn = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = conn.cursor()


# ==========================
# HALAMAN INFOGRAFIS
# ==========================
def tampilkan_infografis():

    # ==========================
    # HEADER
    # ==========================
    st.markdown("""
    <div style="
    background:white;
    padding:10px;
    border-radius:15px;
    width:70%;
    margin:auto;
    margin-bottom:25px;
    box-shadow:0px 3px 8px rgba(0,0,0,.08);
    ">
        <h3 style="
        text-align:center;
        color:#ff4f81;
        font-size:28px;
        margin:5px;
        ">
        📈 Infografis SPK Printer
        </h3>
    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # HITUNG DATA
    # ==========================

    cursor.execute("SELECT COUNT(*) FROM alternatif")
    jumlah_printer = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM kriteria")
    jumlah_kriteria = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM kriteria
    WHERE jenis='Benefit'
    """)
    benefit = cursor.fetchone()[0]

    cursor.execute("""
    SELECT COUNT(*)
    FROM kriteria
    WHERE jenis='Cost'
    """)
    cost = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM nilai")
    jumlah_nilai = cursor.fetchone()[0]

    # ==========================
    # CARD STATISTIK
    # ==========================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.markdown(f"""
            <div style="text-align:center;">
                <div style="font-size:45px;">🖨️</div>
                <h4>Total Printer</h4>
                <h1 style="color:#ff4f81;">{jumlah_printer}</h1>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        with st.container(border=True):
            st.markdown(f"""
            <div style="text-align:center;">
                <div style="font-size:45px;">📋</div>
                <h4>Total Kriteria</h4>
                <h1 style="color:#ff4f81;">{jumlah_kriteria}</h1>
            </div>
            """, unsafe_allow_html=True)

    with col3:
        with st.container(border=True):
            st.markdown(f"""
            <div style="text-align:center;">
                <div style="font-size:45px;">👍</div>
                <h4>Benefit</h4>
                <h1 style="color:#ff4f81;">{benefit}</h1>
            </div>
            """, unsafe_allow_html=True)

    with col4:
        with st.container(border=True):
            st.markdown(f"""
            <div style="text-align:center;">
                <div style="font-size:45px;">👎</div>
                <h4>Cost</h4>
                <h1 style="color:#ff4f81;">{cost}</h1>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # ==========================
    # DATA GRAFIK
    # ==========================

    kategori = [
        "Printer",
        "Kriteria",
        "Penilaian"
    ]

    jumlah = [
        jumlah_printer,
        jumlah_kriteria,
        jumlah_nilai
    ]

    kiri, kanan = st.columns(2)

    # ==========================
    # BAR CHART
    # ==========================

    with kiri:

        with st.container(border=True):

            st.subheader("📊 Statistik Data Sistem")

            fig, ax = plt.subplots(figsize=(6,4))

            warna = [
                "#ff80ab",
                "#64b5f6",
                "#81c784"
            ]

            ax.bar(
                kategori,
                jumlah,
                color=warna,
                edgecolor="black"
            )

            ax.set_ylabel("Jumlah Data")

            ax.set_title(
                "Statistik Data Sistem"
            )

            for i, v in enumerate(jumlah):

                ax.text(
                    i,
                    v + 0.2,
                    str(v),
                    ha="center",
                    fontsize=10,
                    fontweight="bold"
                )

            st.pyplot(fig)

    # ==========================
    # PIE / DONUT CHART
    # ==========================

    with kanan:

        with st.container(border=True):

            st.subheader("🥧 Komposisi Data Sistem")

            fig2, ax2 = plt.subplots(figsize=(6,4))

            ax2.pie(
                jumlah,
                labels=kategori,
                autopct="%1.1f%%",
                startangle=90,
                wedgeprops=dict(width=0.45),
                colors=[
                    "#ff80ab",
                    "#64b5f6",
                    "#81c784"
                ]
            )

            ax2.axis("equal")

            st.pyplot(fig2)

    st.divider()

    # ==========================
    # PRINTER TERBAIK
    # ==========================

    st.subheader("🏆 Printer Terbaik")

    cursor.execute("""
        SELECT printer,c1,c2,c3,c4,c5
        FROM nilai
    """)

    data = cursor.fetchall()

    if len(data) == 0:

        st.warning("Belum ada data penilaian.")

        return

    df = pd.DataFrame(
        data,
        columns=[
            "Printer",
            "C1",
            "C2",
            "C3",
            "C4",
            "C5"
        ]
    )

    cursor.execute("""
        SELECT bobot,jenis
        FROM kriteria
        ORDER BY kode
    """)

    kriteria = cursor.fetchall()

    bobot = [x[0] for x in kriteria]
    jenis = [x[1] for x in kriteria]

    normalisasi = df.copy()

    kolom = [
        "C1",
        "C2",
        "C3",
        "C4",
        "C5"
    ]

    for i in range(len(kolom)):

        if jenis[i] == "Benefit":

            normalisasi[kolom[i]] = (
                df[kolom[i]] /
                df[kolom[i]].max()
            )

        else:

            normalisasi[kolom[i]] = (
                df[kolom[i]].min() /
                df[kolom[i]]
            )

    df["Nilai SAW"] = (

        normalisasi["C1"] * bobot[0] +
        normalisasi["C2"] * bobot[1] +
        normalisasi["C3"] * bobot[2] +
        normalisasi["C4"] * bobot[3] +
        normalisasi["C5"] * bobot[4]

    ).round(4)

    terbaik = df.sort_values(
        by="Nilai SAW",
        ascending=False
    ).iloc[0]

    with st.container(border=True):

        st.success(f"""
### 🏆 Printer Terbaik

**{terbaik['Printer']}**

Nilai SAW : **{terbaik['Nilai SAW']:.4f}**
""")