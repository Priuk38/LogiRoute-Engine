import csv
from pathlib import Path
import math

#Kolom yang wajib tersedia dalaam CSV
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

#Lokasi dataset
DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "data_paket_gudang.csv"
)

def load_dataset(file_path=DATASET_PATH):
    """Membaca dataset CSV dan mengembalikannya sebagai List of dictionary."""
    inventory = []
    used_ids = set()

    #Membuka file CSV
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        #Memeriksa nama kolom
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError("Format kolom CSV tidak sesuai!")

        #Membaca setiap baris
        for row_number, row in enumerate(reader, start=2):

            #Mengubah tipe data
            resi_id = row["resi_id"]
            berat = float(row["berat_kg"])

            #Validasi Tracking ID
            if not resi_id.isdigit() or len(str(resi_id)) != 5:
                raise ValueError(
                    f"Tracking ID tidak valid pada baris {row_number}"
                )

            #Validasi Tracking ID duplikat
            if resi_id in used_ids:
                raise ValueError(
                    f"Tracking ID duplikat pada baris {row_number}: {resi_id}"
                )

            #Validasi Berat
            if not math.isfinite(berat) or berat <= 0:
                raise ValueError(
                    f"Berat tidak valid pada baris {row_number}"
                )

            used_ids.add(resi_id)

            #Membentuk Dictionary paket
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

    return inventory

#Pengujian mandiri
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