from ._program import Program
from ._support import PortableFault, _default_context
_default_program = None
__version__ = "0.1.0a0"

def _initialize_default():
    global _default_program
    with _default_context._lock:
        if _default_program is None:
            _default_program = Program(_default_context)
        return _default_program

def clipboardMethodAsync(arg0):
    return _initialize_default().call("clipboardMethodAsync", arg0)

def clipboardMethodCount():
    return _initialize_default().call("clipboardMethodCount")

def clipboardMethodLength(arg0):
    return _initialize_default().call("clipboardMethodLength", arg0)

def clipboardMethodName(arg0):
    return _initialize_default().call("clipboardMethodName", arg0)

def clipboardMethodSource(arg0):
    return _initialize_default().call("clipboardMethodSource", arg0)
