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
# HALAMAN PERHITUNGAN SAW
# ==========================
def tampilkan_saw():

    # ==========================
    # JUDUL
    # ==========================
    st.markdown("""
    <div style="
    background:white;
    padding:10px;
    border-radius:15px;
    width:70%;
    margin:auto;
    margin-bottom:20px;
    box-shadow:0px 3px 8px rgba(0,0,0,.08);
    ">
    <h3 style="
    text-align:center;
    color:#ff4f81;
    font-size:28px;
    margin:5px;
    ">
    🧮 Perhitungan Metode SAW
    </h3>
    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # MATRIKS KEPUTUSAN
    # ==========================
    st.subheader("Matriks Keputusan")

    cursor.execute("""
    SELECT printer,c1,c2,c3,c4,c5
    FROM nilai
    """)

    data = cursor.fetchall()

    if len(data) == 0:
        st.warning("Belum ada data nilai.")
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

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Matriks keputusan merupakan nilai awal setiap alternatif sebelum dilakukan normalisasi."
    )

    # ==========================
    # DATA KRITERIA
    # ==========================
    cursor.execute("""
    SELECT bobot,jenis
    FROM kriteria
    ORDER BY kode
    """)

    kriteria = cursor.fetchall()

    bobot = [x[0] for x in kriteria]
    jenis = [x[1] for x in kriteria]

    # ==========================
    # NORMALISASI
    # ==========================
    st.divider()
    st.subheader("Matriks Normalisasi")

    normalisasi = df.copy()

    kolom = ["C1","C2","C3","C4","C5"]

    for i in range(len(kolom)):

        nilai = df[kolom[i]]

        if jenis[i] == "Benefit":

            normalisasi[kolom[i]] = (
                nilai / nilai.max()
            ).round(3)

        else:

            normalisasi[kolom[i]] = (
                nilai.min() / nilai
            ).round(3)

    st.dataframe(
        normalisasi,
        use_container_width=True,
        hide_index=True
    )

    st.success("Normalisasi berhasil dilakukan.")

    # ==========================
    # NILAI PREFERENSI
    # ==========================
    st.divider()
    st.subheader("Nilai Preferensi")

    preferensi = normalisasi.copy()

    preferensi["Nilai SAW"] = (
        normalisasi["C1"] * bobot[0] +
        normalisasi["C2"] * bobot[1] +
        normalisasi["C3"] * bobot[2] +
        normalisasi["C4"] * bobot[3] +
        normalisasi["C5"] * bobot[4]
    ).round(4)

    st.dataframe(
        preferensi[["Printer","Nilai SAW"]],
        use_container_width=True,
        hide_index=True
    )

    st.success("Nilai preferensi berhasil dihitung.")

    # ==========================
    # RANKING
    # ==========================
    st.divider()
    st.subheader("Ranking Printer")

    ranking = preferensi.sort_values(
        by="Nilai SAW",
        ascending=False
    ).reset_index(drop=True)

    ranking.index += 1

    ranking = ranking.rename_axis(
        "Ranking"
    ).reset_index()

    st.dataframe(
        ranking,
        use_container_width=True,
        hide_index=True
    )

    # ==========================
    # PRINTER TERBAIK
    # ==========================
    st.divider()

    terbaik = ranking.iloc[0]

    st.markdown(f"""
    <div style="
    background:#d4edda;
    padding:20px;
    border-radius:15px;
    border-left:8px solid green;
    margin-bottom:20px;
    ">

    <h3>🏆 Printer Terbaik</h3>

    <h2>{terbaik['Printer']}</h2>

    <h4>Nilai SAW : {terbaik['Nilai SAW']:.4f}</h4>

    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # GRAFIK RANKING
    # ==========================
    st.divider()
    st.subheader("📊 Grafik Ranking Printer")

    fig, ax = plt.subplots(figsize=(12,6))

    ax.bar(
        ranking["Printer"],
        ranking["Nilai SAW"]
    )

    ax.set_title("Grafik Ranking Printer Berdasarkan Metode SAW")
    ax.set_xlabel("Printer")
    ax.set_ylabel("Nilai SAW")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    st.pyplot(fig)