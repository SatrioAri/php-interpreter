import ply.lex as lex

# Daftar ini bagian dari kontrak; ubah hanya lewat CONTRACT.md.
tokens = (
    'OPEN_TAG', 'CLOSE_TAG',
    'PRINT', 'ECHO', 'IF', 'ELSE', 'WHILE',
    'VARIABLE', 'NUMBER', 'STRING',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'MOD', 'DOT',
    'ASSIGN', 'EQ', 'NE', 'LT', 'LE', 'GT', 'GE',
    'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE', 'SEMI',
)

# TODO(lexer): tulis aturan t_* untuk setiap token, lalu ganti None dengan lex.lex().
lexer = None
