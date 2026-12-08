"""
Modul Custom Hash Table LogiRoute Engine.
Menggunakan metode Separate Chaining.
"""
from config import HASH_TABLE_SIZE
from modules.data_loader import load_dataset

class HashTable:
    def __init__(self, size=HASH_TABLE_SIZE):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        """Mengubah Tracking ID menjadi indeks tabel."""
        key = str(key)
        hash_value = 0
        for character in key:
            hash_value = (
                hash_value * 31 + ord(character)
            )
        return hash_value % self.size

    def insert(self, package):
        """Memasukkan paket ke dalam Hash Tables."""
        key = int(package["resi_id"])
        index = self.hash_function(key)

        #Periksa apakah ID sudah terdaftar
        for existing_package in self.table[index]:
            if int(existing_package["resi_id"]) == key:
                raise ValueError("Tracking ID sudah terdaftar!")

        #Masukkan paket ke dalam rantai
        self.table[index].append(package)
        
        return index

    def search(self,key):
        """Mencari paket berdasarkan Tracking ID."""
        key = int(key)
        index = self.hash_function(key)
        #Periksa setiap paket pada indeks terkait
        for package in self.table[index]:
            if int(package["resi_id"]) == key:
                return package
        return None

    def delete(self,key):
        """Menghapus paket berdasarkan Tracking ID."""
        index = self.hash_function(key)
        for i, package in enumerate(self.table[index]):
            if int(package["resi_id"]) == int(key):
                deleted_package = self.table[index].pop(i)
                return deleted_package
        return None

    def display_table(self):
        """Menampilkan seluruh isi Hash Table."""
        print("\n=== STATUS CUSTOM HASH TABLE ===")
        for index in range(self.size):
            chain = self.table[index]
            print(f"Index {index}:", end=" ")
            if not chain:
                print("Kosong")
                continue
            for i, package in enumerate(chain):
                print(
                    f"[{package['resi_id']}: "
                    f"{package['nama_barang']}]",
                    end=""
                )
                if i < len(chain) - 1:
                    print(" -> ", end="")
            print()    





if __name__ == "__main__":
    hash_table = HashTable()

    # Memuat dataset resmi
    inventory = load_dataset()

    print("=== HASH TABLE CSV INTEGRATION TEST ===")

    # Memasukkan seluruh paket ke Hash Table
    for package in inventory:
        hash_table.insert(package)

    print("Total data CSV:", len(inventory))
    print("Total data Hash Table:", sum(
        len(chain) for chain in hash_table.table
    ))

    # Menguji pencarian paket pertama
    target_id = inventory[0]["resi_id"]

    print("\n=== SEARCH TEST ===")
    result = hash_table.search(target_id)

    if result:
        print("Paket ditemukan!")
        print(result)
    else:
        print("Paket tidak ditemukan!")

    # Menampilkan distribusi Hash Table
    print("\n=== HASH TABLE DISTRIBUTION ===")
    hash_table.display_table()

    # Menguji duplikasi Tracking ID
    print("\n=== DUPLICATE TEST ===")

    try:
        hash_table.insert(inventory[0])
        print("ERROR: Duplikasi tidak terdeteksi!")

    except ValueError as error:
        print("Duplikasi berhasil dicegah:", error)
