import unittest, json, subprocess, sys, os
from pathlib import Path

class TestCLI(unittest.TestCase):
    def run_cli(self, args, stdin=None):
        p = subprocess.Popen([sys.executable, str(Path('cli/regexc.py'))] + args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        out, err = p.communicate(stdin)
        return p.returncode, out, err

    def test_simple_match(self):
        rc, out, _ = self.run_cli(['foo','', '-'], stdin='foo bar foo')
        data = json.loads(out)
        self.assertTrue(data['ok'])
        self.assertEqual(data['count'], 2
        self.assertIn('match', data['matches'][0]))

    def test_flags(self):
        rc, out, _ = self.run_cli(['^foo','m', '-'], stdin='x\nfoo\ny')
        data = json.loads(out)
        self.assertTrue(data['ok'])
        self.assertEqual(data['count'], 1)

if __name__ == '__main__':
    unittest.main()

    def test_error_exit(self):
        rc, out, _ = self.run_cli(['[', '', '-'], stdin='x')
        data = json.loads(out)
        self.assertFalse(data['ok'])
