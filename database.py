import sqlite3

# ==========================
# KONEKSI DATABASE
# ==========================

conn = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = conn.cursor()

# ==========================
# TABEL USERS
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(

id INTEGER PRIMARY KEY AUTOINCREMENT,

username TEXT,

password TEXT

)
""")

# ==========================
# TABEL KRITERIA
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS kriteria(

id INTEGER PRIMARY KEY AUTOINCREMENT,

kode TEXT,

nama TEXT,

bobot REAL,

jenis TEXT

)
""")

# ==========================
# TABEL ALTERNATIF
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS alternatif(

id INTEGER PRIMARY KEY AUTOINCREMENT,

kode TEXT,

nama TEXT

)
""")

# ==========================
# TABEL NILAI
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS nilai(

id INTEGER PRIMARY KEY AUTOINCREMENT,

printer TEXT,

c1 REAL,

c2 REAL,

c3 REAL,

c4 REAL,

c5 REAL

)
""")

# =====================================================
# USER DEFAULT
# =====================================================

cursor.execute("SELECT COUNT(*) FROM users")

if cursor.fetchone()[0] == 0:

    cursor.execute("""

    INSERT INTO users(username,password)

    VALUES('vira','12345')

    """)

# =====================================================
# DATA KRITERIA DEFAULT
# =====================================================

cursor.execute("SELECT COUNT(*) FROM kriteria")

jumlah = cursor.fetchone()[0]

if jumlah != 5:

    cursor.execute("DELETE FROM kriteria")

    data = [

        ("C1","Harga",0.30,"Cost"),
        ("C2","Kecepatan Cetak",0.25,"Benefit"),
        ("C3","Resolusi",0.20,"Benefit"),
        ("C4","Kapasitas Tinta",0.15,"Benefit"),
        ("C5","Konektivitas",0.10,"Benefit")

    ]

    cursor.executemany("""

    INSERT INTO kriteria
    (kode,nama,bobot,jenis)

    VALUES(?,?,?,?)

    """, data)

# =====================================================
# DATA ALTERNATIF DEFAULT
# =====================================================

cursor.execute("SELECT COUNT(*) FROM alternatif")

jumlah = cursor.fetchone()[0]

if jumlah != 15:

    cursor.execute("DELETE FROM alternatif")

    data = [

        ("A1","Canon PIXMA G3010"),
        ("A2","Epson L3250"),
        ("A3","HP Smart Tank 580"),
        ("A4","Brother DCP-T420W"),
        ("A5","Canon G2020"),
        ("A6","Epson L3210"),
        ("A7","HP Ink Tank 315"),
        ("A8","Brother DCP-T720DW"),
        ("A9","Epson L4260"),
        ("A10","HP Smart Tank 750"),
        ("A11","Canon PIXMA G3730"),
        ("A12","Epson L5290"),
        ("A13","Brother DCP-B7535DW"),
        ("A14","HP Smart Tank 670"),
        ("A15","Canon MAXIFY GX3070")

    ]

    cursor.executemany("""

    INSERT INTO alternatif
    (kode,nama)

    VALUES(?,?)

    """, data)

    # =====================================================
# DATA NILAI DEFAULT
# =====================================================

cursor.execute("SELECT COUNT(*) FROM nilai")

jumlah = cursor.fetchone()[0]

if jumlah != 15:

    cursor.execute("DELETE FROM nilai")

    data = [

        ("Canon PIXMA G3010",4,3,4,3,4),
        ("Epson L3250",3,5,5,4,3),
        ("HP Smart Tank 580",5,4,4,5,4),
        ("Brother DCP-T420W",2,3,3,4,5),
        ("Canon G2020",4,4,4,3,3),
        ("Epson L3210",3,3,5,4,2),
        ("HP Ink Tank 315",5,2,3,5,3),
        ("Brother DCP-T720DW",2,5,4,4,5),
        ("Epson L4260",3,4,5,5,4),
        ("HP Smart Tank 750",4,5,4,5,5),
        ("Canon PIXMA G3730",4,4,5,4,4),
        ("Epson L5290",3,5,5,5,4),
        ("Brother DCP-B7535DW",2,5,4,5,5),
        ("HP Smart Tank 670",4,4,4,5,5),
        ("Canon MAXIFY GX3070",3,5,5,5,5)

    ]

    cursor.executemany("""

    INSERT INTO nilai
    (printer,c1,c2,c3,c4,c5)

    VALUES(?,?,?,?,?,?)

    """, data)

# =====================================================
# SIMPAN DATABASE
# =====================================================

conn.commit()

print("Database berhasil dibuat.")