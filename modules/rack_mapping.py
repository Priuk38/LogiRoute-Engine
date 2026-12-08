"""
Modul pemetaan rak gudang LogiRoute Engine
"""

from config import CATEGORY_RACK_PREFIX, RACK_NODE_MAPPING

def get_rack_prefix(kategori):
    """Mengambil prefix rak berdasarkan kategori barang."""
    if kategori not in CATEGORY_RACK_PREFIX:
        raise ValueError("Kategori barang tidak valid!")
    return CATEGORY_RACK_PREFIX[kategori]

def get_node_for_rack(rak_tujuan):
    """Menentukan node graf berdasarkan lokasi rak."""
    #Rak khusus untuk paket retur
    if rak_tujuan == "RETUR":
        return RACK_NODE_MAPPING["RETUR"]
    #Validasi format rak, contoh: R-103
    if not rak_tujuan.startswith("R-"):
        raise ValueError("Format rak tidak valid!")
    prefix = rak_tujuan[:3]
    nomor_rak = rak_tujuan[3:]
    if prefix not in RACK_NODE_MAPPING:
        raise ValueError("Prefix rak tidak dikenal!")
    if not nomor_rak.isdigit():
        raise ValueError("Nomor rak tidak valid!")
    return RACK_NODE_MAPPING[prefix]

if __name__ == "__main__":
    print("=== RACK MAPPING TEST ===")
    kategori = "Elektronik"
    prefix = get_rack_prefix(kategori)
    print(f"Kategori {kategori} -> Prefix {prefix}")
    rak = "R-103"
    node = get_node_for_rack(rak)
    print(f"Rak {rak} -> Node {node}")
    rak_retur = "RETUR"
    node_retur = get_node_for_rack(rak_retur)
    print(f"Rak {rak_retur} -> Node {node_retur}")