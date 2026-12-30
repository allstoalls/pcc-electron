# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_19854d47bc(state, local_t2p_l433_9754cc4ce1_0, local_t2p_l434_82ee72bd7a_1, local_t2p_l435_db9aa165d2_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_19854d47bc"
    if not _by_value:
        local_t2p_l433_9754cc4ce1_0 = local_t2p_l433_9754cc4ce1_0._value if not local_t2p_l433_9754cc4ce1_0._state else local_t2p_l433_9754cc4ce1_0.get()
        local_t2p_l434_82ee72bd7a_1 = local_t2p_l434_82ee72bd7a_1._value if not local_t2p_l434_82ee72bd7a_1._state else local_t2p_l434_82ee72bd7a_1.get()
        local_t2p_l435_db9aa165d2_2 = local_t2p_l435_db9aa165d2_2._value if not local_t2p_l435_db9aa165d2_2._state else local_t2p_l435_db9aa165d2_2.get()
    try:
        value_4 = local_t2p_l433_9754cc4ce1_0
        if value_4:
            value_5 = "t2p-browser-error:"
            value_6 = local_t2p_l434_82ee72bd7a_1
            value_7 = value_6
            value_8 = local_t2p_l435_db9aa165d2_2
            value_9 = value_8
            sys.stdout.write(" ".join([value_5, value_7, value_9]) + "\n")
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
