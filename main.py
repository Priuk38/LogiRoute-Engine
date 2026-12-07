"""Main Program LogiRoute Engine."""

from config import APP_NAME, APP_VERSION
from modules.data_loader import load_dataset
from modules.intake import register_package

def display_menu():
    print("\n" + "=" * 55)
    print("                 MENU UTAMA")
    print("=" * 55)
    print("1. Registrasi Paket Baru")
    print("2. Tampilkan Status Custom Hash Table")
    print("3. Menu Sorting Inventaris")
    print("4. Menu Pencarian Paket")
    print("5. Navigasi Jalur Terpendek AGV - BFS")
    print("6. Tur Patroli Inspeksi Lorong - DFS")
    print("7. Jalankan Uji Kinerja Empiris Runtime")
    print("8. Muat Data Sampel CSV / Reset Data")
    print("0. Keluar dari Sistem")
    print("=" * 55)

def package_registration(inventory):
    print("\n=== REGISTRASI PAKET BARU ===")
    data = {
        "kode_barang": input("Kode barang         : "),
        "nama_barang": input("Nama barang         : "),
        "kategori": input("Kategori            : "),
        "berat_kg": input("Berat (kg)          : "),
        "expired_date": input("Expired date        : "),
        "kondisi": input("Kondisi (Baik/Rusak): ")
    }

    #Sementara memasukkan rak secara manual.
    #Nantinya akan dihubungkan dengan rack_mapping.py.
    rack_tujuan = input("Rak tujuan          : ")
    try:
        package = register_package(
            data, 
            inventory, 
            rack_tujuan
        )

        print("\nRegistrasi berhasil!")
        print("=== LABEL RESI===")
        print("Tracking ID :", package["resi_id"])
        print("Nama Barang :", package["nama_barang"])
        print("Kategori    :", package["kategori"])
        print("Berat       :", package["berat_kg"], "kg")
        print("Rak Tujuan  :", package["rak_tujuan"])

    except (ValueError, KeyError) as error:
        print("\nRegistrasi Gagal:", error)

def main():
    print("=" * 55)
    print(f"{APP_NAME} - SMARTLOGISTICS HUB v{APP_VERSION}")
    print("=" * 55)

    try:
        inventory = load_dataset()
        print(f"Berhasil memuat {len(inventory)} paket dari CSV.")
    except (FileNotFoundError, ValueError) as error:
        print("Gagal memuat dataset:", error)
        return

    while True:
        display_menu()
        choice = input("Pilih Menu [0-8]: ").strip()
        if choice == "1":
            package_registration(inventory)
        elif choice == "2":
            print("\nCustom Hash Table belum diintegrasikan.")
        elif choice == "3":
            print("\nModul Sorting belum diintegrasikan.")
        elif choice == "4":
            print("\nModul Searching belum diintegrasikan.")
        elif choice == "5":
            print("\nModul BFS belum diintegrasikan.")
        elif choice == "6":
            print("\n Modul DFS belum diintegrasikan.")
        elif choice == "7":
            print("Modul Benchmark belum diintegrasikan.")
        elif choice == "8":
            try:
                inventory = load_dataset()
                print(
                    "\nData berhasil dimuat ulang. "
                    f"Total paket: {len(inventory)}"
                )
            except(FileNotFoundError, ValueError) as error:
                print("Gagal memuat ulang dataset:", error)
        elif choice == "0":
            print("\nTerima kasih telah menggunakan LogiRoute Engine!")
            break
        else:
            print("\nPilihan tidak valid. Silahkan pilih menu 0-8.")

if __name__ == "__main__":
    main()
