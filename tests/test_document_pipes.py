"""Run as a script from this checkout."""
from pathlib import Path
import os
import sys
import unittest
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "desktop"))
from pcc_desktop_session import document_session, parent_session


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

    def test_parent_channel_handles_fragmented_replies_without_publishing_pipes(self):
        body = """
import os, struct, sys
fd = int(sys.argv[1])
os.write(fd, b'PCC\\x01')
for code in (201, 404):
    op, channel, path, units = struct.unpack('<4I', sys.stdin.buffer.read(16))
    assert (op, channel) == (1, 0)
    assert sys.stdin.buffer.read(path*2) == '/query'.encode('utf-16le')
    data = sys.stdin.buffer.read(units*2)
    header = struct.pack('<2I', code, len(data)//2)
    for b in header:
        os.write(fd, bytes([b]))
    for start in range(0,len(data),1023):
        os.write(fd,data[start:start+1023])
"""
        with parent_session([sys.executable, '-I', '-c', body], env={}, cwd='.') as post:
            self.assertNotIn('PCC_DOCUMENT_RX', os.environ)
            self.assertNotIn('PCC_DOCUMENT_TX', os.environ)
            for path in ('', 'relative', '/' + '🐳' * 1024):
                with self.assertRaises(ValueError):
                    post(path, '')
            message = '测试🐳\ud800a' * 40000
            self.assertEqual(post('/query', message), (201, message))
            self.assertEqual(post('/query', ''), (404, ''))
        with self.assertRaisesRegex(RuntimeError, 'closed'):
            post('/query', '')

    def test_incomplete_or_timed_out_reply_cannot_be_reused(self):
        prefix = """
import os, struct, sys
fd = int(sys.argv[1])
os.write(fd, b'PCC\\x01')
sys.stdin.buffer.read(16)
"""
        for suffix, error in [
            ("os.write(fd, struct.pack('<2I',200,1))", RuntimeError),
            ("os.write(fd, struct.pack('<2I',200,4194305))", RuntimeError),
            ("os.write(fd, struct.pack('<2I',1,0))", RuntimeError),
            ("sys.stdin.buffer.read()", TimeoutError),
        ]:
            with parent_session([sys.executable, '-I', '-c', prefix+suffix],
                                env={}, cwd='.', timeout=.75) as post:
                with self.assertRaises(error):
                    post('/one', 'sample')
                with self.assertRaisesRegex(RuntimeError, 'closed'):
                    post('/two', '')

    @unittest.skipUnless(os.environ.get('PCC_DESKTOP_ELECTRON'), 'requires the desktop runtime')
    def test_original_desktop_channel_roundtrip(self):
        module = Path(__file__).resolve().parents[1] / 'desktop' / 'document-channel.mjs'
        body = """
import {createWriteStream} from 'node:fs'
const {serveDocument} = await import(process.argv[1])
const replies = createWriteStream(null, {fd: Number(process.argv[2])})
replies.write(Buffer.from([80,67,67,1]))
await serveDocument({post: async (path, text) => ({status: 200, body: path + text})},
                    process.stdin, replies)
replies.end()
"""
        command = [os.environ['PCC_DESKTOP_ELECTRON'], '--input-type=module',
                   '-e', body, module.as_uri()]
        with parent_session(command, env={'ELECTRON_RUN_AS_NODE':'1'}, cwd='.') as post:
            for text in ('', '汉字🙂', '\udc00', 'x' * 120000):
                self.assertEqual(post('/query', text), (200, '/query'+text))


if __name__ == '__main__':
    unittest.main()
