"""Modul Benchmark LogiRoute Engine.
Mengukur runtime dan membandingkan kompleksitas algoritma.
"""

import time

from modules.data_loader import load_dataset
from modules.hash_table import HashTable
from modules.sorting import (bubble_sort_by_weight, selection_sort_by_expiry, quick_sort_by_resi_id)
from modules.searching import (linear_search_by_name, binary_search_by_resi_id)
from modules.graph import (build_warehouse_graph, bfs_shortest_path, dfs_traversal)

BENCHMARK_ITERATIONS = 100

def measure_runtime(function, *args, **kwargs):
    """Mengukur rata-rata runtime fungsi."""
    total_time = 0
    for _ in range(BENCHMARK_ITERATIONS):
        start_time = time.perf_counter()
        function(*args, **kwargs)
        end_time = time.perf_counter()
        total_time += end_time - start_time
    return total_time / BENCHMARK_ITERATIONS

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
    #Pastikan data benar-benar terurut sebelum benchmark.
    for i in range(len(sorted_inventory) - 1):
        if int(sorted_inventory[i]["resi_id"]) > int(sorted_inventory[i + 1]["resi_id"]):
            raise ValueError("Data Binary belum terurut!")
    print("=" * 75)
    print("LOGIROUTE ENGINE - ALGORITHM BENCHMARK")
    print("=" * 75)
    print("Jumlah data inventaris:", len(inventory))
    print("Jumlah pengulangan:", BENCHMARK_ITERATIONS)
    print("\n=== SORTING ALGORITHMS ===")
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
        "O(n log n) average, O(n^2) worst"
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
            target_id,
            validate_sorted=False
        ),
        "O(log n)"
    )
    display_result(
        "Hash Table Search",
        measure_runtime(
            hash_table.search,
            target_id
        ),
        "O(1) average, O(n) worst"
    )
    print("\n=== GRAPH ALGORITHMS ===")
    display_result(
        "BFS",
        measure_runtime(
            bfs_shortest_path, 
            warehouse_graph,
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