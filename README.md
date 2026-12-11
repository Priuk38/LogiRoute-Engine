# LogiRoute Engine — SmartLogistics Hub

**Warehouse Inventory Management and AGV Routing System using Python**

LogiRoute Engine is a command-line warehouse management simulation developed as a final project for the Algorithm and Programming course.

The system simulates package registration, inventory management, package searching, sorting, and Automated Guided Vehicle (AGV) navigation using fundamental data structures and algorithms implemented in Python.

## 1. Key Features

- **Package Intake:** Register new packages with input validation and automatic five-digit Tracking ID generation.
- **Inventory Management:** Load and manage warehouse inventory from an official CSV dataset.
- **Custom Hash Table:** Store and search package records using a custom Hash Table with Separate Chaining.
- **Sorting Algorithms:** Organize inventory using Bubble Sort, Selection Sort, and Quick Sort.
- **Searching Algorithms:** Find packages using Linear Search and Binary Search.
- **Warehouse Navigation:** Find the shortest route using Breadth-First Search (BFS).
- **Warehouse Patrol:** Traverse warehouse locations using Depth-First Search (DFS).
- **Performance Benchmarking:** Measure algorithm runtime and compare theoretical time complexity using Big-O notation.

## 2. Dataset Information

The project uses an official warehouse package dataset provided for the course.

**Dataset file:**

`data/data_paket_gudang.csv`

The CSV contains the following attributes:

| Attribute | Data Type | Description |
|---|---|---|
| `resi_id` | String (5 numeric digits) | Package Tracking ID |
| `kode_barang` | String | Product Code |
| `nama_barang` | String | Product Name |
| `kategori` | String | Product Category |
| `berat_kg` | Float | Package Weight |
| `expired_date` | String | Expiration Date |
| `kondisi` | String | Package Condition |
| `rak_tujuan` | String | Destination Rack |

The original dataset contains 100 package records:

- 92 packages in good condition (`Baik`).
- 8 damaged packages (`Rusak`).

**Dataset Handling Rules:**

- All original CSV records are loaded without modifying their contents.
- Damaged packages in the initial dataset remain in the inventory with `RETUR` as their destination.
- Newly registered damaged packages are rejected by the Intake module.

## 3. Data Structures and Algorithms

### A. Custom Hash Table

The system implements a custom Hash Table using:

- Collision Resolution: Separate Chaining.
- Table Size: 11.
- Hash Function: Polynomial Rolling Hash.
- Hash Multiplier: 31.
- Key: Package Tracking ID (`resi_id`).

The Hash Table uses a custom list-of-lists structure to store package records.

### B. Sorting Algorithms

| Algorithm | Sorting Criteria | Average Time Complexity |
|---|---|---|
| Bubble Sort | Package Weight (`berat_kg`) | O(n²) |
| Selection Sort | Expiration Date (`expired_date`) | O(n²) |
| Quick Sort | Tracking ID (`resi_id`) | O(n log n) |

Quick Sort uses the last element as its pivot. Its worst-case time complexity is O(n²).

### C. Searching Algorithms

| Algorithm | Search Criteria | Time Complexity |
|---|---|---|
| Linear Search | Package Name (partial keyword supported) | Best: O(1), Average/Worst: O(n) |
| Binary Search | Tracking ID | Best: O(1), Average/Worst: O(log n) |

Binary Search requires sorted data. The application uses Quick Sort to sort the inventory by Tracking ID before performing the search.

**Note:** The time required for Quick Sort is separate from the Binary Search runtime. Therefore, the overall process of sorting and searching takes additional time compared to the Binary Search algorithm alone.

### D. Graph Algorithms

The warehouse layout is represented using an **Adjacency List**.

- **BFS:** Finds the shortest path based on the number of edges (hops).
- **DFS:** Traverses connected warehouse locations for inspection.

**Warehouse Nodes:**

| Node | Warehouse Location |
|---|---|
| A | Dock Penerimaan |
| B | Zona Sortir Cepat |
| C | Rak Aisle 1 |
| D | Rak Aisle 2 |
| E | Zona Cold Storage |
| F | Area Pengepakan |
| G | Dock Pengiriman |

**Rack-to-Node Mapping:**

| Rack Prefix | Destination Node |
|---|---|
| R-1 | C |
| R-2 | D |
| R-3 | E |
| RETUR | B |

Implementation Note: BFS stores complete paths in its queue to reconstruct the shortest route. This introduces additional path-copying overhead compared to the standard predecessor-based BFS implementation.

### E. Performance Benchmarking

The Benchmark module measures the average execution time of eight algorithms using Python's `time.perf_counter()`.

Each algorithm is executed 100 times.

The measured algorithms include:

1. Bubble Sort
2. Selection Sort
3. Quick Sort
4. Linear Search
5. Binary Search
6. Hash Table Search
7. BFS
8. DFS

The results are displayed in seconds alongside their theoretical time complexity.

**Benchmark Notes:**
- Binary Search is measured using an already sorted inventory. The sorting process is excluded from its runtime measurement to evaluate the search algorithm independently.
- Hash Table Search has an expected average complexity of O(1), while its worst-case complexity is O(n). Actual performance depends on the distribution of entries across the hash table's chains.

## 4. Project Structure

```text
LogiRoute-Engine/
│
├── data/
│   └── data_paket_gudang.csv
│
├── modules/
│   ├── data_loader.py
│   ├── intake.py
│   ├── hash_table.py
│   ├── rack_mapping.py
│   ├── sorting.py
│   ├── searching.py
│   ├── graph.py
│   └── benchmark.py
│
├── config.py
├── main.py
├── README.md
└── .gitignore
```

### Module Descriptions

| File | Responsibility |
|---|---|
| `main.py` | Main application and CLI menu integration |
| `config.py` | Application configuration and warehouse constants |
| `data_loader.py` | CSV loading and dataset validation |
| `intake.py` | Package registration and input validation |
| `hash_table.py` | Custom Hash Table implementation |
| `rack_mapping.py` | Category-to-rack prefix and rack-to-node mapping |
| `sorting.py` | Sorting algorithm implementations |
| `searching.py` | Searching algorithm implementations |
| `graph.py` | Warehouse graph, BFS, and DFS |
| `benchmark.py` | Runtime measurement and complexity analysis |

## 5. Requirements

- Python 3.8 or newer.
- Git (optional, for repository collaboration).

The application uses Python's standard library and does not require additional third-party packages.

## 6. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Priuk38/LogiRoute-Engine.git
```

Navigate into the project directory:

```bash
cd LogiRoute-Engine
```

Ensure the official dataset is available at:

```text
data/data_paket_gudang.csv
```

## 7. How to Run

Run the application from the project root directory:

```bash
python main.py
```

The application loads the CSV dataset and initializes the Custom Hash Table automatically.

## 8. Main Menu Guide

The application provides the following menu options:

| Menu | Feature | Description |
|---|---|---|
| 1 | Registrasi Paket Baru | Register a new package and generate its Tracking ID |
| 2 | Tampilkan Status Custom Hash Table | Display Hash Table contents |
| 3 | Menu Sorting Inventaris | Sort packages using the available sorting algorithms |
| 4 | Menu Pencarian Paket | Search packages by name or Tracking ID |
| 5 | Navigasi Jalur Terpendek AGV - BFS | Find the shortest route to a package destination |
| 6 | Tur Patroli Inspeksi Lorong - DFS | Traverse warehouse locations |
| 7 | Jalankan Uji Kinerja Empiris Runtime | Run algorithm performance benchmarks |
| 8 | Muat Data Sampel CSV / Reset Data | Reload the original CSV dataset |
| 0 | Keluar dari Sistem | Exit the application |

## 9. Time Complexity Summary

| Algorithm | Best Case | Average Case | Worst Case |
|---|---|---|---|
| Bubble Sort | O(n²) | O(n²) | O(n²) |
| Selection Sort | O(n²) | O(n²) | O(n²) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) |
| Linear Search | O(1) | O(n) | O(n) |
| Binary Search | O(1) | O(log n) | O(log n) |
| Custom Hash Table Search | O(1)* | O(1)* | O(n) |
| BFS | O(V + E) | O(V + E) | O(V + E) |
| DFS | O(V + E) | O(V + E) | O(V + E) |

*Expected Hash Table performance assumes a suitable hash distribution. Worst-case performance occurs when many entries collide into the same chain.*

**Variables:**

- `n` = Number of package records.
- `V` = Number of graph vertices (warehouse nodes).
- `E` = Number of graph edges.

**Implementation Notes:**

- Bubble Sort uses nested loops without early termination, resulting in O(n²) complexity even in the best case.
- Binary Search operates on sorted data. The application performs Quick Sort before searching, but the sorting runtime is measured separately in the Benchmark module.
- Hash Table Search has an expected O(1) complexity, but actual performance depends on the number of collisions and chain lengths.

## 10. Team Collaboration

The project uses Git and GitHub for version control and team collaboration.

**Branch conventions:**

- `main`: Stable project version.
- `dev`: Integration branch for completed features.
- `feature/*`: Individual feature development branches.

Feature contributions are integrated through Pull Requests into the `dev` branch before being merged into `main`.

## 11. Project Objective

This project demonstrates the practical application of fundamental data structures and algorithms in a simulated warehouse management environment.

Through inventory management, package searching, sorting, graph traversal, and performance benchmarking, LogiRoute Engine aims to connect theoretical algorithm concepts with a practical software implementation.

---

**LogiRoute Engine — SmartLogistics Hub**

*Final Project — Algorithm and Programming Course*