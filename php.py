import argparse
import pprint
import sys

import phplex
import phpparse
import phpinterp


def main():
    ap = argparse.ArgumentParser(description='PHP-like interpreter')
    ap.add_argument('file', help='file .php yang dijalankan')
    stage = ap.add_mutually_exclusive_group()
    stage.add_argument('--tokens', action='store_true', help='cetak token dari lexer, lalu berhenti')
    stage.add_argument('--ast', action='store_true', help='cetak AST dari parser, lalu berhenti')
    args = ap.parse_args()

    try:
        with open(args.file, encoding='utf-8-sig') as f:
            source = f.read()
    except OSError as e:
        sys.exit(f'Error: cannot read {args.file}: {e.strerror}')
    except UnicodeDecodeError:
        sys.exit(f'Error: {args.file} is not UTF-8 text')

    if args.tokens:
        phplex.lexer.input(source)
        for tok in phplex.lexer:
            print(f'{tok.lineno:>3}  {tok.type:<10} {tok.value!r}')
        return

    ast = phpparse.parse(source)
    if ast is None:
        sys.exit(1)
    if args.ast:
        pprint.pprint(ast)
        return
    phpinterp.run(ast)


if __name__ == '__main__':
    main()
