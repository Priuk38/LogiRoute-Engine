""" Konfigurasi utama LogiRoute Engine."""

#Informasi aplikasi
APP_NAME = "LogiRoute Engine"
APP_VERSION = "1.0"

#Konfigurasi Custom Hash Table
HASH_TABLE_SIZE = 11

#Ketentuan Tracking ID
TRACKING_ID_LENGTH = 5
MIN_TRACKING_ID = 10000
MAX_TRACKING_ID = 99999

#Kategori barang
CATEGORIES = [
    "Elektronik",
    "Peralatan",
    "Fashion",
    "Pangan",
    "Kosmetik",
    "Kesehatan"
]

#Kondisi paket
PACKAGE_CONDITIONS = [
    "Baik",
    "Rusak"
]

#Pemetaan kategori ke prefix rak
CATEGORY_RACK_PREFIX = {
    "Elektronik": "R-1",
    "Peralatan": "R-1",
    "Fashion": "R-2",
    "Pangan": "R-2",
    "Kosmetik": "R-3",
    "Kesehatan": "R-3"
}

#Pemetaan prefix rak ke node graf
RACK_NODE_MAPPING = {
    "R-1": "C",
    "R-2": "D",
    "R-3": "E",
    "RETUR": "B"
}
#Node pada denah gudang
WAREHOUSE_NODES = {
    "A": "Dock Penerimaan",
    "B": "Zona Sortir Cepat",
    "C": "Rak Aisle 1",
    "D": "Rak Aisle 2",
    "E": "Zona Cold Storage",
    "F": "Area Pengepakan",
    "G": "Dock Pengiriman"
}
