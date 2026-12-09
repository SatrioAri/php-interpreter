## Yang berubah

<!-- Satu atau dua kalimat. Sebut Issue-nya, misalnya: Closes #4 -->

## Cara cek

<!-- Perintah yang dijalankan reviewer, misalnya: python php.py --ast tests/programs/BigNumber.php -->

## Checklist

- [ ] `python -m unittest discover -s tests` lulus di laptop
- [ ] `python tests/run_tests.py` tidak lebih buruk dari `main`
- [ ] Hanya mengubah file milik sendiri, atau pemilik file lain sudah diminta review
- [ ] `CONTRACT.md` tidak berubah, atau Issue perubahan kontrak sudah disetujui: #
- [ ] Tidak ada `parsetab.py`, `parser.out`, atau `__pycache__/` yang ikut ter-commit
