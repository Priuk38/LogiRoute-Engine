"""Modul Benchmark LogiRoute Engine.
Mengukur runtime dan membandingkan kompleksitas algoritma.
"""

import time

from modules.data_loader import load_dataset
from modules.hash_table import HashTable
from modules.sorting import (bubble_sort_by_weight, selection_sort_by_expiry, quick_sort_by_resi_id)
from modules.searching import (linear_search_by_name, binary_search_by_resi_id)
from modules.graph import (build_warehouse_graph, bfs_shortest_path, dfs_traversal)

def measure_runtime(function, *args):
    """Mengukur waktu eksekusi sebuah fungsi."""
    start_time = time.perf_counter()
    function(*args)
    end_time = time.perf_counter()
    return end_time - start_time

def display_result(name, runtime, complexity):
    """Menampilkan hasil pengukuran runtime."""
    print(f"{name:<25} | {runtime:.8f} detik | {complexity}")

def  run_benchmark():
    """Menjalankan pengujian runtime seluruh algoritma."""
    inventory = load_dataset()
    sorted_inventory = quick_sort_by_resi_id(inventory)
    hash_table = HashTable()
    for package in inventory:
        hash_table.insert(package)
    warehouse_graph = build_warehouse_graph()
    target_id = inventory[0]["resi_id"]
    print("=" * 75)
    print("LOGIROUTE ENGINE - ALGORITHM BENCHMARK")
    print("=" * 75)
    print("Jumlah data inventaris:", len(inventory))
    print("\n=== SORTING ALGHORITHMS ===")
    display_result(
        "Bubble Sort",
        measure_runtime(bubble_sort_by_weight, inventory),
        "O(n^2)"
    )
    display_result(
        "Selection Sort",
        measure_runtime(selection_sort_by_expiry, inventory),
        "O(n^2)"
    )
    display_result(
        "Quick Sort",
        measure_runtime(quick_sort_by_resi_id, inventory),
        "O(n log n) average"
    )
    print("\n=== SEARCHING ALGORITHMS ===")
    display_result(
        "Linear Search",
        measure_runtime(
            linear_search_by_name,
            inventory,
            "mouse"
        ),
        "O(n)"
    )
    display_result(
        "Binary Search",
        measure_runtime(
            binary_search_by_resi_id,
            sorted_inventory,
            target_id
        ),
        "O(log n)"
    )
    display_result(
        "Hash Table Search",
        measure_runtime(
            hash_table.search,
            target_id
        ),
        "O(1) average"
    )
    print("\n=== GRAPH ALGORITHMS ===")
    display_result(
        "BFS",
        measure_runtime(
            bfs_shortest_path, warehouse_graph,
            "A",
            "G"
        ),
        "O(V + E)"
    )
    display_result(
        "DFS",
        measure_runtime(
            dfs_traversal,
            warehouse_graph,
            "A"
        ),
        "O(V + E)"
    )
    print("\n" + "=" * 75)
    print("BENCHMARK SELESAI")
    print("=" * 75)

if __name__ == "__main__":
    run_benchmark()