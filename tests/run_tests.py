"""Jalankan setiap tests/programs/*.php lewat php.py, lalu bandingkan stdout dengan tests/expected/<nama>.txt."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
env = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}
programs = sorted((ROOT / 'tests' / 'programs').glob('*.php'))

failed = 0
for prog in programs:
    expected = (ROOT / 'tests' / 'expected' / f'{prog.stem}.txt').read_text(encoding='utf-8')
    result = subprocess.run([sys.executable, 'php.py', str(prog)], cwd=ROOT, env=env,
                            capture_output=True, text=True, encoding='utf-8')
    if result.returncode == 0 and result.stdout == expected:
        print(f'PASS  {prog.name}')
        continue
    failed += 1
    print(f'FAIL  {prog.name}')
    print(f'  expected: {expected!r}')
    print(f'  actual:   {result.stdout!r}')
    if result.stderr.strip():
        print(f'  error:    {result.stderr.strip().splitlines()[-1]}')

print(f'\n{len(programs) - failed}/{len(programs)} lulus')
sys.exit(1 if failed else 0)
