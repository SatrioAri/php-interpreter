# Kontrak antar modul

File ini dibaca semua anggota sebelum mulai coding. Lexer, parser, interpreter, dan GUI hanya boleh saling bergantung lewat hal yang tertulis di sini. Kalau perlu mengubah kontrak, buka Issue dulu dan minta persetujuan pemilik modul yang terdampak.

## Alur

```
source (.php)  ->  phplex.py  ->  tokens  ->  phpparse.py  ->  AST  ->  phpinterp.py  ->  output
```

## 1. Antarmuka fungsi

| Modul | Yang disediakan | Dipakai oleh |
|---|---|---|
| `phplex.py` | `tokens` (tuple nama token), `lexer` (objek `ply.lex`) | `phpparse.py` |
| `phpparse.py` | `parse(source: str) -> tuple \| None` (mengembalikan `None` kalau ada syntax error) | `php.py`, `app.py` |
| `phpinterp.py` | `run(ast: tuple, out=sys.stdout) -> None` | `php.py`, `app.py` |

`parse` wajib mengatur `phplex.lexer.lineno = 1` sebelum mulai. Objek `lexer` dipakai ulang di setiap panggilan, jadi tanpa reset nomor baris di pesan error akan terus bertambah saat GUI memanggil `parse` berkali-kali.

`run` menulis ke `out`, bukan langsung `print`. GUI mengirim `io.StringIO()` sebagai `out` supaya output bisa ditampilkan di layar.

## 2. Token

Keyword PHP tidak peka huruf besar-kecil: `PRINT`, `print`, dan `Print` sama-sama jadi token `PRINT`.

| Token | Contoh | Catatan |
|---|---|---|
| `OPEN_TAG` | `<?php` | |
| `CLOSE_TAG` | `?>` | |
| `PRINT` | `PRINT` | keyword |
| `ECHO` | `ECHO` | keyword |
| `IF` | `IF` | keyword |
| `ELSE` | `ELSE` | keyword |
| `WHILE` | `WHILE` | keyword |
| `VARIABLE` | `$num1` | nilai token tanpa `$`: `num1` |
| `NUMBER` | `10`, `2.5` | nilai token sudah `int` atau `float` |
| `STRING` | `"Hi \n"` | nilai token tanpa tanda kutip, escape `\n` `\t` `\"` `\\` sudah diubah |
| `PLUS` `MINUS` `TIMES` `DIVIDE` `MOD` | `+ - * / %` | |
| `DOT` | `.` | gabung string |
| `ASSIGN` | `=` | |
| `EQ` `NE` `LT` `LE` `GT` `GE` | `== != < <= > >=` | |
| `LPAREN` `RPAREN` | `( )` | |
| `LBRACE` `RBRACE` | `{ }` | |
| `SEMI` | `;` | |

Diabaikan lexer: spasi, tab, baris baru, komentar `// ...` dan `# ...` sampai akhir baris.

## 3. AST

Semua node berupa tuple dengan nama node di posisi pertama.

```python
('program', [stmt, ...])

# statement
('print', expr)                      # PRINT dan ECHO sama-sama jadi node ini
('assign', name, expr)               # name tanpa $, contoh: 'num1'
('if', cond, [stmt, ...], [stmt, ...] | None)
('while', cond, [stmt, ...])

# expression
('num', 10)
('str', 'Hello')
('var', 'num1')
('binop', op, left, right)           # op berupa simbol aslinya: '+', '.', '<=', '!=', dst.
```

## 4. Aturan grammar yang mudah terlewat

- Statement terakhir sebelum `?>` boleh tanpa `;`. Di `hello.php` baris `ECHO "Welcome "` tidak diakhiri titik koma.
- Precedence, dari terendah: perbandingan (`== != < <= > >=`, nonassoc), lalu `+ - .` (left), lalu `* / %` (left). Ini mengikuti PHP 7.
- `IF` dan `WHILE` selalu memakai blok `{ ... }`. `ELSE` opsional.

## 5. Aturan interpreter

- Pembagian `/` menghasilkan `float`. Saat dicetak, float yang bulat ditulis tanpa `.0`, jadi `60/3` tercetak `20`, sama seperti PHP.
- Kondisi `if` dan `while` bernilai benar kalau hasilnya bukan `0`, `0.0`, `""`, atau `False`.
- Operator `.` mengubah kedua sisi ke string dengan aturan cetak di atas, lalu menggabungkannya.
- Variabel yang dipakai sebelum diberi nilai: cetak `Error: undefined variable $nama` lalu hentikan program.
