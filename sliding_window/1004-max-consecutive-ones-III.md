
# [Problem Number] - [Problem Title]

## 1. Problem Overview
- Platform: LeetCode
- Difficulty: Medium
- Topic: Sliding Window
- Algorithm: Sliding Window(two pointers)
- Problem Link: https://leetcode.com/problems/max-consecutive-ones-iii

## 2. Problem Summary
Diberikan sebuah *binary array* `nums` yang hanya berisi elemen `0` dan `1`, serta sebuah integer `k`. Tugas kita adalah mencari panjang maksimum dari sebuah *subarray* yang seluruh elemennya bernilai `1`.

Kita diperbolehkan mengubah (*flip*) maksimal `k` elemen yang bernilai `0` menjadi `1` untuk mendapatkan subarray terpanjang yang memungkinkan.

## 3. Input & Output
- Input:
    nums : binary array yang hanya berisi angka 0 atau 1.
    k : berupa integer positif untuk menentukan maksimal angka 0 yang boleh diubah menjadi 1.
- Output:
    integer yang merepresentasikan panjang maksimal angka 1 yang berurutan dari maksimal flip k.

-Constraints:

    a. 1 <= nums.length <= 10^5
    b. nums[i] is either 0 or 1.
    c. 0 <= k <= nums.length

## 4. Example
    input:
        nums = [1,1,1,0,0,0,1,1,1,1,0]
        k = 2
    otput:
        6
    
    penjelasan:
        Salah satu kandidat subarray terpanjang adalah [0,1,1,1,1,0]. Dengan melakukan flip pada angka 0 sebanyak k,yaitu 2,kita bisa mendapatkan subarray terpanjang.

## 5. Approach & Reasoning
- Apa pola masalahnya?
    Soal ini dapat diselesaikan menggunakan teknik sliding window dan two pointer:kiri dan kanan.
    Kita secara bertahap dapat mengecek setiap elemen,apakah suatu elemen bernilai 0 dan apakah masih ada kesempatan untuk mengubahnya menjadi 0. Jika kita menemukan elemen 0 sedangkan kesempatan untuk mengubahnya menjadi 1 sudah habis,kita dapat menggeser window sehingga 

- Mengapa memilih algoritma ini?

- Bagaimana algoritma bekerja?
    1. Siapkan pointer pertama,kiri = 0 untuk window awal.
    2. Siapkan maximum: variabel untuk menyimpan panjang maksimal yang mungkin.
    3. Iterasi array menggunakan pointer kanan.
    4. Jika menemukan nums['kanan'] == 0,kurangi k karena kita flip 0 itu menjadi 1,otomatis kesempatan untuk flip berkurang.
    4. Jika k menjadi negatif, artinya kesempatan untuk membalik sudah habis. kita harus menggeser pointer kiri satu kali ke kanan.
    5. Sebelum menggeser kiri,kita cek dulu apakah nums[kiri] bernilai 0. Jika bernilai 0,kita tambahkan k dengan 1 karena itu artinya kita akan mengeluarkan satu elemen 0 dari window.
    6. Hitung panjang window sekarang dengan kanan - kiri + 1.
    7. Update maximum jika panjang sekarang lebih besar dari maximum sebelumnya.
    7. Kembalikan variabel maximum setelah iterasi array selesai.

- Mengapa pendekatan ini benar?
    Algoritma ini berfokus untuk menjaga window.
    k merepresentasikan total kesempatan untuk membalik elemen 0 menjadi 1. Saat elemen 0 masuk ke window,k dikurangi. Saat elemen 0 keluar dari window,kita tambahkan kembali k.

    Kita menggunakan kondisi if untuk menggeser kiri satu langkah ketika k bernilai negatif.

    Alasannya,algoritma ini tidak berusaha membuat window menjadi valid dalam satu kali iterasi kanan.

    Ketika jumlah 0 melebihi batas yang diperbolehkan,pointer kiri digeser satu langkah. 
    Jika sebelum pergeseran elemen nums[kiri] bernilai 0,kita bisa menambahkan k. Jika tidak,pada setiap iterasi panjang window akan tetap sama sampai k kembali valid. Jika k kembali valid, kita bisa memperbesar lagi window dan blok if tidak akan dijalankan lagi.

    Maximum di sini tetap benar karena ketika k < 0,pointer kiri dan pointer kanan akan selalu bergerak satu langkah,jadi panjang window tetap akan sama sampai kondisi k stabil lagi,yaitu ketika k >= 0.


## 6. Implementation
Referensi file Python:
`[1004-max-consecutive-ones-III].py`

## 7. Complexity Analysis
- Time Complexity: O(n) dengan n adalah jumlah dari elemen array nums.
    Setiap elemen hanya diperiksa satu kali. Pointer kanan hanya bergerak ke kanan dan mengunjungi setiap elemen tepat satu kali dan pointer kiri juga hanya bergerak ke kanan/maju,tidak pernah kembali ke indeks sebelumnya.
- Space Complexity: O(1)
    Algoritma hanya menggunakan sejumlah variabel tambahan dengan jumlah tetap, yaitu kiri, kanan, maximum, panjang, dan k. Nilai variabel tersebut berubah selama iterasi, tetapi jumlah ruang yang digunakan tidak bertambah mengikuti ukuran input. Algoritma juga tidak membuat struktur data tambahan untuk menyimpan subarray.


## 8. Edge Cases
    Array kosong.
    [], k = 3. hasilnya harus 0.

    Semua elemen array 0.
    [0,0,0,0,0], k = 3. hasilnya harus bilangan sesuai k.

    Semua elemen array 1.
    [1,1,1,1,1,1], k = 3. hasilnya harus panjang dari array itu sendiri.

    Tidak boleh flip.
    [1,0,1], k = 0. hasilnya harus 1.

    Semua elemen bisa di-flip.
    [0,0,0], k = 3. hasilnya harus 3.



## 9. Lessons Learned
    Pemahaman tentang kapan sebuah pointer boleh bergerak,seperti pointer kiri. Mengetahui kapan sebuah kondisi sudah tidak valid dan menentukan langkah apa yang harus dilakukan ketika kondisi tersebut terjadi,seperti menggeser pointer kiri sambil mengecek apakah elemen nums[kiri] bernilai 0. Pengalaman untuk menggunakan sliding window dan two pointer bertambah.
