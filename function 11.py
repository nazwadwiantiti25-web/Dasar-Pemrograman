# Function untuk membalik setiap kata dalam kalimat
# Cara kerja:
# - Kalimat dipecah menjadi beberapa kata menggunakan split()
# - Setiap kata dibalik menggunakan slicing [::-1]
# - Hasil digabung kembali menjadi kalimat baru

def reverse_per_kata(kalimat):
    kata_list = kalimat.split()
    hasil = []

    for kata in kata_list:
        hasil.append(kata[::-1])

    return " ".join(hasil)


# Function untuk mengurutkan kata berdasarkan indeks list
# Cara kerja:
# - Kalimat dipecah menjadi list kata
# - List urutan berisi posisi baru (dimulai dari angka 1)
# - Ambil kata sesuai indeks lalu masukkan ke hasil

def urutkan_kalimat(kalimat, urutan):
    kata_list = kalimat.split()
    hasil = []

    for indeks in urutan:
        hasil.append(kata_list[indeks - 1])

    return " ".join(hasil)


# Function untuk mengganti huruf vokal dengan simbol tertentu
# Cara kerja:
# - Jika opsi = 1 → ubah huruf vokal kecil
# - Jika opsi = 2 → ubah huruf vokal kapital
# - Cek tiap karakter satu per satu lalu ganti

def ganti_vokal(kalimat, opsi):

    vokal_kecil = {
        'a': '4',
        'i': '1',
        'u': '|_|',
        'e': '3',
        'o': '0'
    }

    vokal_besar = {
        'A': '4',
        'I': '1',
        'U': '|_|',
        'E': '3',
        'O': '0'
    }

    hasil = ""

    for huruf in kalimat:

        if opsi == 1 and huruf in vokal_kecil:
            hasil += vokal_kecil[huruf]

        elif opsi == 2 and huruf in vokal_besar:
            hasil += vokal_besar[huruf]

        else:
            hasil += huruf

    return hasil


# UJI PROGRAM

print(reverse_per_kata("AKU CINTA KAMU"))
# Output: UKA ATNIC UMAK

print(urutkan_kalimat("HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
# Output: PYTHON HARI BELAJAR SEDANG INI

print(ganti_vokal("Aku Cinta Kamu", 1))
# Output: Ak|_| C1nt4 K4m|_|

print(ganti_vokal("Aku Cinta Kamu", 2))
# Output: 4ku Cinta Kamu