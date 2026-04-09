def tampilkan_matrix(M):
    for baris in M:
        print(baris)

def penjumlahan(A, B):
    hasil = []
    for i in range(len(A)):
        baris = []
        for j in range(len(A[0])):
            baris.append(A[i][j] + B[i][j])
        hasil.append(baris)
    return hasil

def pengurangan(A, B):
    hasil = []
    for i in range(len(A)):
        baris = []
        for j in range(len(A[0])):
            baris.append(A[i][j] - B[i][j])
        hasil.append(baris)
    return hasil

def perkalian(A, B):
    hasil = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]

    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                hasil[i][j] += A[i][k] * B[k][j]
    return hasil


while True:
    print("\n=== PILIH OPERASI MATRIKS ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("0. Keluar")

    menu = input("Masukkan pilihan: ")

    if menu == "1":
        A = [[1, 2], [3, 4]]
        B = [[5, 6], [7, 8]]

        print("\nMatrix A:")
        tampilkan_matrix(A)
        print("Matrix B:")
        tampilkan_matrix(B)

        C = penjumlahan(A, B)
        print("\nHasil A + B:")
        tampilkan_matrix(C)

    elif menu == "2":
        A = [[1, 2], [3, 4]]
        B = [[5, 6], [7, 8]]

        print("\nMatrix A:")
        tampilkan_matrix(A)
        print("Matrix B:")
        tampilkan_matrix(B)

        C = pengurangan(A, B)
        print("\nHasil A - B:")
        tampilkan_matrix(C)

    elif menu == "3":
        A = [[1, 2, 3],
             [4, 5, 6]]

        B = [[7, 8],
             [9, 10],
             [11, 12]]

        print("\nMatrix A:")
        tampilkan_matrix(A)
        print("Matrix B:")
        tampilkan_matrix(B)

        C = perkalian(A, B)
        print("\nHasil A x B:")
        tampilkan_matrix(C)

    elif menu == "0":
        print("Terima kasih, program selesai.")
        break

    else:
        print("Menu tidak tersedia!")