# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    _leaf_result = None
    value_3 = local_t2p_l11_3de17e38ad_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = local_t2p_l12_ce5cecb714_1
    value_6 = value_5
    if math.isnan(value_6):
        value_6 = 0
    elif math.isinf(value_6):
        value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
    else:
        value_6 = int(value_6)
    value_7 = int(value_6) & ((1 << 64) - 1)
    if value_7 < 0 or value_7 >= len(value_4.cells):
        raise PortableFault(1, None)
    value_8 = value_4.cells[value_7]
    value_8 = value_8._value if not value_8._state else value_8.get()
    value_9 = local_t2p_l11_3de17e38ad_0
    if value_9 is None:
        raise PortableFault(1, None)
    value_10 = value_9._value if not value_9._state else value_9.get()
    value_11 = local_t2p_l12_ce5cecb714_1
    value_12 = value_11 + 1.0
    value_13 = value_12
    if math.isnan(value_13):
        value_13 = 0
    elif math.isinf(value_13):
        value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
    else:
        value_13 = int(value_13)
    value_14 = int(value_13) & ((1 << 64) - 1)
    if value_14 < 0 or value_14 >= len(value_10.cells):
        raise PortableFault(1, None)
    value_15 = value_10.cells[value_14]
    value_15 = value_15._value if not value_15._state else value_15.get()
    value_16 = 256.0 * value_15
    value_17 = value_8 + value_16
    value_18 = local_t2p_l11_3de17e38ad_0
    if value_18 is None:
        raise PortableFault(1, None)
    value_19 = value_18._value if not value_18._state else value_18.get()
    value_20 = local_t2p_l12_ce5cecb714_1
    value_21 = value_20 + 2.0
    value_22 = value_21
    if math.isnan(value_22):
        value_22 = 0
    elif math.isinf(value_22):
        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
    else:
        value_22 = int(value_22)
    value_23 = int(value_22) & ((1 << 64) - 1)
    if value_23 < 0 or value_23 >= len(value_19.cells):
        raise PortableFault(1, None)
    value_24 = value_19.cells[value_23]
    value_24 = value_24._value if not value_24._state else value_24.get()
    value_25 = 65536.0 * value_24
    value_26 = value_17 + value_25
    value_27 = local_t2p_l11_3de17e38ad_0
    if value_27 is None:
        raise PortableFault(1, None)
    value_28 = value_27._value if not value_27._state else value_27.get()
    value_29 = local_t2p_l12_ce5cecb714_1
    value_30 = value_29 + 3.0
    value_31 = value_30
    if math.isnan(value_31):
        value_31 = 0
    elif math.isinf(value_31):
        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
    else:
        value_31 = int(value_31)
    value_32 = int(value_31) & ((1 << 64) - 1)
    if value_32 < 0 or value_32 >= len(value_28.cells):
        raise PortableFault(1, None)
    value_33 = value_28.cells[value_32]
    value_33 = value_33._value if not value_33._state else value_33.get()
    value_34 = 16777216.0 * value_33
    value_35 = value_26 + value_34
    _leaf_result = value_35
    return _leaf_result

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_0 = local_t2p_l264_f5e4a8caf5_0._value if not local_t2p_l264_f5e4a8caf5_0._state else local_t2p_l264_f5e4a8caf5_0.get()
        local_t2p_l265_b22032509d_1 = local_t2p_l265_b22032509d_1._value if not local_t2p_l265_b22032509d_1._state else local_t2p_l265_b22032509d_1.get()
        local_t2p_l266_fee92970db_2 = local_t2p_l266_fee92970db_2._value if not local_t2p_l266_fee92970db_2._state else local_t2p_l266_fee92970db_2.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373, unit_211ccd2b3946, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373 = True
    try:
        value_4 = local_t2p_l264_f5e4a8caf5_0
        value_5 = local_t2p_l265_b22032509d_1
        value_6 = local_t2p_l266_fee92970db_2
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a), (state, ))
        value_8 = value_7()
        value_9 = unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443(state, value_4, value_5, value_6, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498(state, local_t2p_l353_e7ab0aad91_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498 = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original main window destruction requires the native PCC-GUI owner", True)
        return None
    except _Return as returned:
        return returned.value
