# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9(state, local_t2p_l45_43479e4ff3_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_eecb66bcf9 = True
    try:
        value_2 = local_t2p_l45_43479e4ff3_0
        state.global_t2p_rt_browser_replay_ts_installOperatio_ec0232d7e0.value = value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c9b9e6218(state, local_t2p_l443_7cdff1acde_0, local_t2p_l444_0c7325cf67_1, local_t2p_l445_8af2c7bced_2, local_t2p_l446_a340583acc_3, local_t2p_l447_55e12650b7_4, local_t2p_l448_5962b1b3fa_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c9b9e6218"
    if not _by_value:
        local_t2p_l443_7cdff1acde_0 = local_t2p_l443_7cdff1acde_0._value if not local_t2p_l443_7cdff1acde_0._state else local_t2p_l443_7cdff1acde_0.get()
        local_t2p_l444_0c7325cf67_1 = local_t2p_l444_0c7325cf67_1._value if not local_t2p_l444_0c7325cf67_1._state else local_t2p_l444_0c7325cf67_1.get()
        local_t2p_l445_8af2c7bced_2 = local_t2p_l445_8af2c7bced_2._value if not local_t2p_l445_8af2c7bced_2._state else local_t2p_l445_8af2c7bced_2.get()
        local_t2p_l446_a340583acc_3 = local_t2p_l446_a340583acc_3._value if not local_t2p_l446_a340583acc_3._state else local_t2p_l446_a340583acc_3.get()
        local_t2p_l447_55e12650b7_4 = local_t2p_l447_55e12650b7_4._value if not local_t2p_l447_55e12650b7_4._state else local_t2p_l447_55e12650b7_4.get()
        local_t2p_l448_5962b1b3fa_5 = local_t2p_l448_5962b1b3fa_5._value if not local_t2p_l448_5962b1b3fa_5._state else local_t2p_l448_5962b1b3fa_5.get()
    try:
        value_7 = local_t2p_l443_7cdff1acde_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7.invoke()
        value_9 = local_t2p_l445_8af2c7bced_2
        value_10 = local_t2p_l445_8af2c7bced_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = value_11 + 1.0
        if value_9 is None:
            raise PortableFault(1, None)
        value_9._value = value_12
        value_9._state = 0
        value_13 = local_t2p_l446_a340583acc_3
        value_14 = local_t2p_l444_0c7325cf67_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
        if value_13 is None:
            raise PortableFault(1, None)
        value_13._value = value_16
        value_13._state = 0
        value_17 = local_t2p_l447_55e12650b7_4
        value_18 = _Vector([], 0)
        local_t2p_l449_a4336b834a_18 = _Cell(value_18)
        value_20 = local_t2p_l449_a4336b834a_18
        value_21 = value_20
        if value_17 is None:
            raise PortableFault(1, None)
        value_17._value = value_21
        value_17._state = 0
        value_22 = local_t2p_l448_5962b1b3fa_5
        value_23 = _Vector([], 0)
        local_t2p_l450_ac16e4845a_23 = _Cell(value_23)
        value_25 = local_t2p_l450_ac16e4845a_23
        value_26 = value_25
        if value_22 is None:
            raise PortableFault(1, None)
        value_22._value = value_26
        value_22._state = 0
        return None
    except _Return as returned:
        return returned.value
