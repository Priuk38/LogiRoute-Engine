
import csv
from pathlib import Path
import math

# Kolom yang wajib tersedia dalam CSV
REQUIRED_COLUMNS = [
    "resi_id",
    "kode_barang",
    "nama_barang",
    "kategori",
    "berat_kg",
    "expired_date",
    "kondisi",
    "rak_tujuan"
]

# Lokasi dataset utama
DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "data_paket_gudang.csv"
)

# Lokasi dataset paket baru
NEW_PACKAGES_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "paket_baru.csv"
)


def _load_csv(file_path, inventory, used_ids):
    """Membaca dan memvalidasi satu file CSV."""

    with open(
        file_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        # Memeriksa nama kolom
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(
                f"Format kolom CSV tidak sesuai: {file_path}"
            )

        # Membaca setiap baris
        for row_number, row in enumerate(reader, start=2):

            # Mengubah tipe data
            resi_id = row["resi_id"]
            berat = float(row["berat_kg"])

            # Validasi Tracking ID
            if not resi_id.isdigit() or len(resi_id) != 5:
                raise ValueError(
                    f"Tracking ID tidak valid pada baris "
                    f"{row_number} di {file_path.name}"
                )

            # Validasi Tracking ID duplikat lintas CSV
            if resi_id in used_ids:
                raise ValueError(
                    f"Tracking ID duplikat pada baris "
                    f"{row_number}: {resi_id}"
                )

            # Validasi berat
            if not math.isfinite(berat) or berat <= 0:
                raise ValueError(
                    f"Berat tidak valid pada baris "
                    f"{row_number} di {file_path.name}"
                )

            used_ids.add(resi_id)

            # Membentuk dictionary paket
            paket = {
                "resi_id": resi_id,
                "kode_barang": row["kode_barang"],
                "nama_barang": row["nama_barang"],
                "kategori": row["kategori"],
                "berat_kg": berat,
                "expired_date": row["expired_date"],
                "kondisi": row["kondisi"],
                "rak_tujuan": row["rak_tujuan"]
            }

            inventory.append(paket)


def load_dataset(file_path=DATASET_PATH):
    """Memuat dataset utama dan paket baru."""

    inventory = []
    used_ids = set()

    # Selalu membaca file yang diminta
    _load_csv(file_path, inventory, used_ids)

    # Jika menggunakan dataset utama,
    # muat juga dataset paket baru jika tersedia.
    if Path(file_path).resolve() == DATASET_PATH.resolve():

        if NEW_PACKAGES_PATH.exists():
            _load_csv(
                NEW_PACKAGES_PATH,
                inventory,
                used_ids
            )

    return inventory


# Pengujian mandiri
if __name__ == "__main__":
    data = load_dataset()

    total_baik = sum(
        1 for paket in data
        if paket["kondisi"] == "Baik"
    )

    total_rusak = sum(
        1 for paket in data
        if paket["kondisi"] == "Rusak"
    )

    print("=== Data Loader ===")
    print(f"Total paket  : {len(data)}")
    print(f"Paket Baik   : {total_baik}")
    print(f"Paket Rusak  : {total_rusak}")

    print("\n=== DUPLICATE TRACKING ID TEST ===")

    try:
        import tempfile

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            suffix=".csv",
            delete=False
        ) as temp_file:

            writer = csv.writer(temp_file)
            writer.writerow(REQUIRED_COLUMNS)

            writer.writerow([
                "12345", "PKG-01", "Barang A", "Elektronik",
                "0.5", "2027-01-01", "Baik", "R-101"
            ])

            writer.writerow([
                "12345", "PKG-02", "Barang B", "Fashion",
                "0.8", "2027-02-01", "Baik", "R-201"
            ])

            temp_path = Path(temp_file.name)

        try:
            load_dataset(temp_path)

        except ValueError as error:
            print(f"Validasi berhasil: {error}")

        finally:
            temp_path.unlink(missing_ok=True)

    except Exception as error:
        print(f"Terjadi kesalahan pengujian: {error}")
