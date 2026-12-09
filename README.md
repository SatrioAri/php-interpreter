# PHP-like Interpreter

Tugas Kelompok Project 2, Compilation Techniques (LC01 & LD07). Lexer, parser, dan interpreter untuk subset PHP, dibuat dengan Python PLY.

Batas kumpul menurut soal: 10 Jan 2027. Target internal tim: 4 Jan 2027.

## Setup

```
pip install -r requirements.txt
```

## Menjalankan

```
python php.py tests/programs/hello.php
```

Untuk demo per tahap, tambahkan salah satu flag ini:

```
python php.py --tokens tests/programs/hello.php
python php.py --ast tests/programs/hello.php
```

`--tokens` berhenti setelah lexer, `--ast` berhenti setelah parser.

## Tes

```
python -m unittest discover -s tests
python tests/run_tests.py
```

Perintah pertama menjalankan unit test lexer dan CLI. Perintah kedua menjalankan 4 program dari slide dosen di `tests/programs/` dan membandingkan output-nya dengan `tests/expected/`. Semua harus lulus sebelum merge ke `main`.

## Pembagian tugas

Baca [CONTRACT.md](CONTRACT.md) dulu. Antarmuka antar modul ditetapkan di sana.

| Bagian | File | Penanggung jawab |
|---|---|---|
| Lexer, main, integrasi | `phplex.py`, `php.py` | [nama] |
| Parser | `phpparse.py` | [nama] |
| Interpreter | `phpinterp.py` | [nama] |
| GUI (Streamlit/Tkinter, skor maks 100) | `app.py` | [nama] |
| Tes, laporan PDF, video maks 8 menit | `tests/`, `docs/` | [nama] |

## Alur kerja Git

1. Buat branch dari `main`: `git checkout -b feat/lexer`.
2. Commit kecil dan sering. Push ke branch sendiri.
3. Buka Pull Request ke `main`. Minimal 1 anggota lain review sebelum merge.
4. Jangan commit `parsetab.py` atau `parser.out`. Keduanya sudah ada di `.gitignore`.
