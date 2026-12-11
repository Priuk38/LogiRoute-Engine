"""
Modul Graph LogiRoute Engine.
Menggunakan Adjacency List, BFS, dan DFS.
"""

from collections import deque
from config import WAREHOUSE_NODES

def build_warehouse_graph():
    """Membuat graf gudang menggunakan Adjacency List."""
    graph = {
        "A": ["B", "C"],
        "B": ["A", "C", "D", "E"],
        "C": ["A", "B", "D"],
        "D": ["B", "C", "F"],
        "E": ["B", "F"],
        "F": ["D", "E", "G"],
        "G": ["F"]
    }
    return graph

def bfs_shortest_path(graph, start, destination):
    """Mencari jalur terpendek menggunakan BFS."""
    if start not in graph or destination not in graph:
        raise ValueError("Node awal atau tujuan tidak ditemukan!")
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        current_node = path[-1]
        if current_node == destination:
            return path
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)
    return None

def dfs_traversal(graph, start):
    """Menelusuri area gudang menggunakan DFS."""
    if start not in graph:
        raise ValueError("Node awal tidak ditemukan!")
    visited = set()
    traversal_order = []
    def visit(node):
        visited.add(node)
        traversal_order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visit(neighbor)
    visit(start)
    return traversal_order

def display_path(path):
    """Menampilkan jalur beserta nama gudang."""
    if path is None:
        print("Tidak ditemukan jalur menuju tujuan!")
        return
    print("Jalur:", "->".join(path))
    print("Detail perjalanan:")
    for node in path:
        print("-", node, ":", WAREHOUSE_NODES[node])
    print("Total perpindahan:", len(path) - 1, "hop")

if __name__ == "__main__":

    warehouse_graph = build_warehouse_graph()

    print("=== ADJACENCY LIST ===")

    for node, neighbors in warehouse_graph.items():
        print(node, "->", neighbors)

    print("\n=== BFS: JALUR TERPENDEK ===")

    start_node = "A"
    destination_node = "G"

    shortest_path = bfs_shortest_path(
        warehouse_graph,
        start_node,
        destination_node
    )

    display_path(shortest_path)

    print("\n=== DFS: PATROLI GUDANG ===")

    patrol_route = dfs_traversal(
        warehouse_graph,
        "A"
    )

    for node in patrol_route:
        print("-", node, ":", WAREHOUSE_NODES[node])

    print("\nUrutan patroli:", " -> ".join(patrol_route))
    print("Total area dikunjungi:", len(patrol_route))

    print("\n=== NODE VALIDATION TEST ===")

    try:
        bfs_shortest_path(warehouse_graph, "A", "Z")
        print("ERROR: Node tidak dikenal!")
    except ValueError as error:
        print("Validasi berhasil:", error)

        print("\n=== DISCONNECTED GRAPH TEST ===")

    disconnected_graph = {
        "A": ["B"],
        "B": ["A"],
        "C": []
    }

    result = bfs_shortest_path(
        disconnected_graph,
        "A",
        "C"
    )

    if result is None:
        print("Disconnected Path: PASS")
    else:
        print("Disconnected Path: FAIL")