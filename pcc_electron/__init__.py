from ._program import Program
from ._support import PortableFault, _default_context
_default_program = Program(_default_context)
__version__ = "0.1.0a0"

def clipboardMethodAsync(arg0):
    return _default_program.call("clipboardMethodAsync", arg0)

def clipboardMethodCount():
    return _default_program.call("clipboardMethodCount")

def clipboardMethodLength(arg0):
    return _default_program.call("clipboardMethodLength", arg0)

def clipboardMethodName(arg0):
    return _default_program.call("clipboardMethodName", arg0)

def clipboardMethodSource(arg0):
    return _default_program.call("clipboardMethodSource", arg0)
