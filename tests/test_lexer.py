import io
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from phplex import lexer


def lex(source):
    lexer.input(source)
    lexer.lineno = 1
    return [(tok.type, tok.value) for tok in lexer]


def types(source):
    return [t for t, _ in lex(source)]


class LexerTest(unittest.TestCase):
    def test_keywords_ignore_case(self):
        self.assertEqual(types('print ECHO If eLsE While'), ['PRINT', 'ECHO', 'IF', 'ELSE', 'WHILE'])

    def test_variable_and_numbers(self):
        toks = lex('$num1 = 2.5 + 10;')
        self.assertEqual(toks, [('VARIABLE', 'num1'), ('ASSIGN', '='), ('NUMBER', 2.5),
                                ('PLUS', '+'), ('NUMBER', 10), ('SEMI', ';')])
        self.assertIs(type(toks[4][1]), int)

    def test_string_escapes(self):
        self.assertEqual(lex(r'"a\nb\"c\\n\x"'), [('STRING', 'a\nb"c\\n\\x')])

    def test_operators(self):
        self.assertEqual(types('<= >= == != < > = . % / * -'),
                         ['LE', 'GE', 'EQ', 'NE', 'LT', 'GT', 'ASSIGN', 'DOT', 'MOD', 'DIVIDE', 'TIMES', 'MINUS'])

    def test_comment_stops_before_close_tag(self):
        self.assertEqual(types('<?php // note ?>'), ['OPEN_TAG', 'CLOSE_TAG'])
        self.assertEqual(types('<?php # note\n$a'), ['OPEN_TAG', 'VARIABLE'])

    def test_line_numbers(self):
        lexer.input('<?php\n\n$a\n"x\ny"\n$b')
        lexer.lineno = 1
        self.assertEqual([tok.lineno for tok in lexer], [1, 3, 4, 6])

    def test_programs_lex_cleanly(self):
        for prog in sorted((ROOT / 'tests' / 'programs').glob('*.php')):
            with self.subTest(prog.name):
                err = io.StringIO()
                with redirect_stderr(err):
                    toks = types(prog.read_text(encoding='utf-8'))
                self.assertEqual(err.getvalue(), '')
                self.assertEqual((toks[0], toks[-1]), ('OPEN_TAG', 'CLOSE_TAG'))


if __name__ == '__main__':
    unittest.main()
