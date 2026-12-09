
"""Main Program LogiRoute Engine."""

from config import APP_NAME, APP_VERSION

from modules.data_loader import load_dataset
from modules.intake import register_package
from modules.hash_table import HashTable

from modules.sorting import (
    bubble_sort_by_weight,
    selection_sort_by_expiry,
    quick_sort_by_resi_id
)

from modules.searching import (
    linear_search_by_name,
    binary_search_by_resi_id
)

from modules.graph import (
    build_warehouse_graph,
    bfs_shortest_path,
    dfs_traversal,
    display_path
)

from modules.rack_mapping import get_node_for_rack
from modules.benchmark import run_benchmark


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


def package_registration(inventory, hash_table):
    print("\n=== REGISTRASI PAKET BARU ===")

    data = {
        "kode_barang": input("Kode barang         : "),
        "nama_barang": input("Nama barang         : "),
        "kategori": input("Kategori            : "),
        "berat_kg": input("Berat (kg)          : "),
        "expired_date": input("Expired date        : "),
        "kondisi": input("Kondisi (Baik/Rusak): ")
    }

    rack_tujuan = input("Rak tujuan          : ")

    try:
        package = register_package(
            data,
            inventory,
            rack_tujuan,
            hash_table
        )

        print("\nRegistrasi berhasil!")
        print("=== LABEL RESI ===")
        print("Tracking ID :", package["resi_id"])
        print("Nama Barang :", package["nama_barang"])
        print("Kategori    :", package["kategori"])
        print("Berat       :", package["berat_kg"], "kg")
        print("Rak Tujuan  :", package["rak_tujuan"])

    except (ValueError, KeyError) as error:
        print("\nRegistrasi Gagal:", error)


def show_hash_table(hash_table):
    print("\n=== STATUS CUSTOM HASH TABLE ===")
    hash_table.display_table()

    total_data = sum(
        len(chain) for chain in hash_table.table
    )

    print("\nTotal data:", total_data)


def sorting_menu(inventory):
    print("\n=== MENU SORTING INVENTARIS ===")
    print("1. Bubble Sort - Berat Paket")
    print("2. Selection Sort - Expired Date")
    print("3. Quick Sort - Tracking ID")

    choice = input("Pilih metode sorting [1-3]: ").strip()

    if choice == "1":
        result = bubble_sort_by_weight(inventory)
        title = "BUBBLE SORT - BERAT PAKET"

    elif choice == "2":
        result = selection_sort_by_expiry(inventory)
        title = "SELECTION SORT - EXPIRED DATE"

    elif choice == "3":
        result = quick_sort_by_resi_id(inventory)
        title = "QUICK SORT - TRACKING ID"

    else:
        print("Pilihan sorting tidak valid!")
        return

    print("\n===", title, "===")
    print("Total paket:", len(result))

    for package in result[:10]:
        print(
            package["resi_id"],
            "-",
            package["nama_barang"],
            "|",
            package["berat_kg"],
            "kg |",
            package["expired_date"]
        )

    print("\nMenampilkan 10 paket pertama.")


def searching_menu(inventory):
    print("\n=== MENU PENCARIAN PAKET ===")
    print("1. Linear Search - Nama Barang")
    print("2. Binary Search - Tracking ID")

    choice = input("Pilih metode pencarian [1-2]: ").strip()

    if choice == "1":
        keyword = input("Masukkan nama/kata kunci barang: ")

        try:
            results = linear_search_by_name(
                inventory,
                keyword
            )

            print("\nJumlah hasil ditemukan:", len(results))

            for package in results:
                print(
                    package["resi_id"],
                    "-",
                    package["nama_barang"],
                    "| Rak:",
                    package["rak_tujuan"]
                )

            if not results:
                print("Paket tidak ditemukan!")

        except ValueError as error:
            print("Pencarian gagal:", error)

    elif choice == "2":
        target_id = input("Masukkan Tracking ID: ")

        try:
            sorted_inventory = quick_sort_by_resi_id(
                inventory
            )

            result = binary_search_by_resi_id(
                sorted_inventory,
                target_id
            )

            if result:
                print("\nPaket ditemukan!")
                print(result)
            else:
                print("\nPaket tidak ditemukan!")

        except ValueError as error:
            print("Pencarian gagal:", error)

    else:
        print("Pilihan pencarian tidak valid!")


def agv_navigation(hash_table):
    print("\n=== NAVIGASI JALUR AGV - BFS ===")

    target_id = input("Masukkan Tracking ID paket: ")

    try:
        package = hash_table.search(target_id)

        if package is None:
            print("Paket tidak ditemukan!")
            return

        destination = get_node_for_rack(
            package["rak_tujuan"]
        )

        graph = build_warehouse_graph()

        path = bfs_shortest_path(
            graph,
            "A",
            destination
        )

        print("\nPaket:", package["nama_barang"])
        print("Tracking ID:", package["resi_id"])
        print("Rak tujuan:", package["rak_tujuan"])

        print("\n=== HASIL NAVIGASI ===")
        display_path(path)

    except ValueError as error:
        print("Navigasi gagal:", error)


def warehouse_patrol():
    print("\n=== TUR PATROLI GUDANG - DFS ===")

    graph = build_warehouse_graph()

    patrol_route = dfs_traversal(
        graph,
        "A"
    )

    print("Urutan patroli:")

    for node in patrol_route:
        from config import WAREHOUSE_NODES

        print(
            node,
            "-",
            WAREHOUSE_NODES[node]
        )

    print("\nTotal area dikunjungi:", len(patrol_route))


def reset_inventory():
    """Memuat ulang dataset dan membangun Hash Table baru."""

    new_inventory = load_dataset()
    new_hash_table = HashTable()

    for package in new_inventory:
        new_hash_table.insert(package)

    return new_inventory, new_hash_table


def main():
    print("=" * 55)
    print(f"{APP_NAME} - SMARTLOGISTICS HUB v{APP_VERSION}")
    print("=" * 55)

    try:
        inventory, hash_table = reset_inventory()

        print(
            f"Berhasil memuat {len(inventory)} paket dari CSV."
        )
        print("Data berhasil dimasukkan ke Custom Hash Table.")

    except (FileNotFoundError, ValueError) as error:
        print("Gagal memuat dataset:", error)
        return

    while True:
        display_menu()

        choice = input("Pilih Menu [0-8]: ").strip()

        if choice == "1":
            package_registration(inventory, hash_table)

        elif choice == "2":
            show_hash_table(hash_table)

        elif choice == "3":
            sorting_menu(inventory)

        elif choice == "4":
            searching_menu(inventory)

        elif choice == "5":
            agv_navigation(hash_table)

        elif choice == "6":
            warehouse_patrol()

        elif choice == "7":
            run_benchmark()

        elif choice == "8":
            try:
                inventory, hash_table = reset_inventory()

                print("\nData berhasil di-reset!")
                print("Total inventaris:", len(inventory))
                print(
                    "Total Hash Table:",
                    sum(
                        len(chain)
                        for chain in hash_table.table
                    )
                )

            except (FileNotFoundError, ValueError) as error:
                print("Gagal memuat ulang dataset:", error)

        elif choice == "0":
            print("\nTerima kasih telah menggunakan LogiRoute Engine!")
            break

        else:
            print(
                "\nPilihan tidak valid. "
                "Silakan pilih menu 0-8."
            )


if __name__ == "__main__":
    main()
