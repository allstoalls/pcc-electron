# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb(state, local_t2p_l44_98e87f3811_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_917e8980bb = True
    try:
        value_2 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_8d919565f4
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = local_t2p_l44_98e87f3811_0
        value_5 = value_3.capacity
        try:
            value_3.cells.append(_Cell(value_4))
            value_6 = len(value_3.cells)
            value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
            if value_3.capacity != value_5:
                value_3.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
        local_t2p_l142_7614050236_3 = local_t2p_l142_7614050236_3._value if not local_t2p_l142_7614050236_3._state else local_t2p_l142_7614050236_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb, unit_129b7a1e05cc
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f7ac0dc0cb = True
    try:
        value_5 = local_t2p_l139_5521bc3a57_0
        value_6 = local_t2p_l140_e536a2cffc_1
        value_7 = local_t2p_l141_870182163f_2
        value_8 = local_t2p_l142_7614050236_3
        value_9 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6(state, value_5, value_6, value_7, value_8, False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_4_9fbb9076d6(state, local_t2p_l322_de35ee4485_0, local_t2p_l323_ed570822ba_1, local_t2p_l324_b4cf9a5979_2, local_t2p_l325_70cef00322_3) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_4_9fbb9076d6"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fd0b43b541(state, local_t2p_l442_981916214f_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fd0b43b541"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_serviceChannels_905eeac635(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_serviceChannels_905eeac635"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l1_135d58562b_1 = _Cell(value_1)
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
