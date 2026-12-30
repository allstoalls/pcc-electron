# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689, unit_51fda80c043a, unit_76da72ea933b, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = [_Cell(item) for item in ("constructor", "on", "once", "emit", "addListener", "removeListener", "removeAllListeners", "off", "eventNames", "listenerCount", "listeners", "rawListeners", "setMaxListeners", "getMaxListeners", "prependListener", "prependOnceListener",)]
        value_4 = _Vector(value_3, 16)
        local_t2p_l123_b768544202_4 = _Cell(value_4)
        value_6 = local_t2p_l123_b768544202_4
        value_7 = value_6
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_2, "Electron Menu EventEmitter prototype", value_7, True)
        local_t2p_l124_90f030d837_8 = value_8
        value_10 = local_t2p_l124_90f030d837_8
        value_11 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb(state, local_t2p_l225_a8efe57cb0_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb = True
    try:
        value_2 = local_t2p_l225_a8efe57cb0_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "submenu", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l226_6c9e9c148d_5 = _Cell(value_5)
        value_7 = local_t2p_l226_6c9e9c148d_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "submenu", True)
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l234_99f8724dff_3 = _Cell(value_3)
        value_5 = local_t2p_l234_99f8724dff_3
        value_6 = value_5
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, local_t2p_l358_0a0b7adb78_2, local_t2p_l359_4d42653e51_3, local_t2p_l360_0fb3d2e78f_4, local_t2p_l361_5f6d7b4964_5, local_t2p_l362_879b73cb89_6, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
        local_t2p_l357_942e417ea2_1 = local_t2p_l357_942e417ea2_1._value if not local_t2p_l357_942e417ea2_1._state else local_t2p_l357_942e417ea2_1.get()
        local_t2p_l358_0a0b7adb78_2 = local_t2p_l358_0a0b7adb78_2._value if not local_t2p_l358_0a0b7adb78_2._state else local_t2p_l358_0a0b7adb78_2.get()
        local_t2p_l359_4d42653e51_3 = local_t2p_l359_4d42653e51_3._value if not local_t2p_l359_4d42653e51_3._state else local_t2p_l359_4d42653e51_3.get()
        local_t2p_l360_0fb3d2e78f_4 = local_t2p_l360_0fb3d2e78f_4._value if not local_t2p_l360_0fb3d2e78f_4._state else local_t2p_l360_0fb3d2e78f_4.get()
        local_t2p_l361_5f6d7b4964_5 = local_t2p_l361_5f6d7b4964_5._value if not local_t2p_l361_5f6d7b4964_5._state else local_t2p_l361_5f6d7b4964_5.get()
        local_t2p_l362_879b73cb89_6 = local_t2p_l362_879b73cb89_6._value if not local_t2p_l362_879b73cb89_6._state else local_t2p_l362_879b73cb89_6.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1 = True
    try:
        value_8 = local_t2p_l357_942e417ea2_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l356_bd67c8ae33_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "frame", True)
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l358_0a0b7adb78_2
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l359_4d42653e51_3
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l360_0fb3d2e78f_4
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l361_5f6d7b4964_5
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l362_879b73cb89_6
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_10, value_14, value_17, value_20, value_23, value_26, value_29], 7)
        local_t2p_l363_609a962c3d_30 = _Cell(value_30)
        value_32 = local_t2p_l363_609a962c3d_30
        value_33 = value_32
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6, unit_5a475095fe6b, unit_628c875e6a60, unit_a3f5c78ce292, unit_bc6881a8b4aa, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6 = True
    try:
        value_3 = local_t2p_l442_981916214f_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "delegate", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l442_981916214f_0
            value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "delegate", True)
            value_8 = local_t2p_l442_981916214f_0
            value_9 = _Cell(value_8)
            def value_10(capture0):
                def invoke():
                    return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64(state, capture0)
                def clone():
                    value_11 = capture0._value if not capture0._state else capture0.get()
                    value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                    value_13 = _Cell(value_12)
                    return value_10(value_13)
                return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64), (state, capture0,))
            value_14 = value_10(value_9)
            value_15 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_7, "menuWillShow", value_14, True)
        else:
            pass
        value_16 = local_t2p_l442_981916214f_0
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "items", True)
        def value_18():
            def invoke(argument0):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4(state, _Cell(argument0))
            def clone():
                return value_18()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4), (state, ))
        value_19 = value_18()
        value_20 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_17, value_19, True)
        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
