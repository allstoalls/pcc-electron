# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_ipc_ts_Handler_798__171d884cad(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f6970635f7473_s48616e646c65725f373938"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_channel_69e36568cd(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

class Type_t2p_rt_electron_main_ipc_ts_JsIpcMain_11_a534ea5907(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f6970635f7473_s4a734970634d61696e5f31313233"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(1)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(2)

    @property
    def _slot_tasks_085154084c(self):
        return self._cell(3)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(4)

class Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f656c656374726f6e5f6d61696e5f6970635f7473_s5461736b5f383435"
    __slots__ = ()

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_3, True)
        local_t2p_l2_2f5406a576_4 = value_4
        value_6 = local_t2p_l2_2f5406a576_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
        value_9 = value_8 == ""
        if value_9:
            value_10 = local_t2p_l0_f2d30b3280_0
            value_11 = "t2p: Electron main native callable metadata missing: " + value_10
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l2_2f5406a576_4
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = local_t2p_l2_2f5406a576_4
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
        value_19 = local_t2p_l2_2f5406a576_4
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
        value_22 = local_t2p_l1_135d58562b_1
        value_23 = _Cell(value_22)
        def value_24(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = value_25.clone() if value_25 is not None else None
                value_27 = _Cell(value_26)
                return value_24(value_27)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201), (state, capture0,))
        value_28 = value_24(value_23)
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_15, value_18, value_21, False, True, value_28, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = False
def fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52 = True
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_2, 0.0, True)
        local_t2p_l4_683efe3e44_3 = value_3
        value_5 = local_t2p_l4_683efe3e44_3
        value_6 = value_5.tag
        value_7 = value_6 == 4
        if value_7:
            value_8 = local_t2p_l4_683efe3e44_3
            if value_8.tag != 4:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            return value_9
        else:
            pass
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-string main IPC keys need their original native protocol", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c(state, local_t2p_l5_b0cb50bf84_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMain_17_53e750654c = True
    try:
        value_2 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_2, True)
        value_4 = _Cell("handle")
        value_5 = _Cell("removeHandler")
        value_6 = _Vector([value_4, value_5], 2)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = value_8
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_3, "Electron ipcMain", value_9, False, True)
        local_t2p_l7_cf2c831fd4_10 = value_10
        value_12 = local_t2p_l7_cf2c831fd4_10
        value_13 = local_t2p_l5_b0cb50bf84_0
        value_14 = _Vector([], 0)
        local_t2p_l8_73d7c64049_14 = _Cell(value_14)
        value_16 = local_t2p_l8_73d7c64049_14
        value_17 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_18 = _Cell(value_18)
        value_20 = local_t2p_l9_48b1474cb7_18
        value_21 = value_20
        value_22 = Type_t2p_rt_electron_main_ipc_ts_JsIpcMain_11_a534ea5907(value_12, value_13, value_17, value_21, True)
        local_t2p_l10_bfb1783f2d_22 = _Cell(value_22)
        value_24 = local_t2p_l10_bfb1783f2d_22
        value_25 = value_24
        local_t2p_l11_3de17e38ad_25 = value_25
        value_27 = local_t2p_l7_cf2c831fd4_10
        value_28 = local_t2p_l11_3de17e38ad_25
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "handle", value_33, True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "handle", value_34, True)
        value_36 = local_t2p_l7_cf2c831fd4_10
        value_37 = local_t2p_l7_cf2c831fd4_10
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l11_3de17e38ad_25
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _Cell(value_45)
                return value_41(value_44, value_46)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1), (state, capture0, capture1,))
        value_47 = value_41(value_38, value_40)
        value_48 = fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, "removeHandler", value_47, True)
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "removeHandler", value_48, True)
        value_50 = local_t2p_l11_3de17e38ad_25
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l15_c11a0aeb31_3 = local_t2p_l15_c11a0aeb31_3._value if not local_t2p_l15_c11a0aeb31_3._state else local_t2p_l15_c11a0aeb31_3.get()
        local_t2p_l16_0ee134e0ea_4 = local_t2p_l16_0ee134e0ea_4._value if not local_t2p_l16_0ee134e0ea_4._state else local_t2p_l16_0ee134e0ea_4.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainEnq_1bc65e89a2 = True
    try:
        value_6 = local_t2p_l12_ce5cecb714_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: IPC main owner is retired", True)
            return None
        else:
            pass
        value_11 = local_t2p_l12_ce5cecb714_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = local_t2p_l13_7c5e0b83ce_1
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l14_1e0578a88a_2
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l15_c11a0aeb31_3
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l16_0ee134e0ea_4
        value_22 = _Cell(value_21)
        value_23 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(0, [value_16, value_18, value_20, value_22])
        value_24 = value_14.capacity
        try:
            value_14.cells.append(_Cell(value_23))
            value_25 = len(value_14.cells)
            value_14.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
            if value_14.capacity != value_24:
                value_14.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainSen_446ccf3e55"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    try:
        value_5 = local_t2p_l20_414de710bd_3
        value_6 = fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, value_5, True)
        local_t2p_l21_5df930dc86_6 = value_6
        value_8 = local_t2p_l17_abcbcd630c_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l18_8601e4b9fd_1
        value_13 = value_12
        value_14 = local_t2p_l19_4c1a73dcb3_2
        value_15 = value_14
        value_16 = local_t2p_l21_5df930dc86_6
        value_17 = value_16
        value_18 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(2, (value_13, value_15, value_17,))
        value_19 = value_11.capacity
        try:
            value_11.cells.append(_Cell(value_18))
            value_20 = len(value_11.cells)
            value_11.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
            if value_11.capacity != value_19:
                value_11.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856(state, local_t2p_l22_ac72df1520_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856, unit_15889def3e77, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMessageWri_e26295e856 = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, value_2, True)
        value_4 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_3, True)
        local_t2p_l23_70c7383ef8_4 = value_4
        value_6 = local_t2p_l23_70c7383ef8_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_10, "An object could not be cloned.", True)
            raise _Thrown("_exception_e18b50ad06c684", value_11, True)
        else:
            pass
        value_12 = local_t2p_l23_70c7383ef8_4
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        raise _Return(value_14)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = False
def fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e(state, local_t2p_l24_80c640f929_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsArray_3761_82c08f1c0e = True
    try:
        value_2 = local_t2p_l24_80c640f929_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = False
def fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
        local_t2p_l29_4c5d1997b2_4 = local_t2p_l29_4c5d1997b2_4._value if not local_t2p_l29_4c5d1997b2_4._state else local_t2p_l29_4c5d1997b2_4.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550, unit_15889def3e77, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550 = True
    try:
        value_6 = local_t2p_l29_4c5d1997b2_4
        value_7 = value_6 == ""
        if value_7:
            value_9 = local_t2p_l28_fa5f01525c_3
            value_8 = value_9
        else:
            value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_8 = value_10
        value_11 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_8, True)
        local_t2p_l30_f4b3324412_11 = value_11
        value_13 = local_t2p_l30_f4b3324412_11
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = not (value_15)
        if value_16:
            value_17 = local_t2p_l25_e68f9c066f_0
            value_18 = local_t2p_l26_3953cfda15_1
            value_19 = local_t2p_l27_bbe1d21ecf_2
            value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_21 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_17, value_18, value_19, value_20, "Error: An object could not be cloned.", True)
            return None
        else:
            pass
        value_22 = local_t2p_l25_e68f9c066f_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
        value_25 = value_24
        if value_24:
            value_26 = local_t2p_l26_3953cfda15_1
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            value_25 = value_28
        if value_25:
            value_29 = local_t2p_l25_e68f9c066f_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = local_t2p_l26_3953cfda15_1
            value_34 = value_33
            value_35 = local_t2p_l27_bbe1d21ecf_2
            value_36 = value_35
            value_37 = local_t2p_l30_f4b3324412_11
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
            value_40 = value_39
            value_41 = local_t2p_l29_4c5d1997b2_4
            value_42 = value_41
            value_43 = Type_t2p_rt_electron_main_ipc_ts_Task_845____e26f84cc7d(1, (value_34, value_36, value_40, value_42,))
            value_44 = value_32.capacity
            try:
                value_32.cells.append(_Cell(value_43))
                value_45 = len(value_32.cells)
                value_32.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                if value_32.capacity != value_44:
                    value_32.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = False
def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, local_t2p_l31_c45a39a612_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e, unit_536a46dafb24
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e:
        from pcc_electron.runtime.units.runtime_source import electron_ipc_a463f69fea as unit_536a46dafb24
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e = True
    try:
        value_2 = local_t2p_l31_c45a39a612_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        value_5 = not (value_4)
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l31_c45a39a612_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_13 == 0.0
            value_6 = value_14
        if value_6:
            return False
        else:
            pass
        value_15 = local_t2p_l31_c45a39a612_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = 0.0
        if math.isnan(value_19):
            value_19 = 0
        elif math.isinf(value_19):
            value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
        else:
            value_19 = int(value_19)
        value_20 = int(value_19) & ((1 << 64) - 1)
        if value_20 < 0 or value_20 >= len(value_18.cells):
            raise PortableFault(1, None)
        value_21 = value_18.cells[value_20]
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = _storage._copy_a609ec23d283f6(value_21, False)
        local_t2p_l32_adacdc6612_22 = value_22
        value_24 = _Vector([], 0)
        local_t2p_l33_2273933e52_24 = _Cell(value_24)
        value_26 = local_t2p_l33_2273933e52_24
        value_27 = value_26
        local_t2p_l34_ff37ecc8ca_27 = value_27
        local_t2p_l35_b2aa569bbd_28 = 1.0
        while True:
            value_30 = local_t2p_l35_b2aa569bbd_28
            value_31 = local_t2p_l31_c45a39a612_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = len(value_34.cells)
            value_36 = int(value_35) & ((1 << 64) - 1)
            value_37 = float(value_36)
            value_38 = value_30 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l34_ff37ecc8ca_27
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l31_c45a39a612_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l35_b2aa569bbd_28
                value_47 = value_46
                if math.isnan(value_47):
                    value_47 = 0
                elif math.isinf(value_47):
                    value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                else:
                    value_47 = int(value_47)
                value_48 = int(value_47) & ((1 << 64) - 1)
                if value_48 < 0 or value_48 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_49 = value_45.cells[value_48]
                value_49 = value_49._value if not value_49._state else value_49.get()
                value_50 = _storage._copy_a609ec23d283f6(value_49, False)
                value_51 = value_41.capacity
                try:
                    value_41.cells.append(_Cell(value_50))
                    value_52 = len(value_41.cells)
                    value_41.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_41.capacity != value_51:
                        value_41.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_53 = local_t2p_l35_b2aa569bbd_28
                value_54 = value_53 + 1.0
                local_t2p_l35_b2aa569bbd_28 = value_54
            except _Continue:
                continue
            except _Break:
                break
        value_55 = None
        try:
            value_57 = local_t2p_l31_c45a39a612_0
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_56 = value_58
        except PortableFault as value_59:
            value_55 = value_59
            value_56 = None
        value_60 = local_t2p_l34_ff37ecc8ca_27
        if value_55 is not None:
            raise value_55
        value_56._cell(3).value = value_60
        value_61 = local_t2p_l32_adacdc6612_22
        value_62 = _storage._read_tag_a609ec23d283f6(value_61, None)
        value_63 = value_62 == 1
        if value_63:
            value_64 = local_t2p_l32_adacdc6612_22
            if value_64.tag != 1:
                raise PortableFault(1, None)
            value_65 = (value_64._payload[0] if type(value_64._payload) is tuple else value_64._payload[0].get())
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
            if value_67:
                value_68 = local_t2p_l32_adacdc6612_22
                if value_68.tag != 1:
                    raise PortableFault(1, None)
                value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
                value_70 = local_t2p_l32_adacdc6612_22
                if value_70.tag != 1:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[1] if type(value_70._payload) is tuple else value_70._payload[1].get())
                value_72 = local_t2p_l32_adacdc6612_22
                if value_72.tag != 1:
                    raise PortableFault(1, None)
                value_73 = (value_72._payload[2] if type(value_72._payload) is tuple else value_72._payload[2].get())
                value_74 = local_t2p_l32_adacdc6612_22
                if value_74.tag != 1:
                    raise PortableFault(1, None)
                value_75 = (value_74._payload[3] if type(value_74._payload) is tuple else value_74._payload[3].get())
                value_76 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, value_69, value_71, value_73, value_75, True)
            else:
                pass
            return True
        else:
            pass
        value_77 = local_t2p_l32_adacdc6612_22
        value_78 = _storage._read_tag_a609ec23d283f6(value_77, None)
        value_79 = value_78 == 2
        if value_79:
            value_80 = local_t2p_l32_adacdc6612_22
            if value_80.tag != 2:
                raise PortableFault(1, None)
            value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[6].get() if value_82._addressed & (1 << 6) else value_82._fields[6])
            if value_83:
                value_84 = local_t2p_l32_adacdc6612_22
                if value_84.tag != 2:
                    raise PortableFault(1, None)
                value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
                value_86 = local_t2p_l32_adacdc6612_22
                if value_86.tag != 2:
                    raise PortableFault(1, None)
                value_87 = (value_86._payload[1] if type(value_86._payload) is tuple else value_86._payload[1].get())
                value_88 = local_t2p_l32_adacdc6612_22
                if value_88.tag != 2:
                    raise PortableFault(1, None)
                value_89 = (value_88._payload[2] if type(value_88._payload) is tuple else value_88._payload[2].get())
                value_90 = unit_536a46dafb24.fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, value_85, value_87, value_89, True)
            else:
                pass
            return True
        else:
            pass
        value_91 = local_t2p_l32_adacdc6612_22
        value_92 = _storage._read_tag_a609ec23d283f6(value_91, None)
        value_93 = value_92 == 0
        if value_93:
            value_94 = local_t2p_l32_adacdc6612_22
            if value_94.tag != 0:
                raise PortableFault(1, None)
            value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
            if value_97:
                value_98 = local_t2p_l31_c45a39a612_0
                value_99 = local_t2p_l32_adacdc6612_22
                if value_99.tag != 0:
                    raise PortableFault(1, None)
                value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
                value_101 = local_t2p_l32_adacdc6612_22
                if value_101.tag != 0:
                    raise PortableFault(1, None)
                value_102 = (value_101._payload[1] if type(value_101._payload) is tuple else value_101._payload[1].get())
                value_103 = local_t2p_l32_adacdc6612_22
                if value_103.tag != 0:
                    raise PortableFault(1, None)
                value_104 = (value_103._payload[2] if type(value_103._payload) is tuple else value_103._payload[2].get())
                value_105 = local_t2p_l32_adacdc6612_22
                if value_105.tag != 0:
                    raise PortableFault(1, None)
                value_106 = (value_105._payload[3] if type(value_105._payload) is tuple else value_105._payload[3].get())
                value_107 = fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, value_98, value_100, value_102, value_104, value_106, True)
            else:
                pass
            return True
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_invoke_4804__6f779748a6"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l38_1ba6fabe56_2 = local_t2p_l38_1ba6fabe56_2._value if not local_t2p_l38_1ba6fabe56_2._state else local_t2p_l38_1ba6fabe56_2.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
        local_t2p_l40_8779ef86a9_4 = local_t2p_l40_8779ef86a9_4._value if not local_t2p_l40_8779ef86a9_4._state else local_t2p_l40_8779ef86a9_4.get()
    try:
        value_6 = local_t2p_l36_817f2a98e4_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = local_t2p_l36_817f2a98e4_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l37_91a9f6584d_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l38_1ba6fabe56_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l39_f5e4bdac94_3
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l40_8779ef86a9_4
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2, capture3, capture4):
            def invoke():
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7(state, capture0, capture1, capture2, capture3, capture4)
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                value_31 = capture4._value if not capture4._state else capture4.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                return value_21(value_23, value_25, value_27, value_30, value_33)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_21(value_12, value_14, value_16, value_18, value_20)
        if value_10 is None:
            raise PortableFault(1, None)
        value_35 = value_10.invoke(value_34)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = False
def fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, local_t2p_l41_2e65edf862_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7 = True
    try:
        value_2 = local_t2p_l41_2e65edf862_0
        value_3 = _Cell(value_2)
        def value_4(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_5 = capture0._value if not capture0._state else capture0.get()
                value_6 = value_5.clone() if value_5 is not None else None
                value_7 = _Cell(value_6)
                return value_4(value_7)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8), (state, capture0,))
        value_8 = value_4(value_3)
        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79(state, local_t2p_l42_cf6373f4d7_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_jsIpcMainRet_8e18163d79"
    if not _by_value:
        local_t2p_l42_cf6373f4d7_0 = local_t2p_l42_cf6373f4d7_0._value if not local_t2p_l42_cf6373f4d7_0._state else local_t2p_l42_cf6373f4d7_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l42_cf6373f4d7_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(4).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l42_cf6373f4d7_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_12 = _Cell(value_12)
        value_14 = local_t2p_l43_afdf41e8b9_12
        value_15 = value_14
        if value_7 is not None:
            raise value_7
        value_8._cell(2).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l42_cf6373f4d7_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = _Vector([], 0)
        local_t2p_l44_98e87f3811_21 = _Cell(value_21)
        value_23 = local_t2p_l44_98e87f3811_21
        value_24 = value_23
        if value_16 is not None:
            raise value_16
        value_17._cell(3).value = value_24
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_8de76c5201"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
        local_t2p_l48_6e13c3f6c3_3 = local_t2p_l48_6e13c3f6c3_3._value if not local_t2p_l48_6e13c3f6c3_3._state else local_t2p_l48_6e13c3f6c3_3.get()
        local_t2p_l49_dfa465f779_4 = local_t2p_l49_dfa465f779_4._value if not local_t2p_l49_dfa465f779_4._state else local_t2p_l49_dfa465f779_4.get()
    try:
        value_6 = local_t2p_l45_43479e4ff3_0
        value_7 = local_t2p_l48_6e13c3f6c3_3
        value_8 = local_t2p_l49_dfa465f779_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l52_4223434bf1_2 = local_t2p_l52_4223434bf1_2._value if not local_t2p_l52_4223434bf1_2._state else local_t2p_l52_4223434bf1_2.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_b58750f4bc = True
    try:
        value_4 = local_t2p_l52_4223434bf1_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 1.0, True)
        local_t2p_l53_5fc9cb59f5_5 = value_5
        value_7 = local_t2p_l53_5fc9cb59f5_5
        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_7, True)
        value_9 = not (value_8)
        if value_9:
            value_10 = local_t2p_l53_5fc9cb59f5_5
            value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
            value_12 = "Expected handler to be a function, but found type '" + value_11
            value_13 = value_12 + "'"
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13, True)
            raise _Return(value_14)
        else:
            pass
        value_15 = local_t2p_l52_4223434bf1_2
        value_16 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_15, True)
        local_t2p_l54_0591951947_16 = value_16
        local_t2p_l55_88de113ff7_17 = 0.0
        while True:
            value_19 = local_t2p_l55_88de113ff7_17
            value_20 = local_t2p_l50_a93244f920_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_19 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l50_a93244f920_0
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l55_88de113ff7_17
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                value_39 = local_t2p_l54_0591951947_16
                value_40 = value_38 == value_39
                if value_40:
                    value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                    value_42 = local_t2p_l54_0591951947_16
                    value_43 = "Attempted to register a second handler for '" + value_42
                    value_44 = value_43 + "'"
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_41, value_44, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_45, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l55_88de113ff7_17
                value_47 = value_46 + 1.0
                local_t2p_l55_88de113ff7_17 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = local_t2p_l50_a93244f920_0
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = local_t2p_l54_0591951947_16
        value_53 = local_t2p_l53_5fc9cb59f5_5
        value_54 = Type_t2p_rt_electron_main_ipc_ts_Handler_798__171d884cad(value_52, value_53)
        local_t2p_l56_3eec12e389_54 = _Cell(value_54)
        value_56 = local_t2p_l56_3eec12e389_54
        value_57 = value_56
        value_58 = value_51.capacity
        try:
            value_51.cells.append(_Cell(value_57))
            value_59 = len(value_51.cells)
            value_51.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
            if value_51.capacity != value_58:
                value_51.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_60)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1"
    if not _by_value:
        local_t2p_l57_b6d032597d_0 = local_t2p_l57_b6d032597d_0._value if not local_t2p_l57_b6d032597d_0._state else local_t2p_l57_b6d032597d_0.get()
        local_t2p_l58_6c79e4146d_1 = local_t2p_l58_6c79e4146d_1._value if not local_t2p_l58_6c79e4146d_1._state else local_t2p_l58_6c79e4146d_1.get()
        local_t2p_l59_1390630493_2 = local_t2p_l59_1390630493_2._value if not local_t2p_l59_1390630493_2._state else local_t2p_l59_1390630493_2.get()
        local_t2p_l60_9f8a8b22eb_3 = local_t2p_l60_9f8a8b22eb_3._value if not local_t2p_l60_9f8a8b22eb_3._state else local_t2p_l60_9f8a8b22eb_3.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_f1d970c4a1 = True
    try:
        value_5 = local_t2p_l59_1390630493_2
        value_6 = local_t2p_l57_b6d032597d_0
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: borrowed ipcMain.removeHandler needs its native receiver protocol", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l60_9f8a8b22eb_3
        value_11 = fn_t2p_rt_electron_main_ipc_ts_channel_1572_39c9fd4c52(state, value_10, True)
        local_t2p_l61_2f58a2b6a6_11 = value_11
        value_13 = _Vector([], 0)
        local_t2p_l62_b3013a9588_13 = _Cell(value_13)
        value_15 = local_t2p_l62_b3013a9588_13
        value_16 = value_15
        local_t2p_l63_db453540ac_16 = value_16
        local_t2p_l64_adcd6ff785_17 = 0.0
        while True:
            value_19 = local_t2p_l64_adcd6ff785_17
            value_20 = local_t2p_l58_6c79e4146d_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_19 < value_26
            value_28 = value_27
            if not value_28:
                break
            try:
                value_29 = local_t2p_l58_6c79e4146d_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l64_adcd6ff785_17
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                value_39 = local_t2p_l61_2f58a2b6a6_11
                value_40 = value_38 != value_39
                if value_40:
                    value_41 = local_t2p_l63_db453540ac_16
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41._value if not value_41._state else value_41.get()
                    value_43 = local_t2p_l58_6c79e4146d_1
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = local_t2p_l64_adcd6ff785_17
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_50 = value_46.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    value_51 = value_42.capacity
                    try:
                        value_42.cells.append(_Cell(value_50))
                        value_52 = len(value_42.cells)
                        value_42.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                        if value_42.capacity != value_51:
                            value_42.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_53 = local_t2p_l64_adcd6ff785_17
                value_54 = value_53 + 1.0
                local_t2p_l64_adcd6ff785_17 = value_54
            except _Continue:
                continue
            except _Break:
                break
        value_55 = None
        try:
            value_57 = local_t2p_l58_6c79e4146d_1
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_56 = value_58
        except PortableFault as value_59:
            value_55 = value_59
            value_56 = None
        value_60 = local_t2p_l63_db453540ac_16
        if value_55 is not None:
            raise value_55
        value_56._cell(2).value = value_60
        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l67_c324e1f797_2 = local_t2p_l67_c324e1f797_2._value if not local_t2p_l67_c324e1f797_2._state else local_t2p_l67_c324e1f797_2.get()
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f = True
    try:
        value_5 = None
        try:
            try:
                value_7 = local_t2p_l65_f9c133897b_0
                value_8 = local_t2p_l66_5e235f308e_1
                value_9 = local_t2p_l67_c324e1f797_2
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = local_t2p_l68_7c1e8a52bd_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_7, value_8, value_11, value_13, "", True)
            except _Thrown as value_6:
                if value_6.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l69_b7c6e616fa_14 = _Cell(value_6.value)
                    value_16 = local_t2p_l65_f9c133897b_0
                    value_17 = local_t2p_l66_5e235f308e_1
                    value_18 = local_t2p_l67_c324e1f797_2
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18._value if not value_18._state else value_18.get()
                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_22 = local_t2p_l69_b7c6e616fa_14._value if not local_t2p_l69_b7c6e616fa_14._state else local_t2p_l69_b7c6e616fa_14.get()
                    value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_22, True)
                    value_24 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_16, value_17, value_20, value_21, value_23, True)
                else:
                    raise
        except BaseException as value_6:
            value_5 = value_6
        if not isinstance(value_5, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_5):
                    pass
            except BaseException as value_6:
                value_5 = value_6
        if value_5 is not None:
            raise value_5
        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_25)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
        local_t2p_l72_8a8b358134_2 = local_t2p_l72_8a8b358134_2._value if not local_t2p_l72_8a8b358134_2._state else local_t2p_l72_8a8b358134_2.get()
        local_t2p_l73_0c46b7f83c_3 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
    try:
        value_5 = local_t2p_l70_df915044d4_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l70_df915044d4_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l71_410ee583b3_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l72_8a8b358134_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l73_0c46b7f83c_3
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3):
            def invoke():
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f(state, capture0, capture1, capture2, capture3)
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                value_25 = capture3._value if not capture3._state else capture3.get()
                value_26 = _Cell(value_25)
                return value_18(value_20, value_22, value_24, value_26)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_a08a940b0f), (state, capture0, capture1, capture2, capture3,))
        value_27 = value_18(value_11, value_13, value_15, value_17)
        if value_9 is None:
            raise PortableFault(1, None)
        value_28 = value_9.invoke(value_27)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2 = True
    try:
        value_5 = local_t2p_l74_dfd2936577_0
        value_6 = local_t2p_l75_8904cfc5f1_1
        value_7 = local_t2p_l76_7abea40ec6_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_11 = local_t2p_l77_93acd82ba8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_12, True)
        value_14 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_5, value_6, value_9, value_10, value_13, True)
        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
        local_t2p_l79_e582939d8a_1 = local_t2p_l79_e582939d8a_1._value if not local_t2p_l79_e582939d8a_1._state else local_t2p_l79_e582939d8a_1.get()
        local_t2p_l80_57d75c6e32_2 = local_t2p_l80_57d75c6e32_2._value if not local_t2p_l80_57d75c6e32_2._state else local_t2p_l80_57d75c6e32_2.get()
        local_t2p_l81_ac80d6242e_3 = local_t2p_l81_ac80d6242e_3._value if not local_t2p_l81_ac80d6242e_3._state else local_t2p_l81_ac80d6242e_3.get()
    try:
        value_5 = local_t2p_l78_74f2c69a00_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l78_74f2c69a00_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l79_e582939d8a_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l80_57d75c6e32_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l81_ac80d6242e_3
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3):
            def invoke():
                return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2(state, capture0, capture1, capture2, capture3)
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                value_25 = capture3._value if not capture3._state else capture3.get()
                value_26 = _Cell(value_25)
                return value_18(value_20, value_22, value_24, value_26)
            return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e0a93c7e2), (state, capture0, capture1, capture2, capture3,))
        value_27 = value_18(value_11, value_13, value_15, value_17)
        if value_9 is None:
            raise PortableFault(1, None)
        value_28 = value_9.invoke(value_27)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l84_b80febd6a6_2 = local_t2p_l84_b80febd6a6_2._value if not local_t2p_l84_b80febd6a6_2._state else local_t2p_l84_b80febd6a6_2.get()
        local_t2p_l85_d19e62c43f_3 = local_t2p_l85_d19e62c43f_3._value if not local_t2p_l85_d19e62c43f_3._state else local_t2p_l85_d19e62c43f_3.get()
        local_t2p_l86_e42fdd540d_4 = local_t2p_l86_e42fdd540d_4._value if not local_t2p_l86_e42fdd540d_4._state else local_t2p_l86_e42fdd540d_4.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7, unit_15889def3e77, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_3e7ce436c7 = True
    try:
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l87_b8501ed3b0_6 = _Cell(value_6)
        local_t2p_l88_53a4f681e3_7 = 0.0
        while True:
            value_9 = local_t2p_l88_53a4f681e3_7
            value_10 = local_t2p_l82_620cd159b2_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l82_620cd159b2_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l88_53a4f681e3_7
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = local_t2p_l84_b80febd6a6_2
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                value_32 = value_28 == value_31
                if value_32:
                    value_33 = local_t2p_l82_620cd159b2_0
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l88_53a4f681e3_7
                    value_38 = value_37
                    if math.isnan(value_38):
                        value_38 = 0
                    elif math.isinf(value_38):
                        value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                    else:
                        value_38 = int(value_38)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    if value_39 < 0 or value_39 >= len(value_36.cells):
                        raise PortableFault(1, None)
                    value_40 = value_36.cells[value_39]
                    value_40 = value_40._value if not value_40._state else value_40.get()
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                    local_t2p_l87_b8501ed3b0_6._value = value_42
                    local_t2p_l87_b8501ed3b0_6._state = 0
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l88_53a4f681e3_7
                value_44 = value_43 + 1.0
                local_t2p_l88_53a4f681e3_7 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l87_b8501ed3b0_6._value if not local_t2p_l87_b8501ed3b0_6._state else local_t2p_l87_b8501ed3b0_6.get()
        value_46 = value_45.tag
        value_47 = value_46 == 0
        if value_47:
            value_48 = local_t2p_l82_620cd159b2_0
            value_49 = local_t2p_l83_8862fa430a_1
            value_50 = local_t2p_l84_b80febd6a6_2
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
            value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_54 = local_t2p_l84_b80febd6a6_2
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
            value_57 = "Error: No handler registered for '" + value_56
            value_58 = value_57 + "'"
            value_59 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_48, value_49, value_52, value_53, value_58, True)
            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_60)
        else:
            pass
        value_61 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_61, True)
        value_63 = _Cell("sender")
        value_64 = _Cell("senderFrame")
        value_65 = _Vector([value_63, value_64], 2)
        local_t2p_l89_8ab40717a2_65 = _Cell(value_65)
        value_67 = local_t2p_l89_8ab40717a2_65
        value_68 = value_67
        value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_62, "Electron IpcMainInvokeEvent", value_68, False, True)
        local_t2p_l90_7eadb0def4_69 = value_69
        value_71 = local_t2p_l90_7eadb0def4_69
        value_72 = local_t2p_l85_d19e62c43f_3
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "sender", value_72, True)
        value_74 = local_t2p_l90_7eadb0def4_69
        value_75 = local_t2p_l86_e42fdd540d_4
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, "senderFrame", value_75, True)
        value_77 = local_t2p_l84_b80febd6a6_2
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
        value_80 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_79, True)
        local_t2p_l91_73f9084c56_80 = value_80
        value_82 = local_t2p_l90_7eadb0def4_69
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_83], 1)
        local_t2p_l92_887e886a3b_84 = _Cell(value_84)
        value_86 = local_t2p_l92_887e886a3b_84
        value_87 = value_86
        local_t2p_l93_bae8f70828_87 = value_87
        local_t2p_l94_457d2acd90_88 = 0.0
        while True:
            value_90 = local_t2p_l94_457d2acd90_88
            value_91 = local_t2p_l91_73f9084c56_80
            value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_91, True)
            value_93 = value_90 < value_92
            value_94 = value_93
            if not value_94:
                break
            try:
                value_95 = local_t2p_l93_bae8f70828_87
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = local_t2p_l91_73f9084c56_80
                value_98 = local_t2p_l94_457d2acd90_88
                value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_97, value_98, True)
                value_100 = value_96.capacity
                try:
                    value_96.cells.append(_Cell(value_99))
                    value_101 = len(value_96.cells)
                    value_96.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                    if value_96.capacity != value_100:
                        value_96.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l94_457d2acd90_88
                value_103 = value_102 + 1.0
                local_t2p_l94_457d2acd90_88 = value_103
            except _Continue:
                continue
            except _Break:
                break
        value_104 = None
        try:
            try:
                value_106 = local_t2p_l87_b8501ed3b0_6._value if not local_t2p_l87_b8501ed3b0_6._state else local_t2p_l87_b8501ed3b0_6.get()
                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_108 = local_t2p_l93_bae8f70828_87
                value_109 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_106, value_107, value_108, True)
                local_t2p_l95_83189293b8_109 = value_109
                value_111 = local_t2p_l95_83189293b8_109
                value_112 = local_t2p_l82_620cd159b2_0
                value_113 = _Cell(value_112)
                value_114 = local_t2p_l83_8862fa430a_1
                value_115 = _Cell(value_114)
                value_116 = local_t2p_l84_b80febd6a6_2
                value_117 = _Cell(value_116)
                def value_118(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_119 = capture0._value if not capture0._state else capture0.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture1._value if not capture1._state else capture1.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture2._value if not capture2._state else capture2.get()
                        value_124 = _Cell(value_123)
                        return value_118(value_120, value_122, value_124)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_04abe7b07b), (state, capture0, capture1, capture2,))
                value_125 = value_118(value_113, value_115, value_117)
                value_126 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_125, True)
                value_127 = local_t2p_l82_620cd159b2_0
                value_128 = _Cell(value_127)
                value_129 = local_t2p_l83_8862fa430a_1
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l84_b80febd6a6_2
                value_132 = _Cell(value_131)
                def value_133(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_134 = capture0._value if not capture0._state else capture0.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture1._value if not capture1._state else capture1.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture2._value if not capture2._state else capture2.get()
                        value_139 = _Cell(value_138)
                        return value_133(value_135, value_137, value_139)
                    return _Function(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea, invoke, clone, state._function_code(fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_24faa722ea), (state, capture0, capture1, capture2,))
                value_140 = value_133(value_128, value_130, value_132)
                value_141 = fn_t2p_rt_electron_main_ipc_ts_jsMainReacti_c64889c0c7(state, value_140, True)
                value_142 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_111, value_126, value_141, True)
            except _Thrown as value_105:
                if value_105.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l96_15cb31a92e_142 = _Cell(value_105.value)
                    value_144 = local_t2p_l82_620cd159b2_0
                    value_145 = local_t2p_l83_8862fa430a_1
                    value_146 = local_t2p_l84_b80febd6a6_2
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146._value if not value_146._state else value_146.get()
                    value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
                    value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    value_150 = local_t2p_l96_15cb31a92e_142._value if not local_t2p_l96_15cb31a92e_142._state else local_t2p_l96_15cb31a92e_142.get()
                    value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_150, True)
                    value_152 = fn_t2p_rt_electron_main_ipc_ts_reply_3827___7c311a7550(state, value_144, value_145, value_148, value_149, value_151, True)
                else:
                    raise
        except BaseException as value_105:
            value_104 = value_105
        if not isinstance(value_104, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_104):
                    pass
            except BaseException as value_105:
                value_104 = value_105
        if value_104 is not None:
            raise value_104
        value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_153)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = False
def fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1, local_t2p_l99_92f082e013_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
        local_t2p_l99_92f082e013_2 = local_t2p_l99_92f082e013_2._value if not local_t2p_l99_92f082e013_2._state else local_t2p_l99_92f082e013_2.get()
    global _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_ipc_ts_t2p_static_f_fb98ba5ac8 = True
    try:
        value_4 = local_t2p_l97_710aa6b62f_0
        value_5 = local_t2p_l99_92f082e013_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_6 = value_4.invoke(value_5)
        value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
