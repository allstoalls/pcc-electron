# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4a73497063526571756573745f363330"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_channel_69e36568cd(self):
        return self._cell(1)

    @property
    def _slot_arguments_b192017da4(self):
        return self._cell(2)

class Type_t2p_rt_electron_ipc_ts_Pending_708____7682936b1e(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s50656e64696e675f373038"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_capability_38a5be91af(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

class Type_t2p_rt_electron_ipc_ts_Listener_791____135e198b35(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4c697374656e65725f373931"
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

class Type_t2p_rt_electron_ipc_ts_JsIpcRenderer_851_ad7eaee5f1(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6970635f7473_s4a7349706352656e64657265725f383531"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(3)

    @property
    def _slot_listeners_0353e1fbeb(self):
        return self._cell(4)

    @property
    def _slot_send_27ce1d1bf4(self):
        return self._cell(5)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(6)

_linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7 = False
def fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_2, 0.0, True)
        local_t2p_l1_135d58562b_3 = value_3
        value_5 = local_t2p_l1_135d58562b_3
        value_6 = value_5.tag
        value_7 = value_6 != 4
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer channel conversion needs original native argument evidence", True)
            return ""
        else:
            pass
        value_9 = local_t2p_l1_135d58562b_3
        if value_9.tag != 4:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = False
def fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = True
    try:
        value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3, True)
        value_5 = _Cell("invoke")
        value_6 = _Cell("on")
        value_7 = _Cell("removeListener")
        value_8 = _Vector([value_5, value_6, value_7], 3)
        local_t2p_l4_683efe3e44_8 = _Cell(value_8)
        value_10 = local_t2p_l4_683efe3e44_8
        value_11 = value_10
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_4, "Electron ipcRenderer", value_11, False, True)
        local_t2p_l5_b0cb50bf84_12 = value_12
        value_14 = local_t2p_l5_b0cb50bf84_12
        value_15 = local_t2p_l2_2f5406a576_0
        value_16 = _Vector([], 0)
        local_t2p_l6_67104717c4_16 = _Cell(value_16)
        value_18 = local_t2p_l6_67104717c4_16
        value_19 = value_18
        value_20 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_20 = _Cell(value_20)
        value_22 = local_t2p_l7_cf2c831fd4_20
        value_23 = value_22
        value_24 = local_t2p_l3_4724bf89c3_1
        value_25 = Type_t2p_rt_electron_ipc_ts_JsIpcRenderer_851_ad7eaee5f1(value_14, value_15, 0.0, value_19, value_23, value_24, True)
        local_t2p_l8_73d7c64049_25 = _Cell(value_25)
        value_27 = local_t2p_l8_73d7c64049_25
        value_28 = value_27
        local_t2p_l9_48b1474cb7_28 = value_28
        value_30 = local_t2p_l5_b0cb50bf84_12
        value_31 = local_t2p_l9_48b1474cb7_28
        value_32 = _Cell(value_31)
        def value_33(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _Cell(value_34)
                return value_33(value_35)
            return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99), (state, capture0,))
        value_36 = value_33(value_32)
        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "invoke", 1.0, value_36, True)
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "invoke", value_37, True)
        value_39 = local_t2p_l5_b0cb50bf84_12
        value_40 = local_t2p_l9_48b1474cb7_28
        value_41 = _Cell(value_40)
        def value_42(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _Cell(value_43)
                return value_42(value_44)
            return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706), (state, capture0,))
        value_45 = value_42(value_41)
        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "addListener", 2.0, value_45, True)
        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_39, "on", value_46, True)
        value_48 = local_t2p_l5_b0cb50bf84_12
        value_49 = local_t2p_l9_48b1474cb7_28
        value_50 = _Cell(value_49)
        def value_51(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _Cell(value_52)
                return value_51(value_53)
            return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c), (state, capture0,))
        value_54 = value_51(value_50)
        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "removeListener", 2.0, value_54, True)
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_48, "removeListener", value_55, True)
        value_57 = local_t2p_l9_48b1474cb7_28
        return value_57
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = False
def fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = True
    try:
        value_5 = local_t2p_l10_bfb1783f2d_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer completion after owner retirement", True)
            return None
        else:
            pass
        local_t2p_l14_1e0578a88a_9 = 0.0
        while True:
            value_11 = local_t2p_l14_1e0578a88a_9
            value_12 = local_t2p_l10_bfb1783f2d_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_11 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l10_bfb1783f2d_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l14_1e0578a88a_9
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                local_t2p_l15_c11a0aeb31_28 = value_28
                value_30 = local_t2p_l15_c11a0aeb31_28
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                value_35 = local_t2p_l11_3de17e38ad_1
                value_36 = value_34 == value_35
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l15_c11a0aeb31_28
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                    value_37 = value_40
                if value_37:
                    value_41 = None
                    try:
                        value_43 = local_t2p_l15_c11a0aeb31_28
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_42 = value_44
                    except PortableFault as value_45:
                        value_41 = value_45
                        value_42 = None
                    if value_41 is not None:
                        raise value_41
                    value_42._cell(2).value = False
                    value_46 = _Vector([], 0)
                    local_t2p_l16_0ee134e0ea_46 = _Cell(value_46)
                    value_48 = local_t2p_l16_0ee134e0ea_46
                    value_49 = value_48
                    local_t2p_l17_abcbcd630c_49 = value_49
                    local_t2p_l18_8601e4b9fd_50 = 0.0
                    while True:
                        value_52 = local_t2p_l18_8601e4b9fd_50
                        value_53 = local_t2p_l10_bfb1783f2d_0
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53._value if not value_53._state else value_53.get()
                        value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = len(value_56.cells)
                        value_58 = int(value_57) & ((1 << 64) - 1)
                        value_59 = float(value_58)
                        value_60 = value_52 < value_59
                        value_61 = value_60
                        if not value_61:
                            break
                        try:
                            value_62 = local_t2p_l10_bfb1783f2d_0
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62._value if not value_62._state else value_62.get()
                            value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64._value if not value_64._state else value_64.get()
                            value_66 = local_t2p_l18_8601e4b9fd_50
                            value_67 = value_66
                            if math.isnan(value_67):
                                value_67 = 0
                            elif math.isinf(value_67):
                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                            else:
                                value_67 = int(value_67)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            if value_68 < 0 or value_68 >= len(value_65.cells):
                                raise PortableFault(1, None)
                            value_69 = value_65.cells[value_68]
                            value_69 = value_69._value if not value_69._state else value_69.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69._value if not value_69._state else value_69.get()
                            value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                            if value_71:
                                def value_72():
                                    nonlocal local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_9, local_t2p_l18_8601e4b9fd_50
                                    value_73 = local_t2p_l17_abcbcd630c_49
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._value if not value_73._state else value_73.get()
                                    value_75 = local_t2p_l10_bfb1783f2d_0
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._value if not value_75._state else value_75.get()
                                    value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77._value if not value_77._state else value_77.get()
                                    value_79 = local_t2p_l18_8601e4b9fd_50
                                    value_80 = value_79
                                    if math.isnan(value_80):
                                        value_80 = 0
                                    elif math.isinf(value_80):
                                        value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                    else:
                                        value_80 = int(value_80)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    if value_81 < 0 or value_81 >= len(value_78.cells):
                                        raise PortableFault(1, None)
                                    value_82 = value_78.cells[value_81]
                                    value_82 = value_82._value if not value_82._state else value_82.get()
                                    value_83 = value_74.capacity
                                    try:
                                        value_74.cells.append(_Cell(value_82))
                                        value_84 = len(value_74.cells)
                                        value_74.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                        if value_74.capacity != value_83:
                                            value_74.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_72()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_85 = local_t2p_l18_8601e4b9fd_50
                            value_86 = value_85 + 1.0
                            local_t2p_l18_8601e4b9fd_50 = value_86
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_87 = None
                    try:
                        value_89 = local_t2p_l10_bfb1783f2d_0
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_88 = value_90
                    except PortableFault as value_91:
                        value_87 = value_91
                        value_88 = None
                    value_92 = local_t2p_l17_abcbcd630c_49
                    if value_87 is not None:
                        raise value_87
                    value_88._cell(3).value = value_92
                    value_93 = local_t2p_l10_bfb1783f2d_0
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                    value_98 = local_t2p_l12_ce5cecb714_2
                    value_99 = _Cell(value_98)
                    value_100 = local_t2p_l13_7c5e0b83ce_3
                    value_101 = _Cell(value_100)
                    value_102 = local_t2p_l15_c11a0aeb31_28
                    value_103 = _Cell(value_102)
                    def value_104(capture0, capture1, capture2):
                        def invoke():
                            return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, capture0, capture1, capture2)
                        def clone():
                            value_105 = capture0._value if not capture0._state else capture0.get()
                            value_106 = _Cell(value_105)
                            value_107 = capture1._value if not capture1._state else capture1.get()
                            value_108 = _Cell(value_107)
                            value_109 = capture2._value if not capture2._state else capture2.get()
                            value_110 = _Cell(value_109)
                            return value_104(value_106, value_108, value_110)
                        return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05), (state, capture0, capture1, capture2,))
                    value_111 = value_104(value_99, value_101, value_103)
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_112 = value_97.invoke(value_111)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_113 = local_t2p_l14_1e0578a88a_9
                value_114 = value_113 + 1.0
                local_t2p_l14_1e0578a88a_9 = value_114
            except _Continue:
                continue
            except _Break:
                break
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer completion has no live request", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = False
def fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a"
    if not _by_value:
        local_t2p_l19_4c1a73dcb3_0 = local_t2p_l19_4c1a73dcb3_0._value if not local_t2p_l19_4c1a73dcb3_0._state else local_t2p_l19_4c1a73dcb3_0.get()
        local_t2p_l20_414de710bd_1 = local_t2p_l20_414de710bd_1._value if not local_t2p_l20_414de710bd_1._state else local_t2p_l20_414de710bd_1.get()
        local_t2p_l21_5df930dc86_2 = local_t2p_l21_5df930dc86_2._value if not local_t2p_l21_5df930dc86_2._state else local_t2p_l21_5df930dc86_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = True
    try:
        value_4 = local_t2p_l19_4c1a73dcb3_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer event after owner retirement", True)
            return None
        else:
            pass
        value_9 = local_t2p_l19_4c1a73dcb3_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l19_4c1a73dcb3_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l20_414de710bd_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l21_5df930dc86_2
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, capture0, capture1, capture2)
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                return value_20(value_22, value_24, value_26)
            return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94), (state, capture0, capture1, capture2,))
        value_27 = value_20(value_15, value_17, value_19)
        if value_13 is None:
            raise PortableFault(1, None)
        value_28 = value_13.invoke(value_27)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, local_t2p_l22_ac72df1520_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l22_ac72df1520_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(6).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l22_ac72df1520_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_12 = _Cell(value_12)
        value_14 = local_t2p_l23_70c7383ef8_12
        value_15 = value_14
        if value_7 is not None:
            raise value_7
        value_8._cell(4).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l22_ac72df1520_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = _Vector([], 0)
        local_t2p_l24_80c640f929_21 = _Cell(value_21)
        value_23 = local_t2p_l24_80c640f929_21
        value_24 = value_23
        if value_16 is not None:
            raise value_16
        value_17._cell(3).value = value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99, unit_15889def3e77, unit_276a81d31fb4, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99 = True
    try:
        value_4 = local_t2p_l25_e68f9c066f_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer owner is retired", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l27_bbe1d21ecf_2
        value_10 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_9, True)
        local_t2p_l28_fa5f01525c_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_12 = _Cell(value_12)
        value_14 = local_t2p_l29_4c5d1997b2_12
        value_15 = value_14
        local_t2p_l30_f4b3324412_15 = value_15
        local_t2p_l31_c45a39a612_16 = 1.0
        while True:
            value_18 = local_t2p_l31_c45a39a612_16
            value_19 = local_t2p_l27_bbe1d21ecf_2
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l30_f4b3324412_15
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l27_bbe1d21ecf_2
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l31_c45a39a612_16
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32]
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = value_27.capacity
                try:
                    value_27.cells.append(_Cell(value_33))
                    value_35 = len(value_27.cells)
                    value_27.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                    if value_27.capacity != value_34:
                        value_27.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l31_c45a39a612_16
                value_37 = value_36 + 1.0
                local_t2p_l31_c45a39a612_16 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l30_f4b3324412_15
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_38, True)
        value_40 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_39, True)
        local_t2p_l32_adacdc6612_40 = value_40
        value_42 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l33_2273933e52_42 = value_42
        value_44 = local_t2p_l32_adacdc6612_40
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
        value_47 = not (value_46)
        if value_47:
            value_48 = local_t2p_l33_2273933e52_42
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
            value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_52, "An object could not be cloned.", True)
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_54], 1)
            local_t2p_l34_ff37ecc8ca_55 = _Cell(value_55)
            value_57 = local_t2p_l34_ff37ecc8ca_55
            value_58 = value_57
            value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_50, value_51, value_58, True)
            value_60 = local_t2p_l33_2273933e52_42
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
            return value_62
        else:
            pass
        value_63 = local_t2p_l25_e68f9c066f_0
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
        value_66 = value_65 >= 9007199254740991.0
        if value_66:
            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer request identity exhausted", True)
            return value_67
        else:
            pass
        value_68 = None
        try:
            value_70 = local_t2p_l25_e68f9c066f_0
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_69 = value_71
        except PortableFault as value_72:
            value_68 = value_72
            value_69 = None
        value_73 = local_t2p_l25_e68f9c066f_0
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
        value_76 = value_75 + 1.0
        if value_68 is not None:
            raise value_68
        value_69._cell(2).value = value_76
        value_77 = local_t2p_l25_e68f9c066f_0
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
        value_80 = local_t2p_l28_fa5f01525c_10
        value_81 = local_t2p_l32_adacdc6612_40
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
        value_84 = Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(value_79, value_80, value_83)
        local_t2p_l35_b2aa569bbd_84 = _Cell(value_84)
        value_86 = local_t2p_l35_b2aa569bbd_84
        value_87 = value_86
        local_t2p_l36_817f2a98e4_87 = value_87
        value_89 = local_t2p_l25_e68f9c066f_0
        if value_89 is None:
            raise PortableFault(1, None)
        value_90 = value_89._value if not value_89._state else value_89.get()
        value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
        if value_91 is None:
            raise PortableFault(1, None)
        value_92 = value_91._value if not value_91._state else value_91.get()
        value_93 = local_t2p_l36_817f2a98e4_87
        value_94 = local_t2p_l33_2273933e52_42
        value_95 = Type_t2p_rt_electron_ipc_ts_Pending_708____7682936b1e(value_93, value_94, True)
        local_t2p_l37_91a9f6584d_95 = _Cell(value_95)
        value_97 = local_t2p_l37_91a9f6584d_95
        value_98 = value_97
        value_99 = value_92.capacity
        try:
            value_92.cells.append(_Cell(value_98))
            value_100 = len(value_92.cells)
            value_92.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
            if value_92.capacity != value_99:
                value_92.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_101 = local_t2p_l25_e68f9c066f_0
        if value_101 is None:
            raise PortableFault(1, None)
        value_102 = value_101._value if not value_101._state else value_101.get()
        value_103 = (value_102._fields[5].get() if value_102._addressed & (1 << 5) else value_102._fields[5])
        value_104 = local_t2p_l36_817f2a98e4_87
        if value_103 is None:
            raise PortableFault(1, None)
        value_105 = value_103.invoke(value_104)
        value_106 = local_t2p_l33_2273933e52_42
        if value_106 is None:
            raise PortableFault(1, None)
        value_107 = value_106._value if not value_106._state else value_106.get()
        value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
        local_t2p_l40_8779ef86a9_2 = local_t2p_l40_8779ef86a9_2._value if not local_t2p_l40_8779ef86a9_2._state else local_t2p_l40_8779ef86a9_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = True
    try:
        value_4 = local_t2p_l38_1ba6fabe56_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
        value_7 = not (value_6)
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer owner is retired", True)
            return value_8
        else:
            pass
        value_9 = local_t2p_l40_8779ef86a9_2
        value_10 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_9, True)
        local_t2p_l41_2e65edf862_10 = value_10
        value_12 = local_t2p_l40_8779ef86a9_2
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        local_t2p_l42_cf6373f4d7_13 = value_13
        value_15 = local_t2p_l42_cf6373f4d7_13
        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_15, True)
        value_17 = not (value_16)
        if value_17:
            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "ipcRenderer listener must be a function", True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l38_1ba6fabe56_0
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = local_t2p_l41_2e65edf862_10
        value_24 = local_t2p_l42_cf6373f4d7_13
        value_25 = Type_t2p_rt_electron_ipc_ts_Listener_791____135e198b35(value_23, value_24)
        local_t2p_l43_afdf41e8b9_25 = _Cell(value_25)
        value_27 = local_t2p_l43_afdf41e8b9_25
        value_28 = value_27
        value_29 = value_22.capacity
        try:
            value_22.cells.append(_Cell(value_28))
            value_30 = len(value_22.cells)
            value_22.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
            if value_22.capacity != value_29:
                value_22.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_31 = local_t2p_l39_f5e4bdac94_1
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = True
    try:
        value_4 = local_t2p_l46_1d7e83e9bb_2
        value_5 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_4, True)
        local_t2p_l47_e24738c294_5 = value_5
        value_7 = local_t2p_l46_1d7e83e9bb_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 1.0, True)
        local_t2p_l48_6e13c3f6c3_8 = value_8
        value_10 = local_t2p_l48_6e13c3f6c3_8
        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10, True)
        value_12 = not (value_11)
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "ipcRenderer listener must be a function", True)
            return value_13
        else:
            pass
        value_14 = -(1.0)
        local_t2p_l49_dfa465f779_14 = value_14
        local_t2p_l50_a93244f920_15 = 0.0
        while True:
            value_17 = local_t2p_l50_a93244f920_15
            value_18 = local_t2p_l44_98e87f3811_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_17 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l44_98e87f3811_0
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = local_t2p_l50_a93244f920_15
                value_32 = value_31
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_34 = value_30.cells[value_33]
                value_34 = value_34._value if not value_34._state else value_34.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                value_37 = local_t2p_l47_e24738c294_5
                value_38 = value_36 == value_37
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l44_98e87f3811_0
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[4].get() if value_41._addressed & (1 << 4) else value_41._fields[4])
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l50_a93244f920_15
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_47 = value_43.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    value_50 = local_t2p_l48_6e13c3f6c3_8
                    value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_49, value_50, True)
                    value_39 = value_51
                if value_39:
                    value_52 = local_t2p_l50_a93244f920_15
                    local_t2p_l49_dfa465f779_14 = value_52
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_53 = local_t2p_l50_a93244f920_15
                value_54 = value_53 + 1.0
                local_t2p_l50_a93244f920_15 = value_54
            except _Continue:
                continue
            except _Break:
                break
        value_55 = local_t2p_l49_dfa465f779_14
        value_56 = value_55 >= 0.0
        if value_56:
            value_57 = _Vector([], 0)
            local_t2p_l51_495981ac44_57 = _Cell(value_57)
            value_59 = local_t2p_l51_495981ac44_57
            value_60 = value_59
            local_t2p_l52_4223434bf1_60 = value_60
            local_t2p_l53_5fc9cb59f5_61 = 0.0
            while True:
                value_63 = local_t2p_l53_5fc9cb59f5_61
                value_64 = local_t2p_l44_98e87f3811_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = len(value_67.cells)
                value_69 = int(value_68) & ((1 << 64) - 1)
                value_70 = float(value_69)
                value_71 = value_63 < value_70
                value_72 = value_71
                if not value_72:
                    break
                try:
                    value_73 = local_t2p_l53_5fc9cb59f5_61
                    value_74 = local_t2p_l49_dfa465f779_14
                    value_75 = value_73 != value_74
                    if value_75:
                        value_76 = local_t2p_l52_4223434bf1_60
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l44_98e87f3811_0
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80._value if not value_80._state else value_80.get()
                        value_82 = local_t2p_l53_5fc9cb59f5_61
                        value_83 = value_82
                        if math.isnan(value_83):
                            value_83 = 0
                        elif math.isinf(value_83):
                            value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                        else:
                            value_83 = int(value_83)
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        if value_84 < 0 or value_84 >= len(value_81.cells):
                            raise PortableFault(1, None)
                        value_85 = value_81.cells[value_84]
                        value_85 = value_85._value if not value_85._state else value_85.get()
                        value_86 = value_77.capacity
                        try:
                            value_77.cells.append(_Cell(value_85))
                            value_87 = len(value_77.cells)
                            value_77.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                            if value_77.capacity != value_86:
                                value_77.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_88 = local_t2p_l53_5fc9cb59f5_61
                    value_89 = value_88 + 1.0
                    local_t2p_l53_5fc9cb59f5_61 = value_89
                except _Continue:
                    continue
                except _Break:
                    break
            value_90 = None
            try:
                value_92 = local_t2p_l44_98e87f3811_0
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_91 = value_93
            except PortableFault as value_94:
                value_90 = value_94
                value_91 = None
            value_95 = local_t2p_l52_4223434bf1_60
            if value_90 is not None:
                raise value_90
            value_91._cell(4).value = value_95
        else:
            pass
        value_96 = local_t2p_l45_43479e4ff3_1
        return value_96
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05"
    if not _by_value:
        local_t2p_l54_0591951947_0 = local_t2p_l54_0591951947_0._value if not local_t2p_l54_0591951947_0._state else local_t2p_l54_0591951947_0.get()
        local_t2p_l55_88de113ff7_1 = local_t2p_l55_88de113ff7_1._value if not local_t2p_l55_88de113ff7_1._state else local_t2p_l55_88de113ff7_1.get()
        local_t2p_l56_3eec12e389_2 = local_t2p_l56_3eec12e389_2._value if not local_t2p_l56_3eec12e389_2._state else local_t2p_l56_3eec12e389_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, unit_15889def3e77, unit_4d89f1d7a209, unit_8bbb157562b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = True
    try:
        value_4 = local_t2p_l55_88de113ff7_1
        value_5 = value_4 != ""
        if value_5:
            value_6 = local_t2p_l56_3eec12e389_2
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
            value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
            value_13 = local_t2p_l56_3eec12e389_2
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
            value_18 = "Error invoking remote method '" + value_17
            value_19 = value_18 + "': "
            value_20 = local_t2p_l55_88de113ff7_1
            value_21 = value_19 + value_20
            value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_12, value_21, True)
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l57_b6d032597d_24 = _Cell(value_24)
            value_26 = local_t2p_l57_b6d032597d_24
            value_27 = value_26
            value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_10, value_11, value_27, True)
            return value_28
        else:
            pass
        value_29 = local_t2p_l56_3eec12e389_2
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_35 = local_t2p_l54_0591951947_0
        value_36 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_35, True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l58_6c79e4146d_38 = _Cell(value_38)
        value_40 = local_t2p_l58_6c79e4146d_38
        value_41 = value_40
        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_33, value_34, value_41, True)
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94, unit_15889def3e77, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94 = True
    try:
        value_4 = local_t2p_l61_2f58a2b6a6_2
        value_5 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_4, True)
        local_t2p_l62_b3013a9588_5 = value_5
        value_7 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        value_9 = _Vector([], 0)
        local_t2p_l63_db453540ac_9 = _Cell(value_9)
        value_11 = local_t2p_l63_db453540ac_9
        value_12 = value_11
        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_8, "Electron IpcRendererEvent", value_12, False, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l64_adcd6ff785_15 = _Cell(value_15)
        value_17 = local_t2p_l64_adcd6ff785_15
        value_18 = value_17
        local_t2p_l65_f9c133897b_18 = value_18
        value_20 = local_t2p_l62_b3013a9588_5
        value_21 = value_20.tag
        value_22 = value_21 != 7
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l62_b3013a9588_5
            if value_24.tag != 7:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
            value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
            value_29 = value_28 != 3
            value_23 = value_29
        if value_23:
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer event needs an argument-array snapshot", True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l62_b3013a9588_5
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "length", True)
        local_t2p_l66_5e235f308e_32 = value_32
        value_34 = local_t2p_l66_5e235f308e_32
        value_35 = value_34.tag
        value_36 = value_35 != 3
        if value_36:
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: ipcRenderer event argument length is not numeric", True)
            return value_37
        else:
            pass
        local_t2p_l67_c324e1f797_37 = 0.0
        while True:
            value_39 = local_t2p_l67_c324e1f797_37
            value_40 = local_t2p_l66_5e235f308e_32
            if value_40.tag != 3:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            value_42 = value_39 < value_41
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = local_t2p_l65_f9c133897b_18
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l62_b3013a9588_5
                value_47 = local_t2p_l67_c324e1f797_37
                local_t2p_l68_7c1e8a52bd_47 = value_47
                value_49 = local_t2p_l68_7c1e8a52bd_47
                value_50 = value_49 == 0.0
                if value_50:
                    value_51 = "0"
                else:
                    value_52 = local_t2p_l68_7c1e8a52bd_47
                    value_53 = _t2p_float_text(value_52, 64, "Decimal")
                    value_51 = value_53
                value_54 = value_51
                value_55 = "" + value_54
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_55, True)
                value_57 = value_45.capacity
                try:
                    value_45.cells.append(_Cell(value_56))
                    value_58 = len(value_45.cells)
                    value_45.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                    if value_45.capacity != value_57:
                        value_45.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_59 = local_t2p_l67_c324e1f797_37
                value_60 = value_59 + 1.0
                local_t2p_l67_c324e1f797_37 = value_60
            except _Continue:
                continue
            except _Break:
                break
        value_61 = _Vector([], 0)
        local_t2p_l69_b7c6e616fa_61 = _Cell(value_61)
        value_63 = local_t2p_l69_b7c6e616fa_61
        value_64 = value_63
        local_t2p_l70_df915044d4_64 = value_64
        local_t2p_l71_410ee583b3_65 = 0.0
        while True:
            value_67 = local_t2p_l71_410ee583b3_65
            value_68 = local_t2p_l59_1390630493_0
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = (value_69._fields[4].get() if value_69._addressed & (1 << 4) else value_69._fields[4])
            if value_70 is None:
                raise PortableFault(1, None)
            value_71 = value_70._value if not value_70._state else value_70.get()
            value_72 = len(value_71.cells)
            value_73 = int(value_72) & ((1 << 64) - 1)
            value_74 = float(value_73)
            value_75 = value_67 < value_74
            value_76 = value_75
            if not value_76:
                break
            try:
                value_77 = local_t2p_l59_1390630493_0
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[4].get() if value_78._addressed & (1 << 4) else value_78._fields[4])
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l71_410ee583b3_65
                value_82 = value_81
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_80.cells):
                    raise PortableFault(1, None)
                value_84 = value_80.cells[value_83]
                value_84 = value_84._value if not value_84._state else value_84.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                value_87 = local_t2p_l60_9f8a8b22eb_1
                value_88 = value_86 == value_87
                if value_88:
                    value_89 = local_t2p_l70_df915044d4_64
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = local_t2p_l59_1390630493_0
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[4].get() if value_92._addressed & (1 << 4) else value_92._fields[4])
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = local_t2p_l71_410ee583b3_65
                    value_96 = value_95
                    if math.isnan(value_96):
                        value_96 = 0
                    elif math.isinf(value_96):
                        value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                    else:
                        value_96 = int(value_96)
                    value_97 = int(value_96) & ((1 << 64) - 1)
                    if value_97 < 0 or value_97 >= len(value_94.cells):
                        raise PortableFault(1, None)
                    value_98 = value_94.cells[value_97]
                    value_98 = value_98._value if not value_98._state else value_98.get()
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[1].get() if value_99._addressed & (1 << 1) else value_99._fields[1])
                    value_101 = value_90.capacity
                    try:
                        value_90.cells.append(_Cell(value_100))
                        value_102 = len(value_90.cells)
                        value_90.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                        if value_90.capacity != value_101:
                            value_90.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_103 = local_t2p_l71_410ee583b3_65
                value_104 = value_103 + 1.0
                local_t2p_l71_410ee583b3_65 = value_104
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l72_8a8b358134_104 = 0.0
        while True:
            value_106 = local_t2p_l72_8a8b358134_104
            value_107 = local_t2p_l70_df915044d4_64
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_109 = len(value_108.cells)
            value_110 = int(value_109) & ((1 << 64) - 1)
            value_111 = float(value_110)
            value_112 = value_106 < value_111
            value_113 = value_112
            if not value_113:
                break
            try:
                value_114 = local_t2p_l70_df915044d4_64
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l72_8a8b358134_104
                value_117 = value_116
                if math.isnan(value_117):
                    value_117 = 0
                elif math.isinf(value_117):
                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                else:
                    value_117 = int(value_117)
                value_118 = int(value_117) & ((1 << 64) - 1)
                if value_118 < 0 or value_118 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_119 = value_115.cells[value_118]
                value_119 = value_119._value if not value_119._state else value_119.get()
                value_120 = local_t2p_l59_1390630493_0
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                value_123 = local_t2p_l65_f9c133897b_18
                value_124 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_119, value_122, value_123, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_125 = local_t2p_l72_8a8b358134_104
                value_126 = value_125 + 1.0
                local_t2p_l72_8a8b358134_104 = value_126
            except _Continue:
                continue
            except _Break:
                break
        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_127
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
