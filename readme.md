### 1. Dasar Class & Objek (Tugas Analisis 1)

Pada tahap awal, kita membangun fondasi dengan mendefinisikan class `Hero`.

* **Konsep**: *Class* adalah cetakan (*blueprint*), sedangkan *Object* adalah unit nyata yang dibuat dari cetakan tersebut.
* **Implementasi**: Menciptakan atribut dasar seperti `name`, `hp`, dan `attack_power`.

<img src="img/No1.png" alt="Analisis 1" width="450">

---

### 2. Constructor & Instance (Tugas Analisis 2)

Menggunakan method spesial `__init__` untuk menginisialisasi objek secara otomatis.

* **Analisis**: Tanpa constructor, setiap atribut harus diisi secara manual satu per satu, yang sangat tidak efisien untuk pengembangan skala besar.
* **Keyword `self**`: Berperan sebagai penghubung atribut dengan instance spesifik agar data antar karakter (misal: HP Layla dan HP Balmond) tidak tertukar.

<img src="img/No1.png" alt="Analisis 2" width="450">

---

### 3. Pewarisan / Inheritance (Tugas Analisis 3)

Membangun hierarki karakter dengan membuat class `Mage` sebagai turunan langsung dari class `Hero`.

* **Keyword `super()**`: Digunakan untuk memanggil constructor class induk agar atribut dasar tidak perlu didefinisikan ulang.
* **Efisiensi**: Menghindari pengulangan kode (*Redundancy*). Fitur umum tetap berada di `Hero`, sementara fitur spesifik (seperti `mana`) hanya ada di `Mage`.

<img src="img/No3.png" alt="Analisis 3" width="450">

---

### 4. Enkapsulasi & Integritas Data (Tugas Analisis 4)

Melindungi data internal agar tidak bisa dimanipulasi secara ilegal menggunakan atribut private (`__hp`).

* **Name Mangling**: Python menyembunyikan variabel `__hp` menjadi `_Hero__hp` secara internal.
* **Validasi Setter**: Menjamin HP tidak pernah bernilai negatif (minimal 0) dan mencegah penggunaan *cheat* atau manipulasi data berlebih (maksimal 1000).

<img src="img/No4.png" alt="Analisis 4" width="450">

---

### 5. Abstraksi (Tugas Analisis 5)

Menerapkan standar industri menggunakan `GameUnit(ABC)` untuk menciptakan kerangka kerja yang solid.

* **Kontrak**: Mewajibkan semua class turunan memiliki method `serang()` dan `info()`. Jika tidak ada, program akan error.
* **Analisis**: Mencegah pembuatan objek dari class yang terlalu umum, sehingga arsitektur kode lebih stabil.

<img src="img/No5&6.png" alt="Analisis 5" width="450">

---

### 6. Polimorfisme (Tugas Analisis 6)

Kemampuan satu fungsi untuk menghasilkan output berbeda tergantung pada objek yang memanggilnya.

* **Implementasi**: Di dalam sebuah list `pasukan`, perintah `.serang()` akan menghasilkan aksi unik secara otomatis:
* **Mage**: Mengeluarkan Bola Api.
* **Archer**: Menembakkan Panah.
* **Fighter**: Serangan Fisik.



<img src="img/No5&6.png" alt="Analisis 6" width="450">

---

