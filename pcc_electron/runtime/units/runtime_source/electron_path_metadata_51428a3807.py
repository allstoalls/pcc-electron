# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847 = False
def fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847(state):
    "Generated function: fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847"
    global _linked_fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847, unit_4064865d87da
    if not _linked_fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_metadata_c42f35b660 as unit_4064865d87da
        _linked_fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = unit_4064865d87da.Type_t2p_rt_node_path_metadata_ts_NodePathMet_e9dc3e12d7("dirname", "dirname", 1.0, "dirname(path) {\n    validateString(path, 'path');\n    if (path.length === 0)\n      return '.';\n    const hasRoot = StringPrototypeCharCodeAt(path, 0) === CHAR_FORWARD_SLASH;\n    let end = -1;\n    let matchedSlash = true;\n    for (let i = path.length - 1; i >= 1; --i) {\n      if (StringPrototypeCharCodeAt(path, i) === CHAR_FORWARD_SLASH) {\n        if (!matchedSlash) {\n          end = i;\n          break;\n        }\n      } else {\n        // We saw the first non-path separator\n        matchedSlash = false;\n      }\n    }\n\n    if (end === -1)\n      return hasRoot ? '/' : '.';\n    if (hasRoot && end === 1)\n      return '//';\n    return StringPrototypeSlice(path, 0, end);\n  }", False)
                        local_t2p_l45865_42a1e7062c_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45865_42a1e7062c_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_path_metadata_ts_t2p_u74_545c787a47(state):
    "Generated function: fn_t2p_rt_electron_path_metadata_ts_t2p_u74_545c787a47"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_path_metadata_ts_electro_575fcff847(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
