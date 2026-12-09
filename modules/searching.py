"""Modul Searching Inventaris LogiRoute Engine."""

def linear_search_by_name(packages, keyword):
    """Mencari paket berdasarkan sebagian nama barang."""
    keyword = keyword.strip().lower()
    if not keyword:
        raise ValueError("Kata kunci pencarian tidak boleh kosong!")
    results = []
    for package in packages:
        nama_barang = package["nama_barang"].lower()
        if keyword in nama_barang:
            results.append(package)
    return results

def binary_search_by_resi_id(packages, target_id, validate_sorted=True):
    """Mencari paket berdasarkan Tracking ID."""
    target_id = int(target_id)
    #Validasi bahwa data sudah terurut.
    if validate_sorted:
        for i in range(len(packages) - 1):
            current_id = int(packages[i]["resi_id"])
            next_id = int(packages[i + 1]["resi_id"])
            if current_id > next_id:
                raise ValueError("Data belum terurut! Jalankan Quick Sort terlebih dahulu.")
    low = 0
    high = len(packages) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_id = int(packages[mid]["resi_id"])
        if mid_id == target_id:
            return packages[mid]
        elif mid_id < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None

if __name__ == "__main__":
    from modules.data_loader import load_dataset
    from modules.sorting import quick_sort_by_resi_id

    inventory = load_dataset()

    print("=== LINEAR SEARCH TEST ===")

    keyword = "mouse"
    results = linear_search_by_name(inventory, keyword)

    print("Kata kunci:", keyword)
    print("Jumlah hasil:", len(results))

    for package in results[:5]:
        print(
            package["resi_id"],
            "-",
            package["nama_barang"]
        )

    print("\n=== BINARY SEARCH TEST ===")

    sorted_inventory = quick_sort_by_resi_id(inventory)

    target_id = 25613

    result = binary_search_by_resi_id(
        sorted_inventory,
        target_id
    )

    if result:
        print("Paket ditemukan!")
        print(result)
    else:
        print("Paket tidak ditemukan!")

    print("\n=== UNSORTED DATA VALIDATION TEST ===")

    try:
        binary_search_by_resi_id(inventory, target_id)
        print("Data berhasil divalidasi.")
    except ValueError as error:
        print("Validasi berhasil:", error)
    print("\n=== BINARY SEARCH WITHOUT VALIDATION ===")
    result = binary_search_by_resi_id(
        sorted_inventory, 25613, validate_sorted=False
    )
    print("Paket ditemukan!" if result else "Paket tidak ditemukan.")
