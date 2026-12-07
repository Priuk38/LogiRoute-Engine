""" Konfigurasi utama LogiRoute Engine."""

#Informasi aplikasi
APP_NAME = "LogiRoute Engine"
APP_VERSION = "1.0.0"

#Konfigurasi Hash Table
HASH_TABLE_SIZE = 11

#Daftar kategori barang
CATEGORIES = [
    "Elektronik",
    "Peralatan",
    "Fashion",
    "Pangan",
    "Kosmetik",
    "Kesehatan"
]

#Daftar kondisi paket
PACKAGE_CONDITIONS = [
    "Baik",
    "Rusak"
]

#Pemetaan kategori ke zona gudang
CATEGORY_ZONES = {
    "Elektronik": "R-1",
    "Peralatan": "R-1",
    "Fashion": "R-2",
    "Pangan": "R-2",
    "Kosmetik": "R-3",
    "Kesehatan": "R-3"
}

#Format Tracking ID
TRACKING_ID_LENGTH = 5