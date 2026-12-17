
"""Modul penerimaan paket baru LogiRoute Engine."""

import math
from datetime import datetime

from config import (
    CATEGORIES,
    PACKAGE_CONDITIONS,
    TRACKING_ID_LENGTH,
    MIN_TRACKING_ID,
    MAX_TRACKING_ID
)
from modules.storage import save_new_package

from modules.rack_mapping import get_rack_prefix


def generate_tracking_id(inventory):
    """Membuat Tracking ID unik sepanjang 5 digit."""

    used_ids = {
        int(package["resi_id"])
        for package in inventory
    }

    for tracking_id in range(
        MIN_TRACKING_ID,
        MAX_TRACKING_ID + 1
    ):
        if tracking_id not in used_ids:
            return str(tracking_id)

    raise ValueError("Tracking ID sudah habis!")


def register_package(data, inventory, rack_tujuan, hash_table):
    """Memvalidasi dan mendaftarkan paket baru."""

    # 1. Validasi nama barang
    nama_barang = data["nama_barang"].strip()

    if not nama_barang:
        raise ValueError("Nama barang tidak boleh kosong!")

    # 2. Validasi kode barang
    kode_barang = data["kode_barang"].strip()

    if not kode_barang:
        raise ValueError("Kode barang tidak boleh kosong!")

    # 3. Validasi kategori
    kategori = data["kategori"].strip()

    if kategori not in CATEGORIES:
        raise ValueError("Kategori barang tidak valid!")

    # 4. Validasi berat
    try:
        berat_kg = float(data["berat_kg"])
    except (ValueError, TypeError):
        raise ValueError(
            "Berat barang harus berupa angka positif!"
        )

    if not math.isfinite(berat_kg) or berat_kg <= 0:
        raise ValueError(
            "Berat barang harus berupa angka positif!"
        )

    # 5. Validasi format dan tanggal
    expired_date = data["expired_date"].strip()

    try:
        parsed_date = datetime.strptime(
            expired_date,
            "%Y-%m-%d"
        )

        if parsed_date.strftime("%Y-%m-%d") != expired_date:
            raise ValueError

    except ValueError:
        raise ValueError(
            "Format tanggal tidak valid! Gunakan YYYY-MM-DD!"
        )

    # 6. Validasi kondisi paket
    kondisi = data["kondisi"].strip()

    if kondisi not in PACKAGE_CONDITIONS:
        raise ValueError("Kondisi paket tidak valid!")

    if kondisi == "Rusak":
        raise ValueError("Paket rusak ditolak!")

    # 7. Validasi nomor rak
    if not isinstance(rack_tujuan, str):
        raise ValueError("Format rak tujuan tidak valid!")

    rack_tujuan = rack_tujuan.strip()
    expected_prefix = get_rack_prefix(kategori)

    if not rack_tujuan.startswith(expected_prefix):
        raise ValueError("Rak tujuan tidak sesuai kategori!")

    rack_number = rack_tujuan[len(expected_prefix):]

    if not rack_number.isdigit():
        raise ValueError("Format nomor rak tidak valid!")

    # 8. Generate Tracking ID unik
    resi_id = generate_tracking_id(inventory)

    if len(resi_id) != TRACKING_ID_LENGTH:
        raise ValueError("Tracking ID harus terdiri dari 5 digit!")

    # 9. Membentuk data paket
    package = {
        "resi_id": resi_id,
        "kode_barang": kode_barang,
        "nama_barang": nama_barang,
        "kategori": kategori,
        "berat_kg": berat_kg,
        "expired_date": expired_date,
        "kondisi": kondisi,
        "rak_tujuan": rack_tujuan
    }

    # 10. Menyimpan paket ke CSV
    save_new_package(package)

    #11 Memasukkan paket ke Hash Table dan inventaris
    hash_table.insert(package)
    inventory.append(package)

    return package
