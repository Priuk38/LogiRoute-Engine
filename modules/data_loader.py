"""Load the official warehouse inventory CSV into Python dictionaries."""

import csv
from pathlib import Path


REQUIRED_COLUMNS = [
    "resi_id",
    "kode_barang",
    "nama_barang",
    "kategori",
    "berat_kg",
    "expired_date",
    "kondisi",
    "rak_tujuan",
]

DEFAULT_DATASET = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "data_paket_gudang.csv"
)


def load_dataset(file_path=DEFAULT_DATASET):
    """Read the official CSV and return a list of package dictionaries.

    The source values for expired_date, kondisi, and rak_tujuan are preserved.
    In particular, damaged packages assigned to RETUR remain in the inventory.
    """
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {path}")

    packages = []
    seen_tracking_ids = set()

    with path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(
                "Header CSV tidak sesuai. "
                f"Header yang diharapkan: {REQUIRED_COLUMNS}; "
                f"header yang ditemukan: {reader.fieldnames}"
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                tracking_id = int(row["resi_id"])
                weight = float(row["berat_kg"])
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"Nilai resi_id atau berat_kg tidak valid "
                    f"pada baris {row_number}."
                ) from error

            if len(str(tracking_id)) != 5:
                raise ValueError(
                    f"Tracking ID harus terdiri dari 5 digit "
                    f"(baris {row_number})."
                )

            if tracking_id in seen_tracking_ids:
                raise ValueError(
                    f"Tracking ID duplikat: {tracking_id} "
                    f"(baris {row_number})."
                )

            if weight <= 0:
                raise ValueError(
                    f"Berat paket harus lebih dari 0 "
                    f"(baris {row_number})."
                )

            seen_tracking_ids.add(tracking_id)

            package = {
                "resi_id": tracking_id,
                "kode_barang": row["kode_barang"],
                "nama_barang": row["nama_barang"],
                "kategori": row["kategori"],
                "berat_kg": weight,
                "expired_date": row["expired_date"],
                "kondisi": row["kondisi"],
                "rak_tujuan": row["rak_tujuan"],
            }

            packages.append(package)

    return packages


if __name__ == "__main__":
    inventory = load_dataset()
    damaged_count = sum(
        1 for package in inventory if package["kondisi"] == "Rusak"
    )

    print(f"Total paket berhasil dimuat: {len(inventory)}")
    print(f"Paket kondisi Baik: {len(inventory) - damaged_count}")
    print(f"Paket kondisi Rusak: {damaged_count}")
