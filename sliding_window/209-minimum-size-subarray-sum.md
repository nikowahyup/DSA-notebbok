
# [#209] - [Minimum Size Subarray Sum]

## 1. Problem Overview
- Platform: LeetCode
- Difficulty: Medium
- Topic: Variable-size Sliding Window
- Algorithm: Sliding Window
- Problem Link: https://leetcode.com/problems/minimum-size-subarray-sum

## 2. Problem Summary
Diberikan nums, sebuah list yang berisi integer positif, dan target, sebuah integer positif. Tugas kita adalah mencari panjang subarray minimum yang jumlah seluruh elemennya sama dengan atau lebih besar dari target.

Jika tidak ditemukan subarray yang memenuhi kondisi tersebut,kita harus mengembalikan 0.



## 3. Input & Output
- Input: nums : list = [4,3,5,6,7,5], target : int = 10
- Output: hasil : int = 2

## Constraints:
    1 <= target <= 109
    1 <= nums.length <= 105
    1 <= nums[i] <= 104

## 4. Example
 - Input: nums : list = [4,3,5,6,7,5], target : int = 10
 - Output: hasil : int = 2
 Penjelasan: Diberikan nums dan target. Kita perlu mencari subarray yang memiliki panjang minimum, dengan jumlah seluruh elemennya lebih besar atau sama dengan target.

Jika menggunakan contoh input di atas, ada beberapa subarray yang memenuhi kondisi tersebut, seperti [4,3,5], [5,6], [6,7], dan [7,5].

Dari beberapa subarray tersebut, kita mengambil subarray dengan panjang paling kecil. Dalam contoh ini, panjang minimum yang ditemukan adalah 2.
## 5. Approach & Reasoning
- Apa pola masalahnya?

    Kita bekerja dengan sebuah list dan mencari subarray yang elemennya berurutan (contiguous).
    Kita perlu memenuhi kondisi tertentu, yaitu jumlah elemen minimal sebesar target.
    Kita ingin mendapatkan subarray dengan panjang minimum.
    Rentang subarray dapat berubah ukurannya selama proses pencarian.

- Mengapa memilih algoritma ini?
    Memanfaatkan sifat elemen list yang berupa bilangan bulat positif. Artinya ketika kita mencoba memperbanyak window,total dari nilai elemennya semakin membesar,sebaliknya jika kita mengurangi window toal nilai elemennya pun semakin mengecil.

    Itulah alasan kenapa sliding window dapat digunakan pada soal ini. 

- Bagaimana algoritma bekerja?

    1. Siapkan variabel `kiri` yang menyimpan indeks awal list dan berfungsi sebagai pointer kiri untuk menentukan batas awal window.

    2. Gunakan `for loop` untuk menggeser pointer kanan (`kanan`) secara berurutan dari indeks pertama hingga terakhir list. Pointer kanan berfungsi menentukan batas akhir window.

    3. Siapkan variabel `total` untuk menyimpan jumlah seluruh elemen yang sedang berada di dalam window, serta `min_panjang` untuk menyimpan panjang minimum subarray yang berhasil ditemukan. Inisialisasi `min_panjang` menggunakan `float('inf')` agar panjang subarray pertama yang valid bisa langsung menjadi nilai minimum.

    4. Setiap kali pointer kanan berpindah ke elemen berikutnya, tambahkan nilai elemen tersebut ke `total`. Dengan begitu, window akan semakin luas hingga jumlah seluruh elemennya memenuhi kondisi `total >= target`.

    5. Ketika kondisi tersebut terpenuhi, hitung panjang window menggunakan rumus `kanan - kiri + 1`. Bandingkan hasilnya dengan `min_panjang` dan simpan nilai yang lebih kecil.

    6. Setelah mencatat panjang window, kurangi `total` dengan nilai elemen pada indeks `kiri`, kemudian geser pointer kiri satu langkah ke kanan. Ulangi proses ini selama `total` masih lebih besar atau sama dengan `target`, karena mungkin masih ada subarray yang lebih pendek dan tetap memenuhi kondisi.

    7. Jika setelah memperkecil window nilai `total` menjadi kurang dari `target`, hentikan proses tersebut dan lanjutkan pergeseran pointer kanan untuk memasukkan elemen berikutnya.

    8. Ulangi proses ini hingga pointer kanan mencapai elemen terakhir list. Setelah seluruh proses selesai, kembalikan nilai `min_panjang`. Jika tidak ditemukan subarray yang memenuhi target, kembalikan `0`.


- Mengapa pendekatan ini benar?
Pendekatan Sliding Window dapat bekerja karena seluruh elemen dalam nums merupakan bilangan bulat positif.

Ketika window diperbesar, total nilai elemen pasti bertambah karena kita menambahkan elemen positif. Sebaliknya, ketika window diperkecil, total nilainya pasti berkurang karena kita menghapus elemen positif.

Kita tidak melewatkan kandidat minimum karena setiap kali total memenuhi target, kita menghitung panjang window dan membandingkannya dengan panjang minimum yang sudah ditemukan. Setelah itu, kita terus memperkecil window selama total masih memenuhi target.

Jika total kembali kurang dari target, memperkecil window lebih jauh tidak akan membuatnya memenuhi target kembali. Oleh karena itu, kita berhenti memperkecil window dan melanjutkan dengan memperbesar window agar dapat mencari kandidat berikutnya.

Dengan proses ini, setiap window valid yang ditemukan selama proses pencarian akan dievaluasi, sehingga kita dapat memperoleh panjang subarray minimum.

## 6. Implementation
Referensi file Python:
`[209-minimum-size-subarray-sum].py`

## 7. Complexity Analysis
- Time Complexity: O(n) dengan n merupakan jumlah elemen list.
    Alasannya kedua pointer selalu bergerak ke kanan. Meskipun di dalam perulangan for ada while loop,total pergerakan pointer tetap dibatasi oleh jumlah elemen list.

- Space Complexity: O(1).
    Kita hanya menggunakan beberapa variabel konstan yang tidak akan berubah jika jumlah elemen list bertambah. Kita juga tidak membuat struktur data tambahan untuk menyimpan elemen-elemen window.

## 8. Edge Cases
    - List satu elemen.
    - Tidak ada subarray yang memenuhi target.
    - Satu elemen langsung memenuhi target.
    - Seluruh elemen diperlukan.
    - Beberapa kandidat memiliki panjang minimum yang sama.
    - Subarray minimum berada di bagian tengah atau akhir list.

## 9. Lessons Learned
    Mengasah kemampuan untuk menentukan kapan window perlu diperbesar atau diperkecil.
    Pointer kanan digunakan untuk memperbesar window dengan menambahkan elemen berikutnya sedangkan pointer kiri untuk memperkecil window ketika kondisinya sudah memenuhi.

    Lebih memperhatikan sifat elemen pada list karena bisa saja sifat elemen list memberi petunjuk untuk menemukan algoritma yang tepat. Seperti pada soal ini,karena elemen listnya selalu bilangan bulat positif,artinya ketika kita memperbesar window nilai total elemennya pasti bertambah,begitu pun sebaliknya.


