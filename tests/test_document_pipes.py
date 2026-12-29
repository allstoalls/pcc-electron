"""Run as a script from this checkout."""
from pathlib import Path
import os
import sys
import unittest
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "desktop"))
from pcc_desktop_session import document_session


class SessionTests(unittest.TestCase):
    def test_raw_pipe_readback_and_cleanup(self):
        body = """
import os, sys
reply = int(sys.argv[1])
os.write(reply, b'PCC')
os.write(reply, bytes([1]))
os.write(reply, os.read(0, 6))
assert os.read(0, 1) == b''
"""
        with tempfile.TemporaryDirectory() as cwd:
            with document_session([sys.executable, '-I', '-c', body], env={}, cwd=cwd):
                rx, tx = [int(os.environ[k]) for k in ('PCC_DOCUMENT_RX', 'PCC_DOCUMENT_TX')]
                with open('/dev/fd/' + str(tx), 'wb', buffering=0) as pipe:
                    pipe.write('测试🐳'.encode('utf-16le')[:6])
                with open('/dev/fd/' + str(rx), 'rb', buffering=0) as pipe:
                    self.assertEqual(pipe.read(6), '测试🐳'.encode('utf-16le')[:6])
                with self.assertRaisesRegex(RuntimeError, 'already'):
                    with document_session([], env={}, cwd=cwd):
                        self.fail()
            self.assertNotIn('PCC_DOCUMENT_TX', os.environ)
            self.assertNotIn('PCC_DOCUMENT_RX', os.environ)
            for fd in (tx,rx):
                with self.assertRaises(OSError):
                    os.fstat(fd)

    def test_early_exit_invalid_version_and_deadline(self):
        for code,expected in [("pass", RuntimeError),
                              ("import os,sys;os.write(int(sys.argv[1]),b'bad!')", RuntimeError),
                              ("import sys;sys.stdin.read()", TimeoutError)]:
            with self.assertRaises(expected):
                with document_session([sys.executable,'-I','-c',code], env={}, cwd='.',timeout=.4):
                    self.fail()
            self.assertNotIn('PCC_DOCUMENT_RX',os.environ)


if __name__ == '__main__':
    unittest.main()
