import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}


def php(*args):
    return subprocess.run([sys.executable, 'php.py', *args], cwd=ROOT, env=ENV,
                          capture_output=True, text=True, encoding='utf-8')


class CliTest(unittest.TestCase):
    def test_missing_file(self):
        result = php('nope.php')
        self.assertEqual(result.returncode, 1)
        self.assertIn('Error: cannot read nope.php', result.stderr)
        self.assertNotIn('Traceback', result.stderr)

    def test_tokens(self):
        result = php('--tokens', 'tests/programs/hello.php')
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(lines[0].split(), ['1', 'OPEN_TAG', "'<?php'"])
        self.assertEqual(lines[-1].split(), ['6', 'CLOSE_TAG', "'?>'"])

    def test_stages_are_exclusive(self):
        result = php('--tokens', '--ast', 'tests/programs/hello.php')
        self.assertEqual(result.returncode, 2)
        self.assertIn('not allowed with argument', result.stderr)


if __name__ == '__main__':
    unittest.main()
