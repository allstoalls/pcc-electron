"""Scoped private document pipes for a child owned by the desktop launcher."""

from contextlib import contextmanager
import math
import os
import select
import struct
import subprocess
import threading
import time

_DESCRIPTORS = ("PCC_DOCUMENT_RX", "PCC_DOCUMENT_TX")
_MAX_PATH = 2048
_MAX_UNITS = 4 * 1024 * 1024


@contextmanager
def _session(command, *, env, cwd, timeout):
    if any(name in os.environ or name in env for name in _DESCRIPTORS):
        raise RuntimeError("The document already has an owner")
    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("Expected a finite positive timeout")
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
        yield read_fd, child.stdin.fileno()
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


@contextmanager
def document_session(command, *, env, cwd, timeout=60):
    """Publish the two ends only for the duration of the document."""
    with _session(command, env=env, cwd=cwd, timeout=timeout) as pipes:
        try:
            for name, fd in zip(_DESCRIPTORS, pipes):
                os.environ[name] = str(fd)
            yield
        finally:
            for name in _DESCRIPTORS:
                os.environ.pop(name, None)


def _exchange(rx, tx, packet, deadline):
    """One ordered document-channel POST. Lengths are UTF-16 code units."""
    def wait(reading):
        left = deadline - time.monotonic()
        if left <= 0 or not select.select([rx] if reading else [], [] if reading else [tx],
                                          [], left)[0 if reading else 1]:
            raise TimeoutError("Desktop request timed out")

    def read(size):
        data = bytearray()
        while len(data) < size:
            wait(True)
            try:
                part = os.read(rx, min(size - len(data), 65536))
            except BlockingIOError:
                continue
            if not part:
                raise RuntimeError("Incomplete desktop reply")
            data.extend(part)
        return data

    view = memoryview(packet)
    while view:
        wait(False)
        try:
            sent = os.write(tx, view)
        except BlockingIOError:
            continue
        if not sent:
            raise RuntimeError("Desktop request stopped")
        view = view[sent:]
    status, units = struct.unpack('<2I', read(8))
    if not 100 <= status <= 599 or units > _MAX_UNITS:
        raise RuntimeError("Invalid desktop reply")
    return status, read(2 * units).decode('utf-16le', 'surrogatepass')


@contextmanager
def parent_session(command, *, env, cwd, timeout=60):
    """Yield a private synchronous POST callable without exporting file descriptors.

    The owner selects the allowed endpoints when starting its child. This
    channel never shares an in-flight reply with the document event loop.
    """
    with _session(command, env=env, cwd=cwd, timeout=timeout) as (rx, tx):
        os.set_blocking(rx, False)
        os.set_blocking(tx, False)
        lock = threading.Lock()
        active = True

        def post(path, text):
            nonlocal active
            if not isinstance(path, str) or not isinstance(text, str):
                raise TypeError("Expected a desktop path and text")
            if not path.startswith('/') or len(path) > _MAX_PATH or len(text) > _MAX_UNITS:
                raise ValueError("Invalid desktop request")
            route = path.encode('utf-16le', 'surrogatepass')
            body = text.encode('utf-16le', 'surrogatepass')
            if len(route) > 2 * _MAX_PATH or len(body) > 2 * _MAX_UNITS:
                raise ValueError("Desktop request limit exceeded")
            header = struct.pack('<4I', 1, 0, len(route) // 2, len(body) // 2)
            with lock:
                if not active:
                    raise RuntimeError("Desktop session is closed")
                try:
                    return _exchange(rx, tx, header + route + body, time.monotonic() + timeout)
                except BaseException:
                    # A partial reply cannot be assigned to a subsequent request.
                    active = False
                    raise

        try:
            yield post
        finally:
            with lock:
                active = False
