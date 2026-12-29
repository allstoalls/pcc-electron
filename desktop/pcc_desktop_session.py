"""Scoped private document pipes for a child owned by the desktop launcher."""

from contextlib import contextmanager
import os
import select
import subprocess
import time


@contextmanager
def document_session(command, *, env, cwd, timeout=60):
    """Keep the parent out of the renderer and dispose all handles on failure."""
    names = ("PCC_DOCUMENT_RX", "PCC_DOCUMENT_TX")
    if any(name in os.environ or name in env for name in names):
        raise RuntimeError("The document already has an owner")
    read_fd, write_fd = os.pipe()
    child = None
    try:
        try:
            child = subprocess.Popen(
                [*command, str(write_fd)], env=env, cwd=cwd,
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                bufsize=0, pass_fds=(write_fd,), start_new_session=True,
            )
        finally:
            os.close(write_fd)
        deadline = time.monotonic() + timeout
        ready = b""
        while len(ready) < 4:
            remaining = deadline - time.monotonic()
            if remaining <= 0 or not select.select([read_fd], [], [], remaining)[0]:
                raise TimeoutError("Desktop startup timed out")
            data = os.read(read_fd, 4 - len(ready))
            if not data:
                raise RuntimeError("Desktop session stopped during startup")
            ready += data
        if ready != b"PCC\x01":
            raise RuntimeError("Unsupported desktop session")
        if min(read_fd, child.stdin.fileno()) < 3:
            raise RuntimeError("Desktop IPC requires private pipe ends")
        os.environ[names[0]] = str(read_fd)
        os.environ[names[1]] = str(child.stdin.fileno())
        try:
            yield
        finally:
            for name in names:
                os.environ.pop(name, None)
    finally:
        os.close(read_fd)
        if child:
            child.stdin.close()
            try:
                child.wait(timeout=15)
            except subprocess.TimeoutExpired:
                child.terminate()
                try:
                    child.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait()
