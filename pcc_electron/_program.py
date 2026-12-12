# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_electron import _values as _storage
from pcc_js._support import _Context, _default_context
from pcc_electron.units import clipboard_metadata as unit_3499d1ca0d01
from pcc_js._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    pass

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_electron" in state._packages: return
        if "pcc_electron" in state._package_errors: raise state._package_errors["pcc_electron"]
        initialize_pcc_js(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_electron"] = error
            raise
        state._packages.add("pcc_electron")

class Program:
    def __init__(self, context=None):
        self.context = _Context() if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "clipboardMethodAsync":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_3499d1ca0d01.fn_pcc_electron_semantics_clipboard_metadat_8e46ca2c7a(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodCount":
                if len(args) != 0: raise TypeError('direct function argument count')
                try:
                    value = unit_3499d1ca0d01.fn_pcc_electron_semantics_clipboard_metadat_5759db68c0(state)
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodLength":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_3499d1ca0d01.fn_pcc_electron_semantics_clipboard_metadat_dde32b9a83(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodName":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_3499d1ca0d01.fn_pcc_electron_semantics_clipboard_metadat_0a313f4fc7(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "clipboardMethodSource":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_3499d1ca0d01.fn_pcc_electron_semantics_clipboard_metadat_ec822ac5d4(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
