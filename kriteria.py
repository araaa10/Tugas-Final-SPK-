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
# HALAMAN KRITERIA
# ==========================
def tampilkan_kriteria():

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
    📋 Data Kriteria
    </h3>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # ==========================
    # AMBIL DATA
    # ==========================
    cursor.execute("SELECT * FROM kriteria")
    data = cursor.fetchall()

    if len(data) == 0:

        st.warning("Belum ada data.")

        df = pd.DataFrame(
            columns=[
                "ID",
                "Kode",
                "Nama Kriteria",
                "Bobot",
                "Jenis"
            ]
        )

    else:

        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "Kode",
                "Nama Kriteria",
                "Bobot",
                "Jenis"
            ]
        )

        st.dataframe(
            df.drop(columns=["ID"]),
            use_container_width=True,
            hide_index=True
        )

    st.write("")

    # ==========================
    # TAMBAH DATA
    # ==========================
    with st.expander("➕ Tambah Kriteria"):

        kode = st.text_input("Kode")

        nama = st.text_input("Nama Kriteria")

        bobot = st.number_input(
            "Bobot",
            min_value=0.0,
            max_value=1.0,
            step=0.05,
            format="%.2f"
        )

        jenis = st.selectbox(
            "Jenis",
            ["Benefit", "Cost"]
        )

        if st.button("💾 Simpan"):

            cursor.execute(
                """
                INSERT INTO kriteria(kode,nama,bobot,jenis)
                VALUES(?,?,?,?)
                """,
                (kode, nama, bobot, jenis)
            )

            conn.commit()

            st.success("Data berhasil ditambahkan.")

            st.rerun()

    # ==========================
    # EDIT DATA
    # ==========================
    if len(df) != 0:

        st.write("")

        with st.expander("✏ Edit Kriteria"):

            pilihan = st.selectbox(
                "Pilih Kriteria",
                df["ID"],
                format_func=lambda x: df[df["ID"] == x]["Nama Kriteria"].values[0]
            )

            cursor.execute(
                "SELECT * FROM kriteria WHERE id=?",
                (pilihan,)
            )

            hasil = cursor.fetchone()

            kode = st.text_input(
                "Kode",
                value=hasil[1],
                key="edit_kode"
            )

            nama = st.text_input(
                "Nama",
                value=hasil[2],
                key="edit_nama"
            )

            bobot = st.number_input(
                "Bobot",
                value=float(hasil[3]),
                step=0.05,
                format="%.2f",
                key="edit_bobot"
            )

            jenis = st.selectbox(
                "Jenis",
                ["Benefit", "Cost"],
                index=0 if hasil[4] == "Benefit" else 1,
                key="edit_jenis"
            )

            if st.button("💾 Update"):

                cursor.execute(
                    """
                    UPDATE kriteria
                    SET
                    kode=?,
                    nama=?,
                    bobot=?,
                    jenis=?
                    WHERE id=?
                    """,
                    (
                        kode,
                        nama,
                        bobot,
                        jenis,
                        pilihan
                    )
                )

                conn.commit()

                st.success("Data berhasil diupdate.")

                st.rerun()

        # ==========================
        # HAPUS DATA
        # ==========================
        st.write("")

        with st.expander("🗑 Hapus Kriteria"):

            hapus = st.selectbox(
                "Pilih Kriteria",
                df["ID"],
                format_func=lambda x: df[df["ID"] == x]["Nama Kriteria"].values[0],
                key="hapus"
            )

            st.warning("Data yang dihapus tidak dapat dikembalikan.")

            if st.button("🗑 Hapus"):

                cursor.execute(
                    "DELETE FROM kriteria WHERE id=?",
                    (hapus,)
                )

                conn.commit()

                st.success("Data berhasil dihapus.")

                st.rerun()