import sys

import phpparse
import phpinterp


def main():
    if len(sys.argv) != 2:
        sys.exit('Usage: python php.py <file.php>')
    with open(sys.argv[1], encoding='utf-8-sig') as f:
        ast = phpparse.parse(f.read())
    if ast is None:
        sys.exit(1)
    phpinterp.run(ast)


if __name__ == '__main__':
    main()
