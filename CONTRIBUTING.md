# Aturan kerja tim

Berlaku untuk semua anggota. Tujuannya dua: `main` selalu bisa dijalankan, dan setiap perubahan bisa dilacak ke satu orang dan satu tugas.

Sebelum mulai, baca [CONTRACT.md](CONTRACT.md). Pemilik tiap file ada di tabel pembagian tugas di [README.md](README.md#pembagian-tugas).

## 1. Kepemilikan file

- Kamu bebas mengubah file milikmu sendiri.
- File milik anggota lain hanya diubah lewat PR yang di-review oleh pemiliknya.
- `CONTRACT.md`, `.github/`, dan `requirements.txt` hanya diubah oleh lead, setelah ada Issue yang disetujui.

## 2. Tugas dan Issue

- Setiap tugas dicatat sebagai Issue dengan template **Tugas**, lalu di-assign ke satu orang.
- Bug dicatat dengan template **Bug**. Sertakan file `.php` yang memicu bug.
- Usulan mengubah token, node AST, atau fungsi di kontrak memakai template **Perubahan kontrak**. Jangan ubah kontrak sebelum lead dan pemilik modul yang terdampak setuju di Issue itu.

## 3. Branch

Satu branch untuk satu tugas, dibuat dari `main` terbaru. Format nama: `<jenis>/<modul>-<ringkasan>`, huruf kecil, kata dipisah `-`.

| Jenis | Dipakai untuk | Contoh |
|---|---|---|
| `feat/` | fitur baru | `feat/parser-if-else` |
| `fix/` | perbaikan bug | `fix/interp-float-print` |
| `test/` | menambah atau mengubah tes | `test/parser-while` |
| `docs/` | README, laporan, catatan | `docs/laporan-bab2` |

Branch dihapus setelah PR-nya di-merge.

## 4. Alur kerja

1. Ambil `main` terbaru, lalu buat branch:
   ```
   git checkout main
   git pull
   git checkout -b feat/parser-if-else
   ```
2. Kerjakan dengan commit kecil. Satu commit berisi satu perubahan yang utuh.
3. Kalau `main` berubah selama kamu bekerja, gabungkan ke branch-mu dan selesaikan konfliknya di sana:
   ```
   git fetch origin
   git merge origin/main
   ```
4. Jalankan tes sebelum push (lihat bagian 6).
5. Push, lalu buka Pull Request ke `main` dan isi templatenya:
   ```
   git push -u origin feat/parser-if-else
   ```
6. Minta review ke satu anggota lain. Kalau PR menyentuh file milik orang lain, pemilik file itu yang me-review.
7. Setelah di-approve dan CI hijau, pembuat PR yang menekan merge, lalu menghapus branch-nya.

## 5. Pesan commit

Satu kalimat perintah dalam bahasa Inggris, maksimal sekitar 60 karakter, tanpa titik di akhir. Samakan dengan riwayat yang sudah ada:

```
Add IF-ELSE rule to parser
Fix float printing for integer values
```

Kalau perlu penjelasan, tulis di paragraf kedua pesan commit.

## 6. Tes

- Setiap modul punya file tes sendiri, `tests/test_<modul>.py`, memakai `unittest`. Contoh: `tests/test_parser.py`, `tests/test_interp.py`.
- Sebelum push, kedua perintah ini harus dijalankan:
  ```
  python -m unittest discover -s tests
  python tests/run_tests.py
  ```
- Unit test wajib lulus. Jumlah program yang lulus di `run_tests.py` tidak boleh lebih sedikit dari `main`.
- Program `.php` tambahan disimpan di `tests/programs/`, dengan output yang diharapkan di `tests/expected/` memakai nama file yang sama.

## 7. Yang tidak boleh

- Push langsung ke `main`. Ini sudah diblokir oleh proteksi branch.
- Force push ke branch yang PR-nya sedang di-review.
- Commit `parsetab.py`, `parser.out`, `__pycache__/`, atau folder virtual environment.
- Menambah library baru tanpa Issue. Semua dependency dicatat di `requirements.txt` dengan versi yang dikunci.
