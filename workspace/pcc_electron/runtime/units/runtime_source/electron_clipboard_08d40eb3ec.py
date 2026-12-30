# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f636c6970626f6172645f7473_s4a73436c6970626f617264486f73745f333334"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_readText_eae4ebc524(self):
        return self._cell(0)

    @property
    def _slot_writeText_1a2780a45d(self):
        return self._cell(1)

    @property
    def _slot_clear_913a4cb91b(self):
        return self._cell(2)

class Type_t2p_rt_electron_clipboard_ts_JsElectronC_15b29c1ebb(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f636c6970626f6172645f7473_s4a73456c656374726f6e436c6970626f6172645f343338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c = False
def fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c"
    global _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron clipboard requires its native text host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b = False
def fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b(state):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b"
    global _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b74c2fd77579
    if not _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_clipboard_metadata_c95c05304b as unit_b74c2fd77579
        _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_468a83a86b = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l0_f2d30b3280_1 = value_1
        def value_3():
            def invoke():
                return fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke(argument0):
                return fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke():
                return fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84(state)
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84), (state, ))
        value_8 = value_7()
        value_9 = Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(value_4, value_6, value_8)
        local_t2p_l1_135d58562b_9 = _Cell(value_9)
        value_11 = local_t2p_l1_135d58562b_9
        value_12 = value_11
        local_t2p_l2_2f5406a576_12 = value_12
        value_14 = local_t2p_l0_f2d30b3280_1
        value_15 = local_t2p_l2_2f5406a576_12
        value_16 = Type_t2p_rt_electron_clipboard_ts_JsElectronC_15b29c1ebb(value_14, value_15, True)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        local_t2p_l4_683efe3e44_19 = value_19
        value_21 = unit_b74c2fd77579.fn_t2p_rt_electron_clipboard_metadata_ts_js_6de64c73e4(state)
        local_t2p_l5_b0cb50bf84_21 = value_21
        local_t2p_l6_67104717c4_22 = 0.0
        while True:
            value_24 = local_t2p_l6_67104717c4_22
            value_25 = local_t2p_l5_b0cb50bf84_21
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_24 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l5_b0cb50bf84_21
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l6_67104717c4_22
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_36 < 0 or value_36 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_37 = value_33.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                local_t2p_l7_cf2c831fd4_37 = value_37
                value_39 = local_t2p_l7_cf2c831fd4_37
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                local_t2p_l8_73d7c64049_41 = value_41
                value_43 = local_t2p_l8_73d7c64049_41
                value_44 = local_t2p_l7_cf2c831fd4_37
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                value_47 = local_t2p_l7_cf2c831fd4_37
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                value_50 = local_t2p_l4_683efe3e44_19
                value_51 = _Cell(value_50)
                value_52 = local_t2p_l8_73d7c64049_41
                value_53 = _Cell(value_52)
                def value_54(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_55 = capture0._value if not capture0._state else capture0.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture1._value if not capture1._state else capture1.get()
                        value_58 = _Cell(value_57)
                        return value_54(value_56, value_58)
                    return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987), (state, capture0, capture1,))
                value_59 = value_54(value_51, value_53)
                value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_43, value_46, value_49, False, True, value_59, True)
                local_t2p_l9_48b1474cb7_60 = value_60
                value_62 = local_t2p_l7_cf2c831fd4_37
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l9_48b1474cb7_60
                    value_67 = value_66.tag
                    value_68 = value_67 == 7
                    value_65 = value_68
                if value_65:
                    value_69 = None
                    try:
                        value_71 = local_t2p_l9_48b1474cb7_60
                        if value_71.tag != 7:
                            raise PortableFault(1, None)
                        value_72 = (value_71._payload[0] if type(value_71._payload) is tuple else value_71._payload[0].get())
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72._value if not value_72._state else value_72.get()
                        value_70 = value_73
                    except PortableFault as value_74:
                        value_69 = value_74
                        value_70 = None
                    value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
                    value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "prototype", True)
                    if value_69 is not None:
                        raise value_69
                    value_70._cell(0).value = value_76
                else:
                    pass
                value_77 = local_t2p_l0_f2d30b3280_1
                value_78 = local_t2p_l8_73d7c64049_41
                value_79 = local_t2p_l9_48b1474cb7_60
                value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, value_78, value_79, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_81 = local_t2p_l6_67104717c4_22
                value_82 = value_81 + 1.0
                local_t2p_l6_67104717c4_22 = value_82
            except _Continue:
                continue
            except _Break:
                break
        value_83 = local_t2p_l4_683efe3e44_19
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2 = False
def fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
    global _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_clipboard_ts_jsElectronC_642502e1d2 = True
    try:
        value_3 = local_t2p_l10_bfb1783f2d_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: cannot bind a retired clipboard host", True)
            return None
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l10_bfb1783f2d_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l11_3de17e38ad_1
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233(state, local_t2p_l12_ce5cecb714_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_jsElectronC_0dcbf53233"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l12_ce5cecb714_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(2).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l12_ce5cecb714_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        def value_12():
            def invoke():
                return fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
            def clone():
                return value_12()
            return _Function(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c), (state, ))
        value_13 = value_12()
        def value_14():
            def invoke(argument0):
                return fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd), (state, ))
        value_15 = value_14()
        def value_16():
            def invoke():
                return fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b(state)
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b, invoke, clone, state._function_code(fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b), (state, ))
        value_17 = value_16()
        value_18 = Type_t2p_rt_electron_clipboard_ts_JsClipboard_05bcacf7cf(value_13, value_15, value_17)
        local_t2p_l13_7c5e0b83ce_18 = _Cell(value_18)
        value_20 = local_t2p_l13_7c5e0b83ce_18
        value_21 = value_20
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_21
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52(state, local_t2p_l14_1e0578a88a_0):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__b1cf610e52"
    try:
        value_2 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84(state) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__99589c0f84"
    try:
        value_1 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987 = False
def fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, local_t2p_l20_414de710bd_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l20_414de710bd_5 = local_t2p_l20_414de710bd_5._value if not local_t2p_l20_414de710bd_5._state else local_t2p_l20_414de710bd_5.get()
    global _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_clipboard_ts_t2p_static__ac9c52c987 = True
    try:
        value_7 = local_t2p_l15_c11a0aeb31_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron clipboard host has retired", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l16_0ee134e0ea_1
        value_13 = value_12 == "writeText"
        if value_13:
            value_14 = local_t2p_l20_414de710bd_5
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
            local_t2p_l21_5df930dc86_15 = value_15
            value_17 = local_t2p_l21_5df930dc86_15
            value_18 = value_17.tag
            value_19 = value_18 != 4
            if value_19:
                value_20 = local_t2p_l21_5df930dc86_15
                value_21 = value_20.tag
                value_22 = value_21 == 0
                if value_22:
                    value_23 = "undefined"
                else:
                    value_24 = local_t2p_l21_5df930dc86_15
                    value_25 = value_24.tag
                    value_26 = value_25 == 1
                    if value_26:
                        value_27 = "null"
                    else:
                        value_27 = ""
                    value_23 = value_27
                value_28 = "Error processing argument at index 0, conversion failure from " + value_23
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28, True)
                return value_29
            else:
                pass
            value_30 = local_t2p_l15_c11a0aeb31_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
            value_35 = local_t2p_l21_5df930dc86_15
            if value_35.tag != 4:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            if value_34 is None:
                raise PortableFault(1, None)
            value_37 = value_34.invoke(value_36)
            return value_37
        else:
            pass
        value_38 = local_t2p_l16_0ee134e0ea_1
        value_39 = value_38 == "readText"
        if value_39:
            value_40 = local_t2p_l15_c11a0aeb31_0
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44.invoke()
            return value_45
        else:
            pass
        value_46 = local_t2p_l16_0ee134e0ea_1
        value_47 = value_46 == "clear"
        if value_47:
            value_48 = local_t2p_l15_c11a0aeb31_0
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52.invoke()
            value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_54
        else:
            pass
        value_55 = local_t2p_l16_0ee134e0ea_1
        value_56 = "t2p: Electron clipboard." + value_55
        value_57 = value_56 + " requires its original format/ClipboardItem protocol"
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_57, True)
        return value_58
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd(state, local_t2p_l22_ac72df1520_0):
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__19055fc0bd"
    try:
        value_2 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b(state) -> None:
    "Generated function: fn_t2p_rt_electron_clipboard_ts_t2p_static__ca0c43b46b"
    try:
        value_1 = fn_t2p_rt_electron_clipboard_ts_unavailable_b9aeae9d4c(state)
        return None
    except _Return as returned:
        return returned.value
