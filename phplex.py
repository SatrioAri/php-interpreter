import re
import sys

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

reserved = {
    'print': 'PRINT',
    'echo': 'ECHO',
    'if': 'IF',
    'else': 'ELSE',
    'while': 'WHILE',
}

t_ignore = ' \t\r'

# PLY mencoba aturan string dari regex terpanjang, jadi '==' menang atas '=' dan '<=' atas '<'.
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_MOD = r'%'
t_DOT = r'\.'
t_EQ = r'=='
t_NE = r'!='
t_LE = r'<='
t_GE = r'>='
t_LT = r'<'
t_GT = r'>'
t_ASSIGN = r'='
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACE = r'\{'
t_RBRACE = r'\}'
t_SEMI = r';'

_ESCAPES = {'n': '\n', 't': '\t', '"': '"', '\\': '\\'}


# Aturan fungsi dicoba sesuai urutan definisi, sebelum aturan string.
def t_OPEN_TAG(t):
    r'<\?[pP][hH][pP]'
    return t


def t_CLOSE_TAG(t):
    r'\?>'
    return t


def t_COMMENT(t):
    r'(//|\#)([^\n?]|\?(?!>))*'
    # Seperti PHP, komentar satu baris berhenti sebelum '?>'.


def t_VARIABLE(t):
    r'\$[A-Za-z_]\w*'
    t.value = t.value[1:]
    return t


def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t


def t_STRING(t):
    r'"([^"\\]|\\[\s\S])*"'
    t.lexer.lineno += t.value.count('\n')
    # Escape yang tidak dikenal dibiarkan apa adanya, sama seperti PHP.
    t.value = re.sub(r'\\([\s\S])', lambda m: _ESCAPES.get(m.group(1), m.group(0)), t.value[1:-1])
    return t


def t_KEYWORD(t):
    r'[A-Za-z_]\w*'
    t.type = reserved.get(t.value.lower())
    if t.type is None:
        print(f"Unknown identifier '{t.value}' at line {t.lineno}", file=sys.stderr)
        return None
    return t


def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}", file=sys.stderr)
    t.lexer.skip(1)


lexer = lex.lex()

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig') as f:
        lex.runmain(lexer, f.read())
