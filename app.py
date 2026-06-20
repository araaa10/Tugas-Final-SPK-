import streamlit as st
import sqlite3

# ==========================
# KONFIGURASI
# ==========================
st.set_page_config(
    page_title="SPK Printer Terbaik",
    page_icon="🖨️",
    layout="wide"
)

# ==========================
# CSS
# ==========================
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================
# DATABASE
# ==========================
conn = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = conn.cursor()

# ==========================
# SESSION LOGIN
# ==========================
if "login" not in st.session_state:
    st.session_state.login = False

# ==========================
# HALAMAN LOGIN
# ==========================
if not st.session_state.login:

    st.markdown(
        "<h1 class='title'>🖨️ SPK Printer Terbaik</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='subtitle'>Silakan login terlebih dahulu</p>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1,2,1])

    with col2:

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login", use_container_width=True):

            cursor.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, password)
            )

            data = cursor.fetchone()

            if data:

                st.session_state.login = True
                st.rerun()

            else:

                st.error("Username atau Password salah")

# ==========================
# DASHBOARD
# ==========================
else:

    from home import tampilkan_home
    from kriteria import tampilkan_kriteria
    from alternatif import tampilkan_alternatif
    from nilai import tampilkan_nilai
    from saw import tampilkan_saw
    from infografis import tampilkan_infografis

    menu = st.navigation([

        st.Page(
            tampilkan_home,
            title="🏠 Home"
        ),

        st.Page(
            tampilkan_kriteria,
            title="📋 Data Kriteria"
        ),

        st.Page(
            tampilkan_alternatif,
            title="🖨 Data Alternatif"
        ),

        st.Page(
            tampilkan_nilai,
            title="📊 Data Nilai"
        ),

        st.Page(
            tampilkan_saw,
            title="🧮 Perhitungan SAW"
        ),

        st.Page(
        tampilkan_infografis,
        title="📈 Infografis"
        )

    ])

    menu.run()

    st.sidebar.divider()

    if st.sidebar.button("🚪 Logout"):

        st.session_state.login = False
        st.rerun()