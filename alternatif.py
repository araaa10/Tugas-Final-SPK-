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
# HALAMAN ALTERNATIF
# ==========================
def tampilkan_alternatif():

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
    🖨 Data Alternatif
    </h3>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # ==========================
    # TAMPILKAN DATA
    # ==========================
    cursor.execute("SELECT * FROM alternatif")

    data = cursor.fetchall()

    if len(data) == 0:

        st.warning("Belum ada data alternatif.")

        df = pd.DataFrame(
            columns=[
                "ID",
                "Kode",
                "Nama Printer"
            ]
        )

    else:

        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "Kode",
                "Nama Printer"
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
    with st.expander("➕ Tambah Printer"):

        kode = st.text_input("Kode Printer")

        nama = st.text_input("Nama Printer")

        if st.button("💾 Simpan Printer"):

            # Simpan ke tabel alternatif
            cursor.execute(
                """
                INSERT INTO alternatif(kode,nama)
                VALUES(?,?)
                """,
                (kode, nama)
            )

            # Otomatis membuat data nilai
            cursor.execute(
                """
                INSERT INTO nilai
                (printer,c1,c2,c3,c4,c5)
                VALUES(?,?,?,?,?,?)
                """,
                (
                    nama,
                    0,
                    0,
                    0,
                    0,
                    0
                )
            )

            conn.commit()

            st.success("Data printer berhasil ditambahkan.")

            st.rerun()

    # ==========================
    # EDIT DATA
    # ==========================
    if len(df) != 0:

        st.write("")

        with st.expander("✏ Edit Printer"):

            pilihan = st.selectbox(
                "Pilih Printer",
                df["ID"],
                format_func=lambda x: df[df["ID"] == x]["Nama Printer"].values[0]
            )

            cursor.execute(
                "SELECT * FROM alternatif WHERE id=?",
                (pilihan,)
            )

            hasil = cursor.fetchone()

            kode = st.text_input(
                "Kode",
                value=hasil[1],
                key="edit_kode"
            )

            nama = st.text_input(
                "Nama Printer",
                value=hasil[2],
                key="edit_nama"
            )

            if st.button("💾 Update Printer"):

                # Update alternatif
                cursor.execute("""
                UPDATE alternatif
                SET
                kode=?,
                nama=?
                WHERE id=?
                """,
                (
                    kode,
                    nama,
                    pilihan
                ))

                # Update nama printer pada tabel nilai
                cursor.execute("""
                UPDATE nilai
                SET printer=?
                WHERE printer=?
                """,
                (
                    nama,
                    hasil[2]
                ))

                conn.commit()

                st.success("Data berhasil diupdate.")

                st.rerun()

        # ==========================
        # HAPUS DATA
        # ==========================
        st.write("")

        with st.expander("🗑 Hapus Printer"):

            hapus = st.selectbox(
                "Pilih Printer",
                df["ID"],
                format_func=lambda x: df[df["ID"] == x]["Nama Printer"].values[0],
                key="hapus"
            )

            st.warning("Data yang dihapus tidak dapat dikembalikan.")

            if st.button("🗑 Hapus Printer"):

                cursor.execute(
                    "SELECT nama FROM alternatif WHERE id=?",
                    (hapus,)
                )

                nama_printer = cursor.fetchone()[0]

                # Hapus dari alternatif
                cursor.execute(
                    "DELETE FROM alternatif WHERE id=?",
                    (hapus,)
                )

                # Hapus juga dari tabel nilai
                cursor.execute(
                    "DELETE FROM nilai WHERE printer=?",
                    (nama_printer,)
                )

                conn.commit()

                st.success("Data berhasil dihapus.")

                st.rerun()