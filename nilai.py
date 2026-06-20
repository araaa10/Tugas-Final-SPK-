import streamlit as st
import sqlite3
import pandas as pd

# ==========================
# KONEKSI DATABASE
# ==========================

conn = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = conn.cursor()


# ==========================
# HALAMAN NILAI
# ==========================

def tampilkan_nilai():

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
    📊 Data Nilai Alternatif
    </h3>

    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # TABEL NILAI
    # ==========================

    cursor.execute("SELECT * FROM nilai")

    data = cursor.fetchall()

    if len(data) == 0:

        st.warning("Belum ada data nilai.")

        return

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Printer",
            "C1",
            "C2",
            "C3",
            "C4",
            "C5"
        ]
    )

    st.dataframe(
        df.drop(columns=["ID"]),
        use_container_width=True,
        hide_index=True
    )

    st.write("")

    # ==========================
    # EDIT NILAI
    # ==========================

    with st.expander("✏ Edit Nilai"):

        pilihan = st.selectbox(
            "Pilih Printer",
            df["ID"],
            format_func=lambda x: df[df["ID"]==x]["Printer"].values[0]
        )

        cursor.execute(
            "SELECT * FROM nilai WHERE id=?",
            (pilihan,)
        )

        hasil = cursor.fetchone()

        st.write("### Masukkan Nilai Kriteria")

        c1 = st.number_input(
            "C1 - Harga",
            value=float(hasil[2]),
            min_value=0.0,
            max_value=5.0,
            step=1.0
        )

        c2 = st.number_input(
            "C2 - Kecepatan Cetak",
            value=float(hasil[3]),
            min_value=0.0,
            max_value=5.0,
            step=1.0
        )

        c3 = st.number_input(
            "C3 - Resolusi",
            value=float(hasil[4]),
            min_value=0.0,
            max_value=5.0,
            step=1.0
        )

        c4 = st.number_input(
            "C4 - Kapasitas Tinta",
            value=float(hasil[5]),
            min_value=0.0,
            max_value=5.0,
            step=1.0
        )

        c5 = st.number_input(
            "C5 - Konektivitas",
            value=float(hasil[6]),
            min_value=0.0,
            max_value=5.0,
            step=1.0
        )

        if st.button("💾 Simpan Nilai"):

            cursor.execute("""
            UPDATE nilai
            SET
            c1=?,
            c2=?,
            c3=?,
            c4=?,
            c5=?
            WHERE id=?
            """,
            (
                c1,
                c2,
                c3,
                c4,
                c5,
                pilihan
            ))

            conn.commit()

            st.success("Nilai berhasil diperbarui.")

            st.rerun()