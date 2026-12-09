
"""
Modul Sorting Inventaris LogiRoute Engine.
"""


def bubble_sort_by_weight(packages):
    """Mengurutkan paket berdasarkan berat menggunakan Bubble Sort."""

    sorted_packages = packages.copy()
    n = len(sorted_packages)

    for i in range(n - 1):
        for j in range(n - i - 1):

            if float(sorted_packages[j]["berat_kg"]) > float(
                sorted_packages[j + 1]["berat_kg"]
            ):
                sorted_packages[j], sorted_packages[j + 1] = (
                    sorted_packages[j + 1],
                    sorted_packages[j]
                )

    return sorted_packages


def selection_sort_by_expiry(packages):
    """Mengurutkan paket berdasarkan tanggal kedaluwarsa."""

    sorted_packages = packages.copy()
    n = len(sorted_packages)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):

            if (
                sorted_packages[j]["expired_date"]
                < sorted_packages[min_index]["expired_date"]
            ):
                min_index = j

        # Memindahkan paket dengan tanggal paling awal
        sorted_packages[i], sorted_packages[min_index] = (
            sorted_packages[min_index],
            sorted_packages[i]
        )

    return sorted_packages


def _partition(packages, low, high):
    """Membagi data berdasarkan pivot untuk Quick Sort."""

    pivot = int(packages[high]["resi_id"])
    i = low - 1

    for j in range(low, high):

        if int(packages[j]["resi_id"]) <= pivot:
            i += 1

            packages[i], packages[j] = (
                packages[j],
                packages[i]
            )

    packages[i + 1], packages[high] = (
        packages[high],
        packages[i + 1]
    )

    return i + 1


def _quick_sort(packages, low, high):
    """Proses rekursif Quick Sort."""

    if low < high:
        pivot_index = _partition(packages, low, high)

        _quick_sort(packages, low, pivot_index - 1)
        _quick_sort(packages, pivot_index + 1, high)


def quick_sort_by_resi_id(packages):
    """Mengurutkan paket berdasarkan Tracking ID."""

    sorted_packages = packages.copy()

    if sorted_packages:
        _quick_sort(
            sorted_packages,
            0,
            len(sorted_packages) - 1
        )

    return sorted_packages


if __name__ == "__main__":
    from modules.data_loader import load_dataset

    inventory = load_dataset()

    print("=== SORTING TEST ===")

    # Bubble Sort
    result_weight = bubble_sort_by_weight(inventory)

    print("\n=== BUBBLE SORT: BERAT ===")

    for package in result_weight[:5]:
        print(
            package["resi_id"],
            "-",
            package["berat_kg"],
            "kg"
        )

    # Selection Sort
    result_expiry = selection_sort_by_expiry(inventory)

    print("\n=== SELECTION SORT: EXPIRED DATE ===")

    for package in result_expiry[:5]:
        print(
            package["resi_id"],
            "-",
            package["expired_date"]
        )

    # Quick Sort
    result_resi = quick_sort_by_resi_id(inventory)

    print("\n=== QUICK SORT: TRACKING ID ===")

    for package in result_resi[:5]:
        print(
            package["resi_id"],
            "-",
            package["nama_barang"]
        )
