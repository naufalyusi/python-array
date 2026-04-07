# Array karakter
nama = ['n', 'a', 'u', 'f', 'a', 'l']

def sequential_search(arr, target):
    ditemukan = False
    indeks = -1

    for i in range(len(arr)):
        if arr[i] == target and not ditemukan:
            ditemukan = True
            indeks = i

    if ditemukan:
        print(f"Huruf '{target}' ditemukan pada indeks ke-{indeks}")
    else:
        print(f"Huruf '{target}' tidak ditemukan")

# Yang dicari
cari = 'a'

sequential_search(nama, cari)