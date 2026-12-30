# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_permissions_ts_JsPermiss_9d645b669b(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7065726d697373696f6e735f7473_s4a735065726d697373696f6e53696e6b5f333532"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_active_9687961165(self):
        return self._cell(0)

    @property
    def _slot_complete_eebbf6457e(self):
        return self._cell(1)

class Type_t2p_rt_electron_permissions_ts_PendingPe_acb0a28d99(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7065726d697373696f6e735f7473_s50656e64696e675065726d697373696f6e5f343333"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_sink_1978baf2c1(self):
        return self._cell(0)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(1)

class Type_t2p_rt_electron_permissions_ts_JsSession_50bc25aefd(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f7065726d697373696f6e735f7473_s4a7353657373696f6e5065726d697373696f6e735f353038"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_world_486ea46224(self):
        return self._cell(0)

    @property
    def _slot_check_20f65c2867(self):
        return self._cell(1)

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(2)

    @property
    def _slot_report_845e918313(self):
        return self._cell(3)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(4)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(5)

def fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace(state):
    "Generated function: fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace"
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0):
                return fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f), (state, ))
        value_4 = value_3()
        value_5 = Type_t2p_rt_electron_permissions_ts_JsPermiss_9d645b669b(value_2, value_4)
        local_t2p_l0_f2d30b3280_5 = _Cell(value_5)
        value_7 = local_t2p_l0_f2d30b3280_5
        value_8 = value_7
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569 = False
def fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569(state, local_t2p_l1_135d58562b_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_5 = _Vector([], 0)
        local_t2p_l2_2f5406a576_5 = _Cell(value_5)
        value_7 = local_t2p_l2_2f5406a576_5
        value_8 = value_7
        def value_9():
            def invoke(argument0):
                return fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a), (state, ))
        value_10 = value_9()
        value_11 = Type_t2p_rt_electron_permissions_ts_JsSession_50bc25aefd(value_2, value_3, value_4, value_10, value_8, True)
        local_t2p_l3_4724bf89c3_11 = _Cell(value_11)
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = value_13
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
        local_t2p_l6_67104717c4_2 = local_t2p_l6_67104717c4_2._value if not local_t2p_l6_67104717c4_2._state else local_t2p_l6_67104717c4_2.get()
    try:
        value_4 = local_t2p_l5_b0cb50bf84_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = not (value_6)
        if value_7:
            return None
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l5_b0cb50bf84_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = False
        value_13 = local_t2p_l5_b0cb50bf84_1
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        local_t2p_l7_cf2c831fd4_15 = value_15
        value_17 = None
        try:
            value_19 = local_t2p_l5_b0cb50bf84_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace(state)
        if value_17 is not None:
            raise value_17
        value_18._cell(0).value = value_22
        value_23 = _Vector([], 0)
        local_t2p_l8_73d7c64049_23 = _Cell(value_23)
        value_25 = local_t2p_l8_73d7c64049_23
        value_26 = value_25
        local_t2p_l9_48b1474cb7_26 = value_26
        local_t2p_l10_bfb1783f2d_27 = 0.0
        while True:
            value_29 = local_t2p_l10_bfb1783f2d_27
            value_30 = local_t2p_l4_683efe3e44_0
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_29 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l4_683efe3e44_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l10_bfb1783f2d_27
                value_44 = value_43
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_46 = value_42.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                value_47 = local_t2p_l5_b0cb50bf84_1
                value_48 = _reference_identity(value_46) != _reference_identity(value_47)
                if value_48:
                    value_49 = local_t2p_l9_48b1474cb7_26
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = local_t2p_l4_683efe3e44_0
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l10_bfb1783f2d_27
                    value_56 = value_55
                    if math.isnan(value_56):
                        value_56 = 0
                    elif math.isinf(value_56):
                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                    else:
                        value_56 = int(value_56)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    if value_57 < 0 or value_57 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_58 = value_54.cells[value_57]
                    value_58 = value_58._value if not value_58._state else value_58.get()
                    value_59 = value_50.capacity
                    try:
                        value_50.cells.append(_Cell(value_58))
                        value_60 = len(value_50.cells)
                        value_50.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                        if value_50.capacity != value_59:
                            value_50.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_61 = local_t2p_l10_bfb1783f2d_27
                value_62 = value_61 + 1.0
                local_t2p_l10_bfb1783f2d_27 = value_62
            except _Continue:
                continue
            except _Break:
                break
        value_63 = None
        try:
            value_65 = local_t2p_l4_683efe3e44_0
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_64 = value_66
        except PortableFault as value_67:
            value_63 = value_67
            value_64 = None
        value_68 = local_t2p_l9_48b1474cb7_26
        if value_63 is not None:
            raise value_63
        value_64._cell(4).value = value_68
        value_69 = local_t2p_l4_683efe3e44_0
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
        value_72 = not (value_71)
        if value_72:
            return None
        else:
            pass
        value_73 = local_t2p_l7_cf2c831fd4_15
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75.invoke()
        local_t2p_l11_3de17e38ad_76 = value_76
        value_78 = local_t2p_l4_683efe3e44_0
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = (value_79._fields[5].get() if value_79._addressed & (1 << 5) else value_79._fields[5])
        value_81 = value_80
        if value_80:
            value_82 = local_t2p_l11_3de17e38ad_76
            value_81 = value_82
        if value_81:
            value_83 = local_t2p_l7_cf2c831fd4_15
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
            value_86 = local_t2p_l6_67104717c4_2
            if value_85 is None:
                raise PortableFault(1, None)
            value_87 = value_85.invoke(value_86)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5 = False
def fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5 = True
    try:
        value_4 = local_t2p_l14_1e0578a88a_2
        value_5 = value_4.tag
        value_6 = value_5 != 1
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l14_1e0578a88a_2
            value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_8, True)
            value_10 = not (value_9)
            value_7 = value_10
        if value_7:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Must pass null or function", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l12_ce5cecb714_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[5].get() if value_13._addressed & (1 << 5) else value_13._fields[5])
        value_15 = not (value_14)
        if value_15:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: session permission owner retired", True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l13_7c5e0b83ce_1
        if value_17:
            value_18 = None
            try:
                value_20 = local_t2p_l12_ce5cecb714_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_19 = value_21
            except PortableFault as value_22:
                value_18 = value_22
                value_19 = None
            value_23 = local_t2p_l14_1e0578a88a_2
            if value_18 is not None:
                raise value_18
            value_19._cell(1).value = value_23
        else:
            value_24 = local_t2p_l14_1e0578a88a_2
            value_25 = value_24.tag
            value_26 = value_25 == 1
            if value_26:
                while True:
                    value_27 = local_t2p_l12_ce5cecb714_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_34 = value_33 > 0.0
                    value_35 = value_34
                    if not value_35:
                        break
                    try:
                        value_36 = local_t2p_l12_ce5cecb714_0
                        value_37 = local_t2p_l12_ce5cecb714_0
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = 0.0
                        if math.isnan(value_41):
                            value_41 = 0
                        elif math.isinf(value_41):
                            value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                        else:
                            value_41 = int(value_41)
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        if value_42 < 0 or value_42 >= len(value_40.cells):
                            raise PortableFault(1, None)
                        value_43 = value_40.cells[value_42]
                        value_43 = value_43._value if not value_43._state else value_43.get()
                        value_44 = fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, value_36, value_43, False, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
            value_45 = local_t2p_l12_ce5cecb714_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[5].get() if value_46._addressed & (1 << 5) else value_46._fields[5])
            if value_47:
                value_48 = None
                try:
                    value_50 = local_t2p_l12_ce5cecb714_0
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_49 = value_51
                except PortableFault as value_52:
                    value_48 = value_52
                    value_49 = None
                value_53 = local_t2p_l14_1e0578a88a_2
                if value_48 is not None:
                    raise value_48
                value_49._cell(2).value = value_53
            else:
                pass
        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131 = False
def fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4, local_t2p_l20_414de710bd_5, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
        local_t2p_l19_4c1a73dcb3_4 = local_t2p_l19_4c1a73dcb3_4._value if not local_t2p_l19_4c1a73dcb3_4._state else local_t2p_l19_4c1a73dcb3_4.get()
        local_t2p_l20_414de710bd_5 = local_t2p_l20_414de710bd_5._value if not local_t2p_l20_414de710bd_5._state else local_t2p_l20_414de710bd_5.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131 = True
    try:
        value_7 = local_t2p_l15_c11a0aeb31_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: session permission owner retired", True)
            raise _Return(False)
        else:
            pass
        value_12 = local_t2p_l15_c11a0aeb31_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        local_t2p_l21_5df930dc86_14 = value_14
        value_16 = local_t2p_l21_5df930dc86_14
        value_17 = value_16.tag
        value_18 = value_17 == 1
        if value_18:
            value_19 = local_t2p_l20_414de710bd_5
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19.invoke()
            local_t2p_l22_ac72df1520_20 = value_20
            value_22 = local_t2p_l15_c11a0aeb31_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
            value_25 = value_24
            if value_24:
                value_26 = local_t2p_l22_ac72df1520_20
                value_25 = value_26
            raise _Return(value_25)
        else:
            pass
        value_27 = None
        try:
            try:
                value_29 = local_t2p_l15_c11a0aeb31_0
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = local_t2p_l16_0ee134e0ea_1
                value_35 = _Cell(value_34)
                value_36 = local_t2p_l17_abcbcd630c_2
                value_37 = _Cell(value_36)
                value_38 = local_t2p_l18_8601e4b9fd_3
                value_39 = _Cell(value_38)
                value_40 = local_t2p_l19_4c1a73dcb3_4
                value_41 = _Cell(value_40)
                value_42 = local_t2p_l21_5df930dc86_14
                value_43 = _Cell(value_42)
                def value_44(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_45 = capture0._value if not capture0._state else capture0.get()
                        value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                        value_47 = _Cell(value_46)
                        value_48 = capture1._value if not capture1._state else capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2._value if not capture2._state else capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3._value if not capture3._state else capture3.get()
                        value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                        value_54 = _Cell(value_53)
                        value_55 = capture4._value if not capture4._state else capture4.get()
                        value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                        value_57 = _Cell(value_56)
                        return value_44(value_47, value_49, value_51, value_54, value_57)
                    return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb), (state, capture0, capture1, capture2, capture3, capture4,))
                value_58 = value_44(value_35, value_37, value_39, value_41, value_43)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_59 = value_33.invoke(value_58)
                local_t2p_l23_70c7383ef8_59 = value_59
                value_61 = local_t2p_l15_c11a0aeb31_0
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                value_64 = value_63
                if value_63:
                    value_65 = local_t2p_l23_70c7383ef8_59
                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
                    value_64 = value_66
                raise _Return(value_64)
            except _Thrown as value_28:
                if value_28.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l24_80c640f929_66 = _Cell(value_28.value)
                    value_68 = local_t2p_l15_c11a0aeb31_0
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = (value_69._fields[3].get() if value_69._addressed & (1 << 3) else value_69._fields[3])
                    value_71 = local_t2p_l24_80c640f929_66._value if not local_t2p_l24_80c640f929_66._state else local_t2p_l24_80c640f929_66.get()
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_72 = value_70.invoke(value_71)
                    raise _Return(False)
                else:
                    raise
        except BaseException as value_28:
            value_27 = value_28
        if not isinstance(value_27, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_27):
                    pass
            except BaseException as value_28:
                value_27 = value_28
        if value_27 is not None:
            raise value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5 = False
def fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l27_bbe1d21ecf_2 = local_t2p_l27_bbe1d21ecf_2._value if not local_t2p_l27_bbe1d21ecf_2._state else local_t2p_l27_bbe1d21ecf_2.get()
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
        local_t2p_l29_4c5d1997b2_4 = local_t2p_l29_4c5d1997b2_4._value if not local_t2p_l29_4c5d1997b2_4._state else local_t2p_l29_4c5d1997b2_4.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5, unit_14928ca5c28c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5 = True
    try:
        value_6 = local_t2p_l25_e68f9c066f_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: session permission owner retired", True)
            raise _Return(False)
        else:
            pass
        value_11 = local_t2p_l25_e68f9c066f_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
        local_t2p_l30_f4b3324412_13 = value_13
        value_15 = local_t2p_l30_f4b3324412_13
        value_16 = value_15.tag
        value_17 = value_16 == 1
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l29_4c5d1997b2_4
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21.invoke()
            value_23 = not (value_22)
            value_18 = value_23
        value_24 = value_18
        if not value_18:
            value_25 = local_t2p_l25_e68f9c066f_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
            value_28 = not (value_27)
            value_24 = value_28
        if value_24:
            raise _Return(False)
        else:
            pass
        value_29 = local_t2p_l29_4c5d1997b2_4
        value_30 = Type_t2p_rt_electron_permissions_ts_PendingPe_acb0a28d99(value_29, True)
        local_t2p_l31_c45a39a612_30 = _Cell(value_30)
        value_32 = local_t2p_l31_c45a39a612_30
        value_33 = value_32
        local_t2p_l32_adacdc6612_33 = value_33
        value_35 = local_t2p_l25_e68f9c066f_0
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = local_t2p_l32_adacdc6612_33
        value_40 = value_38.capacity
        try:
            value_38.cells.append(_Cell(value_39))
            value_41 = len(value_38.cells)
            value_38.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
            if value_38.capacity != value_40:
                value_38.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_42 = local_t2p_l25_e68f9c066f_0
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l32_adacdc6612_33
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                return value_46(value_48, value_50)
            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221), (state, capture0, capture1,))
        value_51 = value_46(value_43, value_45)
        value_52 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14(state, value_51, True)
        local_t2p_l33_2273933e52_52 = value_52
        value_54 = None
        try:
            try:
                value_56 = local_t2p_l25_e68f9c066f_0
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                value_61 = local_t2p_l26_3953cfda15_1
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l27_bbe1d21ecf_2
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l28_fa5f01525c_3
                value_66 = _Cell(value_65)
                value_67 = local_t2p_l30_f4b3324412_13
                value_68 = _Cell(value_67)
                value_69 = local_t2p_l33_2273933e52_52
                value_70 = _Cell(value_69)
                def value_71(capture0, capture1, capture2, capture3, capture4):
                    def invoke():
                        return fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31(state, capture0, capture1, capture2, capture3, capture4)
                    def clone():
                        value_72 = capture0._value if not capture0._state else capture0.get()
                        value_73 = _storage._copy_e18b50ad06c684(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture1._value if not capture1._state else capture1.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture2._value if not capture2._state else capture2.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = capture3._value if not capture3._state else capture3.get()
                        value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                        value_82 = _Cell(value_81)
                        value_83 = capture4._value if not capture4._state else capture4.get()
                        value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                        value_85 = _Cell(value_84)
                        return value_71(value_74, value_76, value_79, value_82, value_85)
                    return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31), (state, capture0, capture1, capture2, capture3, capture4,))
                value_86 = value_71(value_62, value_64, value_66, value_68, value_70)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_87 = value_60.invoke(value_86)
            except _Thrown as value_55:
                if value_55.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l34_ff37ecc8ca_87 = _Cell(value_55.value)
                    value_89 = local_t2p_l25_e68f9c066f_0
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                    value_92 = local_t2p_l34_ff37ecc8ca_87._value if not local_t2p_l34_ff37ecc8ca_87._state else local_t2p_l34_ff37ecc8ca_87.get()
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_93 = value_91.invoke(value_92)
                else:
                    raise
        except BaseException as value_55:
            value_54 = value_55
        if not isinstance(value_54, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_54):
                    pass
            except BaseException as value_55:
                value_54 = value_55
        if value_54 is not None:
            raise value_54
        raise _Return(True)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92 = False
def fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92(state, local_t2p_l35_b2aa569bbd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l35_b2aa569bbd_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        if value_2 is not None:
            raise value_2
        value_3._cell(5).value = False
        value_7 = None
        try:
            value_9 = local_t2p_l35_b2aa569bbd_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_7 is not None:
            raise value_7
        value_8._cell(1).value = value_12
        value_13 = None
        try:
            value_15 = local_t2p_l35_b2aa569bbd_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_13 is not None:
            raise value_13
        value_14._cell(2).value = value_18
        local_t2p_l36_817f2a98e4_18 = 0.0
        while True:
            value_20 = local_t2p_l36_817f2a98e4_18
            value_21 = local_t2p_l35_b2aa569bbd_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_20 < value_27
            value_29 = value_28
            if not value_29:
                break
            try:
                value_30 = None
                try:
                    value_32 = local_t2p_l35_b2aa569bbd_0
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = local_t2p_l36_817f2a98e4_18
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_39 = value_35.cells[value_38]
                    value_39 = value_39._value if not value_39._state else value_39.get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_31 = value_40
                except PortableFault as value_41:
                    value_30 = value_41
                    value_31 = None
                if value_30 is not None:
                    raise value_30
                value_31._cell(1).value = False
                value_42 = None
                try:
                    value_44 = local_t2p_l35_b2aa569bbd_0
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l36_817f2a98e4_18
                    value_49 = value_48
                    if math.isnan(value_49):
                        value_49 = 0
                    elif math.isinf(value_49):
                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                    else:
                        value_49 = int(value_49)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_50 < 0 or value_50 >= len(value_47.cells):
                        raise PortableFault(1, None)
                    value_51 = value_47.cells[value_50]
                    value_51 = value_51._value if not value_51._state else value_51.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_43 = value_52
                except PortableFault as value_53:
                    value_42 = value_53
                    value_43 = None
                value_54 = fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace(state)
                if value_42 is not None:
                    raise value_42
                value_43._cell(0).value = value_54
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_55 = local_t2p_l36_817f2a98e4_18
                value_56 = value_55 + 1.0
                local_t2p_l36_817f2a98e4_18 = value_56
            except _Continue:
                continue
            except _Break:
                break
        value_57 = None
        try:
            value_59 = local_t2p_l35_b2aa569bbd_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_58 = value_60
        except PortableFault as value_61:
            value_57 = value_61
            value_58 = None
        value_62 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_62 = _Cell(value_62)
        value_64 = local_t2p_l37_91a9f6584d_62
        value_65 = value_64
        if value_57 is not None:
            raise value_57
        value_58._cell(4).value = value_65
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533(state) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f(state, local_t2p_l38_1ba6fabe56_0) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a(state, local_t2p_l39_f5e4bdac94_0) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a"
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: permission exceptions require the main process error reporter", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3, local_t2p_l44_98e87f3811_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
        local_t2p_l42_cf6373f4d7_2 = local_t2p_l42_cf6373f4d7_2._value if not local_t2p_l42_cf6373f4d7_2._state else local_t2p_l42_cf6373f4d7_2.get()
        local_t2p_l43_afdf41e8b9_3 = local_t2p_l43_afdf41e8b9_3._value if not local_t2p_l43_afdf41e8b9_3._state else local_t2p_l43_afdf41e8b9_3.get()
        local_t2p_l44_98e87f3811_4 = local_t2p_l44_98e87f3811_4._value if not local_t2p_l44_98e87f3811_4._state else local_t2p_l44_98e87f3811_4.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb = True
    try:
        value_6 = local_t2p_l44_98e87f3811_4
        value_7 = local_t2p_l44_98e87f3811_4
        value_8 = local_t2p_l40_8779ef86a9_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l41_2e65edf862_1
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l42_cf6373f4d7_2
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l43_afdf41e8b9_3
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_9, value_12, value_15, value_17], 4)
        local_t2p_l45_43479e4ff3_18 = _Cell(value_18)
        value_20 = local_t2p_l45_43479e4ff3_18
        value_21 = value_20
        value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221 = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221, unit_6ec0dbd18efc, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221 = True
    try:
        value_4 = local_t2p_l48_6e13c3f6c3_2
        value_5 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_4, 0.0, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        local_t2p_l49_dfa465f779_6 = value_6
        value_8 = local_t2p_l46_1d7e83e9bb_0
        value_9 = local_t2p_l47_e24738c294_1
        value_10 = local_t2p_l49_dfa465f779_6
        value_11 = fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, value_8, value_9, value_10, True)
        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31 = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3, local_t2p_l54_0591951947_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
        local_t2p_l52_4223434bf1_2 = local_t2p_l52_4223434bf1_2._value if not local_t2p_l52_4223434bf1_2._state else local_t2p_l52_4223434bf1_2.get()
        local_t2p_l53_5fc9cb59f5_3 = local_t2p_l53_5fc9cb59f5_3._value if not local_t2p_l53_5fc9cb59f5_3._state else local_t2p_l53_5fc9cb59f5_3.get()
        local_t2p_l54_0591951947_4 = local_t2p_l54_0591951947_4._value if not local_t2p_l54_0591951947_4._state else local_t2p_l54_0591951947_4.get()
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31 = True
    try:
        value_6 = local_t2p_l53_5fc9cb59f5_3
        value_7 = local_t2p_l53_5fc9cb59f5_3
        value_8 = local_t2p_l50_a93244f920_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l51_495981ac44_1
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l54_0591951947_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l52_4223434bf1_2
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_9, value_12, value_14, value_16], 4)
        local_t2p_l55_88de113ff7_17 = _Cell(value_17)
        value_19 = local_t2p_l55_88de113ff7_17
        value_20 = value_19
        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value
