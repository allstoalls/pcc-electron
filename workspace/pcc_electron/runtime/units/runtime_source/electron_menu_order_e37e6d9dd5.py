# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6d656e755f6f726465725f7473_s4a734d656e75496e7472696e736963735f333237"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_array_dbe42cc09c(self):
        return self._cell(0)

    @property
    def _slot_methods_3f3867313a(self):
        return self._cell(1)

    @property
    def _slot_object_2958d416d0(self):
        return self._cell(2)

    @property
    def _slot_hasOwn_0a3f6b2efb(self):
        return self._cell(3)

    @property
    def _slot_isArray_5d1f973152(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba(state):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba"
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "prototype", True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = _Vector([], 0)
        local_t2p_l2_2f5406a576_4 = _Cell(value_4)
        value_6 = local_t2p_l2_2f5406a576_4
        value_7 = value_6
        local_t2p_l3_4724bf89c3_7 = value_7
        local_t2p_l4_683efe3e44_8 = 0.0
        while True:
            value_10 = local_t2p_l4_683efe3e44_8
            value_11 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d
            value_11 = value_11._value if not value_11._state else value_11.get()
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l3_4724bf89c3_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l1_135d58562b_2
                value_21 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l4_683efe3e44_8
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
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_26, True)
                value_28 = value_19.capacity
                try:
                    value_19.cells.append(_Cell(value_27))
                    value_29 = len(value_19.cells)
                    value_19.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                    if value_19.capacity != value_28:
                        value_19.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l4_683efe3e44_8
                value_31 = value_30 + 1.0
                local_t2p_l4_683efe3e44_8 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = local_t2p_l1_135d58562b_2
        value_33 = local_t2p_l3_4724bf89c3_7
        value_34 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_35 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "hasOwn", True)
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "isArray", True)
        value_39 = Type_t2p_rt_electron_menu_order_ts_JsMenuIntr_f9391b167e(value_32, value_33, value_34, value_36, value_38)
        local_t2p_l5_b0cb50bf84_39 = _Cell(value_39)
        value_41 = local_t2p_l5_b0cb50bf84_39
        value_42 = value_41
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03 = True
    try:
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "isArray", True)
        value_5 = local_t2p_l6_67104717c4_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_7, True)
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron menu ordering requires its original Array.isArray", True)
            return None
        else:
            pass
        local_t2p_l8_73d7c64049_10 = 0.0
        while True:
            value_12 = local_t2p_l8_73d7c64049_10
            value_13 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d
            value_13 = value_13._value if not value_13._state else value_13.get()
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l6_67104717c4_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                value_23 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d
                value_23 = value_23._value if not value_23._state else value_23.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l8_73d7c64049_10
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
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, value_28, True)
                value_30 = local_t2p_l6_67104717c4_0
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l8_73d7c64049_10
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
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_29, value_37, True)
                value_39 = not (value_38)
                if value_39:
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron menu ordering requires its original array intrinsics", True)
                    return None
                else:
                    pass
                value_41 = local_t2p_l7_cf2c831fd4_1
                value_42 = value_41.tag
                value_43 = value_42 == 7
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l7_cf2c831fd4_1
                    value_46 = state.global_t2p_rt_electron_menu_order_ts_methods_43_d308179d1d
                    value_46 = value_46._value if not value_46._state else value_46.get()
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l8_73d7c64049_10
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
                    value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_45, value_51, True)
                    value_44 = value_52
                if value_44:
                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron menu ordering with own array method overrides needs admission", True)
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_54 = local_t2p_l8_73d7c64049_10
                value_55 = value_54 + 1.0
                local_t2p_l8_73d7c64049_10 = value_55
            except _Continue:
                continue
            except _Break:
                break
        value_56 = local_t2p_l6_67104717c4_0
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "hasOwn", True)
        value_60 = local_t2p_l6_67104717c4_0
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[3].get() if value_61._addressed & (1 << 3) else value_61._fields[3])
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_59, value_62, True)
        value_64 = not (value_63)
        if value_64:
            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron menu ordering requires its original Object.hasOwn", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80 = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_3, True)
        local_t2p_l11_3de17e38ad_4 = value_4
        value_6 = None
        try:
            try:
                value_8 = local_t2p_l11_3de17e38ad_4
                value_9 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_8, 0.0, True)
                local_t2p_l12_ce5cecb714_9 = value_9
                while True:
                    value_11 = local_t2p_l12_ce5cecb714_9
                    value_12 = value_11 >= 0.0
                    value_13 = value_12
                    if not value_13:
                        break
                    try:
                        value_14 = local_t2p_l10_bfb1783f2d_1
                        value_15 = local_t2p_l11_3de17e38ad_4
                        value_16 = local_t2p_l12_ce5cecb714_9
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_15, value_16, True)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_18 = value_14.invoke(value_17)
                        if value_18:
                            def value_19():
                                nonlocal local_t2p_l10_bfb1783f2d_1, local_t2p_l12_ce5cecb714_9, local_t2p_l9_48b1474cb7_0
                                value_20 = local_t2p_l11_3de17e38ad_4
                                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_20, True)
                                raise _Return(True)
                            value_19()
                        else:
                            pass
                        value_22 = local_t2p_l11_3de17e38ad_4
                        value_23 = local_t2p_l12_ce5cecb714_9
                        value_24 = value_23 + 1.0
                        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_22, value_24, True)
                        local_t2p_l12_ce5cecb714_9 = value_25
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
            except _Thrown as value_7:
                if value_7.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l13_7c5e0b83ce_25 = _Cell(value_7.value)
                    value_27 = None
                    try:
                        try:
                            def value_29():
                                nonlocal local_t2p_l10_bfb1783f2d_1, local_t2p_l9_48b1474cb7_0
                                value_30 = local_t2p_l11_3de17e38ad_4
                                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_30, True)
                            value_29()
                        except _Thrown as value_28:
                            if value_28.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l14_1e0578a88a_31 = _Cell(value_28.value)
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
                    value_33 = local_t2p_l13_7c5e0b83ce_25._value if not local_t2p_l13_7c5e0b83ce_25._state else local_t2p_l13_7c5e0b83ce_25.get()
                    value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_33, True)
                else:
                    raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    pass
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        raise _Return(False)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    try:
        value_3 = local_t2p_l15_c11a0aeb31_0
        value_4 = local_t2p_l16_0ee134e0ea_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = value_7.clone() if value_7 is not None else None
                value_9 = _Cell(value_8)
                return value_6(value_9)
            return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe), (state, capture0,))
        value_10 = value_6(value_5)
        value_11 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_3, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c = False
def fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, local_t2p_l17_abcbcd630c_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l18_8601e4b9fd_2 = _Cell(value_2)
        value_4 = local_t2p_l18_8601e4b9fd_2
        value_5 = value_4
        local_t2p_l19_4c1a73dcb3_5 = value_5
        value_7 = local_t2p_l17_abcbcd630c_0
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "length", True)
        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_8, True)
        local_t2p_l20_414de710bd_9 = value_9
        local_t2p_l21_5df930dc86_10 = 0.0
        while True:
            value_12 = local_t2p_l21_5df930dc86_10
            value_13 = local_t2p_l20_414de710bd_9
            value_14 = value_12 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l17_abcbcd630c_0
                value_17 = local_t2p_l21_5df930dc86_10
                local_t2p_l22_ac72df1520_17 = value_17
                value_19 = local_t2p_l22_ac72df1520_17
                value_20 = value_19 == 0.0
                if value_20:
                    value_21 = "0"
                else:
                    value_22 = local_t2p_l22_ac72df1520_17
                    value_23 = _t2p_float_text(value_22, 64, "Decimal")
                    value_21 = value_23
                value_24 = value_21
                value_25 = "" + value_24
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_16, value_25, True)
                if value_26:
                    value_27 = local_t2p_l19_4c1a73dcb3_5
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = local_t2p_l17_abcbcd630c_0
                    value_30 = local_t2p_l21_5df930dc86_10
                    value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_29, value_30, True)
                    value_32 = value_28.capacity
                    try:
                        value_28.cells.append(_Cell(value_31))
                        value_33 = len(value_28.cells)
                        value_28.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                        if value_28.capacity != value_32:
                            value_28.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l21_5df930dc86_10
                value_35 = value_34 + 1.0
                local_t2p_l21_5df930dc86_10 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l19_4c1a73dcb3_5
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0 = False
def fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, local_t2p_l23_70c7383ef8_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0 = True
    try:
        value_2 = local_t2p_l23_70c7383ef8_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "type", True)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_3, value_4, True)
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l23_70c7383ef8_0
            value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "before", True)
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
            value_10 = not (value_9)
            value_6 = value_10
        value_11 = value_6
        if value_6:
            value_12 = local_t2p_l23_70c7383ef8_0
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "after", True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
            value_15 = not (value_14)
            value_11 = value_15
        value_16 = value_11
        if value_11:
            value_17 = local_t2p_l23_70c7383ef8_0
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "beforeGroupContaining", True)
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
            value_20 = not (value_19)
            value_16 = value_20
        value_21 = value_16
        if value_16:
            value_22 = local_t2p_l23_70c7383ef8_0
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "afterGroupContaining", True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
            value_25 = not (value_24)
            value_21 = value_25
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = False
def fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da = True
    try:
        local_t2p_l27_bbe1d21ecf_3 = 0.0
        while True:
            value_5 = local_t2p_l27_bbe1d21ecf_3
            value_6 = local_t2p_l24_80c640f929_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_5 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l27_bbe1d21ecf_3
                value_14 = local_t2p_l26_3953cfda15_2
                value_15 = value_13 != value_14
                if value_15:
                    value_16 = local_t2p_l24_80c640f929_0
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_18 = local_t2p_l27_bbe1d21ecf_3
                    value_19 = value_18
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_17.cells):
                        raise PortableFault(1, None)
                    value_21 = value_17.cells[value_20]
                    value_21 = value_21._value if not value_21._state else value_21.get()
                    local_t2p_l28_fa5f01525c_21 = value_21
                    local_t2p_l29_4c5d1997b2_22 = 0.0
                    while True:
                        value_24 = local_t2p_l29_4c5d1997b2_22
                        value_25 = local_t2p_l28_fa5f01525c_21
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
                            value_32 = local_t2p_l28_fa5f01525c_21
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32._value if not value_32._state else value_32.get()
                            value_34 = local_t2p_l29_4c5d1997b2_22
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
                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "id", True)
                            value_39 = local_t2p_l25_e68f9c066f_1
                            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_39, True)
                            if value_40:
                                def value_41():
                                    nonlocal local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l29_4c5d1997b2_22
                                    value_42 = local_t2p_l27_bbe1d21ecf_3
                                    return (value_42,)
                                _forwarded = value_41()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_43 = local_t2p_l29_4c5d1997b2_22
                            value_44 = value_43 + 1.0
                            local_t2p_l29_4c5d1997b2_22 = value_44
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l27_bbe1d21ecf_3
                value_46 = value_45 + 1.0
                local_t2p_l27_bbe1d21ecf_3 = value_46
            except _Continue:
                continue
            except _Break:
                break
        value_47 = -(1.0)
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb = False
def fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb = True
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = local_t2p_l31_c45a39a612_1
        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_3, value_4, True)
        if value_5:
            return True
        else:
            pass
        value_6 = local_t2p_l30_f4b3324412_0
        value_7 = value_6.tag
        value_8 = value_7 == 3
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l31_c45a39a612_1
            value_11 = value_10.tag
            value_12 = value_11 == 3
            value_9 = value_12
        value_13 = value_9
        if value_9:
            value_14 = local_t2p_l30_f4b3324412_0
            if value_14.tag != 3:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = local_t2p_l30_f4b3324412_0
            if value_16.tag != 3:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = value_15 != value_17
            value_13 = value_18
        value_19 = value_13
        if value_13:
            value_20 = local_t2p_l31_c45a39a612_1
            if value_20.tag != 3:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = local_t2p_l31_c45a39a612_1
            if value_22.tag != 3:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            value_24 = value_21 != value_23
            value_19 = value_24
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
        local_t2p_l34_ff37ecc8ca_2 = local_t2p_l34_ff37ecc8ca_2._value if not local_t2p_l34_ff37ecc8ca_2._state else local_t2p_l34_ff37ecc8ca_2.get()
        local_t2p_l35_b2aa569bbd_3 = local_t2p_l35_b2aa569bbd_3._value if not local_t2p_l35_b2aa569bbd_3._state else local_t2p_l35_b2aa569bbd_3.get()
    try:
        value_5 = local_t2p_l34_ff37ecc8ca_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l32_adacdc6612_0
        value_8 = value_7
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_6.cells):
            raise PortableFault(1, None)
        value_10 = value_6.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        if value_10:
            return None
        else:
            pass
        value_11 = None
        try:
            value_13 = local_t2p_l34_ff37ecc8ca_2
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = local_t2p_l32_adacdc6612_0
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 64) - 1)
        if value_11 is not None:
            raise value_11
        if value_18 < 0 or value_18 >= len(value_12.cells):
            raise PortableFault(1, None)
        value_12.cells[value_18].value = True
        value_19 = local_t2p_l33_2273933e52_1
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = local_t2p_l32_adacdc6612_0
        value_22 = value_21
        if math.isnan(value_22):
            value_22 = 0
        elif math.isinf(value_22):
            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
        else:
            value_22 = int(value_22)
        value_23 = int(value_22) & ((1 << 64) - 1)
        if value_23 < 0 or value_23 >= len(value_20.cells):
            raise PortableFault(1, None)
        value_24 = value_20.cells[value_23]
        value_24 = value_24._value if not value_24._state else value_24.get()
        local_t2p_l36_817f2a98e4_24 = value_24
        local_t2p_l37_91a9f6584d_25 = 0.0
        while True:
            value_27 = local_t2p_l37_91a9f6584d_25
            value_28 = local_t2p_l36_817f2a98e4_24
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_27 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l36_817f2a98e4_24
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l37_91a9f6584d_25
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
                value_41 = local_t2p_l33_2273933e52_1
                value_42 = local_t2p_l34_ff37ecc8ca_2
                value_43 = local_t2p_l35_b2aa569bbd_3
                value_44 = fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, value_40, value_41, value_42, value_43, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l37_91a9f6584d_25
                value_46 = value_45 + 1.0
                local_t2p_l37_91a9f6584d_25 = value_46
            except _Continue:
                continue
            except _Break:
                break
        value_47 = local_t2p_l35_b2aa569bbd_3
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = local_t2p_l32_adacdc6612_0
        value_50 = value_48.capacity
        try:
            value_48.cells.append(_Cell(value_49))
            value_51 = len(value_48.cells)
            value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
            if value_48.capacity != value_50:
                value_48.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, local_t2p_l38_1ba6fabe56_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l39_f5e4bdac94_2 = _Cell(value_2)
        value_4 = local_t2p_l39_f5e4bdac94_2
        value_5 = value_4
        local_t2p_l40_8779ef86a9_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l41_2e65edf862_7 = _Cell(value_7)
        value_9 = local_t2p_l41_2e65edf862_7
        value_10 = value_9
        local_t2p_l42_cf6373f4d7_10 = value_10
        local_t2p_l43_afdf41e8b9_11 = 0.0
        while True:
            value_13 = local_t2p_l43_afdf41e8b9_11
            value_14 = local_t2p_l38_1ba6fabe56_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l40_8779ef86a9_5
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(False))
                    value_24 = len(value_22.cells)
                    value_22.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                    if value_22.capacity != value_23:
                        value_22.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l43_afdf41e8b9_11
                value_26 = value_25 + 1.0
                local_t2p_l43_afdf41e8b9_11 = value_26
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l44_98e87f3811_26 = 0.0
        while True:
            value_28 = local_t2p_l44_98e87f3811_26
            value_29 = local_t2p_l38_1ba6fabe56_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l44_98e87f3811_26
                value_37 = local_t2p_l38_1ba6fabe56_0
                value_38 = local_t2p_l40_8779ef86a9_5
                value_39 = local_t2p_l42_cf6373f4d7_10
                value_40 = fn_t2p_rt_electron_menu_order_ts_visit_3048_dfaad2ac97(state, value_36, value_37, value_38, value_39, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_41 = local_t2p_l44_98e87f3811_26
                value_42 = value_41 + 1.0
                local_t2p_l44_98e87f3811_26 = value_42
            except _Continue:
                continue
            except _Break:
                break
        value_43 = local_t2p_l42_cf6373f4d7_10
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476 = False
def fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, local_t2p_l45_43479e4ff3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l46_1d7e83e9bb_2 = _Cell(value_2)
        value_4 = local_t2p_l46_1d7e83e9bb_2
        value_5 = value_4
        local_t2p_l47_e24738c294_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_7 = _Cell(value_7)
        value_9 = local_t2p_l48_6e13c3f6c3_7
        value_10 = value_9
        local_t2p_l49_dfa465f779_10 = value_10
        local_t2p_l50_a93244f920_11 = 0.0
        while True:
            value_13 = local_t2p_l50_a93244f920_11
            value_14 = local_t2p_l45_43479e4ff3_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l47_e24738c294_5
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l45_43479e4ff3_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = local_t2p_l50_a93244f920_11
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
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "id", True)
                value_30 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(value_29))
                    value_31 = len(value_22.cells)
                    value_22.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                    if value_22.capacity != value_30:
                        value_22.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_32 = local_t2p_l49_dfa465f779_10
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = _Vector([], 0)
                local_t2p_l51_495981ac44_34 = _Cell(value_34)
                value_36 = local_t2p_l51_495981ac44_34
                value_37 = value_36
                value_38 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_37))
                    value_39 = len(value_33.cells)
                    value_33.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_33.capacity != value_38:
                        value_33.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l50_a93244f920_11
                value_41 = value_40 + 1.0
                local_t2p_l50_a93244f920_11 = value_41
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l52_4223434bf1_41 = 0.0
        while True:
            value_43 = local_t2p_l52_4223434bf1_41
            value_44 = local_t2p_l45_43479e4ff3_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = len(value_45.cells)
            value_47 = int(value_46) & ((1 << 64) - 1)
            value_48 = float(value_47)
            value_49 = value_43 < value_48
            value_50 = value_49
            if not value_50:
                break
            try:
                value_51 = local_t2p_l45_43479e4ff3_0
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l52_4223434bf1_41
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_56 = value_52.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                local_t2p_l53_5fc9cb59f5_56 = value_56
                value_58 = local_t2p_l52_4223434bf1_41
                local_t2p_l54_0591951947_58 = value_58
                value_60 = local_t2p_l53_5fc9cb59f5_56
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "before", True)
                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
                if value_62:
                    value_63 = local_t2p_l53_5fc9cb59f5_56
                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "before", True)
                    value_65 = local_t2p_l47_e24738c294_5
                    value_66 = _Cell(value_65)
                    value_67 = local_t2p_l49_dfa465f779_10
                    value_68 = _Cell(value_67)
                    value_69 = local_t2p_l54_0591951947_58
                    value_70 = _Cell(value_69)
                    def value_71(capture0, capture1, capture2):
                        def invoke(argument3):
                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, capture0, capture1, capture2, _Cell(argument3))
                        def clone():
                            value_72 = capture0._value if not capture0._state else capture0.get()
                            value_73 = _Cell(value_72)
                            value_74 = capture1._value if not capture1._state else capture1.get()
                            value_75 = _Cell(value_74)
                            value_76 = capture2._value if not capture2._state else capture2.get()
                            value_77 = _Cell(value_76)
                            return value_71(value_73, value_75, value_77)
                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2), (state, capture0, capture1, capture2,))
                    value_78 = value_71(value_66, value_68, value_70)
                    value_79 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_64, value_78, True)
                else:
                    pass
                value_80 = local_t2p_l53_5fc9cb59f5_56
                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "after", True)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
                if value_82:
                    value_83 = local_t2p_l53_5fc9cb59f5_56
                    value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "after", True)
                    value_85 = local_t2p_l47_e24738c294_5
                    value_86 = _Cell(value_85)
                    value_87 = local_t2p_l49_dfa465f779_10
                    value_88 = _Cell(value_87)
                    value_89 = local_t2p_l54_0591951947_58
                    value_90 = _Cell(value_89)
                    def value_91(capture0, capture1, capture2):
                        def invoke(argument3):
                            return fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, capture0, capture1, capture2, _Cell(argument3))
                        def clone():
                            value_92 = capture0._value if not capture0._state else capture0.get()
                            value_93 = _Cell(value_92)
                            value_94 = capture1._value if not capture1._state else capture1.get()
                            value_95 = _Cell(value_94)
                            value_96 = capture2._value if not capture2._state else capture2.get()
                            value_97 = _Cell(value_96)
                            return value_91(value_93, value_95, value_97)
                        return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470), (state, capture0, capture1, capture2,))
                    value_98 = value_91(value_86, value_88, value_90)
                    value_99 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_84, value_98, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_100 = local_t2p_l52_4223434bf1_41
                value_101 = value_100 + 1.0
                local_t2p_l52_4223434bf1_41 = value_101
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l49_dfa465f779_10
        value_103 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_102, True)
        local_t2p_l55_88de113ff7_103 = value_103
        value_105 = _Vector([], 0)
        local_t2p_l56_3eec12e389_105 = _Cell(value_105)
        value_107 = local_t2p_l56_3eec12e389_105
        value_108 = value_107
        local_t2p_l57_b6d032597d_108 = value_108
        local_t2p_l58_6c79e4146d_109 = 0.0
        while True:
            value_111 = local_t2p_l58_6c79e4146d_109
            value_112 = local_t2p_l55_88de113ff7_103
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = len(value_113.cells)
            value_115 = int(value_114) & ((1 << 64) - 1)
            value_116 = float(value_115)
            value_117 = value_111 < value_116
            value_118 = value_117
            if not value_118:
                break
            try:
                value_119 = local_t2p_l57_b6d032597d_108
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119._value if not value_119._state else value_119.get()
                value_121 = local_t2p_l45_43479e4ff3_0
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121._value if not value_121._state else value_121.get()
                value_123 = local_t2p_l55_88de113ff7_103
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123._value if not value_123._state else value_123.get()
                value_125 = local_t2p_l58_6c79e4146d_109
                value_126 = value_125
                if math.isnan(value_126):
                    value_126 = 0
                elif math.isinf(value_126):
                    value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                else:
                    value_126 = int(value_126)
                value_127 = int(value_126) & ((1 << 64) - 1)
                if value_127 < 0 or value_127 >= len(value_124.cells):
                    raise PortableFault(1, None)
                value_128 = value_124.cells[value_127]
                value_128 = value_128._value if not value_128._state else value_128.get()
                value_129 = value_128
                if math.isnan(value_129):
                    value_129 = 0
                elif math.isinf(value_129):
                    value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                else:
                    value_129 = int(value_129)
                value_130 = int(value_129) & ((1 << 64) - 1)
                if value_130 < 0 or value_130 >= len(value_122.cells):
                    raise PortableFault(1, None)
                value_131 = value_122.cells[value_130]
                value_131 = value_131._value if not value_131._state else value_131.get()
                value_132 = value_120.capacity
                try:
                    value_120.cells.append(_Cell(value_131))
                    value_133 = len(value_120.cells)
                    value_120.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                    if value_120.capacity != value_132:
                        value_120.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_134 = local_t2p_l58_6c79e4146d_109
                value_135 = value_134 + 1.0
                local_t2p_l58_6c79e4146d_109 = value_135
            except _Continue:
                continue
            except _Break:
                break
        value_136 = local_t2p_l57_b6d032597d_108
        return value_136
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = False
def fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, local_t2p_l59_1390630493_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a = True
    try:
        local_t2p_l60_9f8a8b22eb_1 = 0.0
        while True:
            value_3 = local_t2p_l60_9f8a8b22eb_1
            value_4 = local_t2p_l59_1390630493_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_3 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l59_1390630493_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l60_9f8a8b22eb_1
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_16 = value_12.cells[value_15]
                value_16 = value_16._value if not value_16._state else value_16.get()
                local_t2p_l61_2f58a2b6a6_16 = value_16
                local_t2p_l62_b3013a9588_17 = 0.0
                while True:
                    value_19 = local_t2p_l62_b3013a9588_17
                    value_20 = local_t2p_l61_2f58a2b6a6_16
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 < value_24
                    value_26 = value_25
                    if not value_26:
                        break
                    try:
                        value_27 = local_t2p_l61_2f58a2b6a6_16
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = local_t2p_l62_b3013a9588_17
                        value_30 = value_29
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        if value_31 < 0 or value_31 >= len(value_28.cells):
                            raise PortableFault(1, None)
                        value_32 = value_28.cells[value_31]
                        value_32 = value_32._value if not value_32._state else value_32.get()
                        local_t2p_l63_db453540ac_32 = value_32
                        value_34 = _Vector([], 0)
                        local_t2p_l64_adcd6ff785_34 = _Cell(value_34)
                        value_36 = local_t2p_l64_adcd6ff785_34
                        value_37 = value_36
                        local_t2p_l65_f9c133897b_37 = value_37
                        value_39 = local_t2p_l63_db453540ac_32
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "before", True)
                        local_t2p_l66_5e235f308e_40 = _Cell(value_40)
                        value_42 = local_t2p_l66_5e235f308e_40._value if not local_t2p_l66_5e235f308e_40._state else local_t2p_l66_5e235f308e_40.get()
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
                        value_44 = not (value_43)
                        if value_44:
                            def value_45():
                                nonlocal local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17
                                value_46 = _Vector([], 0)
                                local_t2p_l67_c324e1f797_46 = _Cell(value_46)
                                value_48 = local_t2p_l67_c324e1f797_46
                                value_49 = value_48
                                return value_49
                            value_50 = value_45()
                            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_50, True)
                            local_t2p_l66_5e235f308e_40._value = value_51
                            local_t2p_l66_5e235f308e_40._state = 0
                        else:
                            pass
                        value_52 = local_t2p_l66_5e235f308e_40._value if not local_t2p_l66_5e235f308e_40._state else local_t2p_l66_5e235f308e_40.get()
                        value_53 = local_t2p_l65_f9c133897b_37
                        value_54 = _Cell(value_53)
                        def value_55(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, capture0, _Cell(argument1))
                            def clone():
                                value_56 = capture0._value if not capture0._state else capture0.get()
                                value_57 = _Cell(value_56)
                                return value_55(value_57)
                            return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f), (state, capture0,))
                        value_58 = value_55(value_54)
                        value_59 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_52, value_58, True)
                        value_60 = local_t2p_l63_db453540ac_32
                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "after", True)
                        local_t2p_l68_7c1e8a52bd_61 = _Cell(value_61)
                        value_63 = local_t2p_l68_7c1e8a52bd_61._value if not local_t2p_l68_7c1e8a52bd_61._state else local_t2p_l68_7c1e8a52bd_61.get()
                        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
                        value_65 = not (value_64)
                        if value_65:
                            def value_66():
                                nonlocal local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17
                                value_67 = _Vector([], 0)
                                local_t2p_l69_b7c6e616fa_67 = _Cell(value_67)
                                value_69 = local_t2p_l69_b7c6e616fa_67
                                value_70 = value_69
                                return value_70
                            value_71 = value_66()
                            value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_71, True)
                            local_t2p_l68_7c1e8a52bd_61._value = value_72
                            local_t2p_l68_7c1e8a52bd_61._state = 0
                        else:
                            pass
                        value_73 = local_t2p_l68_7c1e8a52bd_61._value if not local_t2p_l68_7c1e8a52bd_61._state else local_t2p_l68_7c1e8a52bd_61.get()
                        value_74 = local_t2p_l65_f9c133897b_37
                        value_75 = _Cell(value_74)
                        def value_76(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, capture0, _Cell(argument1))
                            def clone():
                                value_77 = capture0._value if not capture0._state else capture0.get()
                                value_78 = _Cell(value_77)
                                return value_76(value_78)
                            return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9), (state, capture0,))
                        value_79 = value_76(value_75)
                        value_80 = fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_73, value_79, True)
                        local_t2p_l70_df915044d4_80 = 0.0
                        while True:
                            value_82 = local_t2p_l70_df915044d4_80
                            value_83 = local_t2p_l65_f9c133897b_37
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83._value if not value_83._state else value_83.get()
                            value_85 = len(value_84.cells)
                            value_86 = int(value_85) & ((1 << 64) - 1)
                            value_87 = float(value_86)
                            value_88 = value_82 < value_87
                            value_89 = value_88
                            if not value_89:
                                break
                            try:
                                def value_90():
                                    nonlocal local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_80
                                    value_91 = local_t2p_l59_1390630493_0
                                    value_92 = local_t2p_l65_f9c133897b_37
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92._value if not value_92._state else value_92.get()
                                    value_94 = local_t2p_l70_df915044d4_80
                                    value_95 = value_94
                                    if math.isnan(value_95):
                                        value_95 = 0
                                    elif math.isinf(value_95):
                                        value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                    else:
                                        value_95 = int(value_95)
                                    value_96 = int(value_95) & ((1 << 64) - 1)
                                    if value_96 < 0 or value_96 >= len(value_93.cells):
                                        raise PortableFault(1, None)
                                    value_97 = value_93.cells[value_96]
                                    value_97 = value_97._value if not value_97._state else value_97.get()
                                    value_98 = local_t2p_l60_9f8a8b22eb_1
                                    value_99 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_91, value_97, value_98, True)
                                    local_t2p_l71_410ee583b3_99 = value_99
                                    value_101 = local_t2p_l71_410ee583b3_99
                                    value_102 = value_101 >= 0.0
                                    if value_102:
                                        local_t2p_l72_8a8b358134_102 = 0.0
                                        while True:
                                            value_104 = local_t2p_l72_8a8b358134_102
                                            value_105 = local_t2p_l61_2f58a2b6a6_16
                                            if value_105 is None:
                                                raise PortableFault(1, None)
                                            value_106 = value_105._value if not value_105._state else value_105.get()
                                            value_107 = len(value_106.cells)
                                            value_108 = int(value_107) & ((1 << 64) - 1)
                                            value_109 = float(value_108)
                                            value_110 = value_104 < value_109
                                            value_111 = value_110
                                            if not value_111:
                                                break
                                            try:
                                                value_112 = local_t2p_l59_1390630493_0
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112._value if not value_112._state else value_112.get()
                                                value_114 = local_t2p_l71_410ee583b3_99
                                                value_115 = value_114
                                                if math.isnan(value_115):
                                                    value_115 = 0
                                                elif math.isinf(value_115):
                                                    value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                                else:
                                                    value_115 = int(value_115)
                                                value_116 = int(value_115) & ((1 << 64) - 1)
                                                if value_116 < 0 or value_116 >= len(value_113.cells):
                                                    raise PortableFault(1, None)
                                                value_117 = value_113.cells[value_116]
                                                value_117 = value_117._value if not value_117._state else value_117.get()
                                                if value_117 is None:
                                                    raise PortableFault(1, None)
                                                value_118 = value_117._value if not value_117._state else value_117.get()
                                                value_119 = local_t2p_l61_2f58a2b6a6_16
                                                if value_119 is None:
                                                    raise PortableFault(1, None)
                                                value_120 = value_119._value if not value_119._state else value_119.get()
                                                value_121 = local_t2p_l72_8a8b358134_102
                                                value_122 = value_121
                                                if math.isnan(value_122):
                                                    value_122 = 0
                                                elif math.isinf(value_122):
                                                    value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                                else:
                                                    value_122 = int(value_122)
                                                value_123 = int(value_122) & ((1 << 64) - 1)
                                                if value_123 < 0 or value_123 >= len(value_120.cells):
                                                    raise PortableFault(1, None)
                                                value_124 = value_120.cells[value_123]
                                                value_124 = value_124._value if not value_124._state else value_124.get()
                                                value_125 = value_118.capacity
                                                try:
                                                    value_118.cells.append(_Cell(value_124))
                                                    value_126 = len(value_118.cells)
                                                    value_118.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                                                    if value_118.capacity != value_125:
                                                        value_118.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                value_127 = local_t2p_l72_8a8b358134_102
                                                value_128 = value_127 + 1.0
                                                local_t2p_l72_8a8b358134_102 = value_128
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                        value_129 = local_t2p_l60_9f8a8b22eb_1
                                        local_t2p_l73_0c46b7f83c_129 = value_129
                                        while True:
                                            value_131 = local_t2p_l73_0c46b7f83c_129
                                            value_132 = value_131 + 1.0
                                            value_133 = local_t2p_l59_1390630493_0
                                            if value_133 is None:
                                                raise PortableFault(1, None)
                                            value_134 = value_133._value if not value_133._state else value_133.get()
                                            value_135 = len(value_134.cells)
                                            value_136 = int(value_135) & ((1 << 64) - 1)
                                            value_137 = float(value_136)
                                            value_138 = value_132 < value_137
                                            value_139 = value_138
                                            if not value_139:
                                                break
                                            try:
                                                value_140 = None
                                                try:
                                                    value_142 = local_t2p_l59_1390630493_0
                                                    if value_142 is None:
                                                        raise PortableFault(1, None)
                                                    value_143 = value_142._value if not value_142._state else value_142.get()
                                                    value_141 = value_143
                                                except PortableFault as value_144:
                                                    value_140 = value_144
                                                    value_141 = None
                                                value_145 = local_t2p_l73_0c46b7f83c_129
                                                value_146 = value_145
                                                if math.isnan(value_146):
                                                    value_146 = 0
                                                elif math.isinf(value_146):
                                                    value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                                else:
                                                    value_146 = int(value_146)
                                                value_147 = int(value_146) & ((1 << 64) - 1)
                                                value_148 = local_t2p_l59_1390630493_0
                                                if value_148 is None:
                                                    raise PortableFault(1, None)
                                                value_149 = value_148._value if not value_148._state else value_148.get()
                                                value_150 = local_t2p_l73_0c46b7f83c_129
                                                value_151 = value_150 + 1.0
                                                value_152 = value_151
                                                if math.isnan(value_152):
                                                    value_152 = 0
                                                elif math.isinf(value_152):
                                                    value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                                else:
                                                    value_152 = int(value_152)
                                                value_153 = int(value_152) & ((1 << 64) - 1)
                                                if value_153 < 0 or value_153 >= len(value_149.cells):
                                                    raise PortableFault(1, None)
                                                value_154 = value_149.cells[value_153]
                                                value_154 = value_154._value if not value_154._state else value_154.get()
                                                if value_140 is not None:
                                                    raise value_140
                                                if value_147 < 0 or value_147 >= len(value_141.cells):
                                                    raise PortableFault(1, None)
                                                value_141.cells[value_147].value = value_154
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                value_155 = local_t2p_l73_0c46b7f83c_129
                                                value_156 = value_155 + 1.0
                                                local_t2p_l73_0c46b7f83c_129 = value_156
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                        value_157 = local_t2p_l59_1390630493_0
                                        if value_157 is None:
                                            raise PortableFault(1, None)
                                        value_158 = value_157._value if not value_157._state else value_157.get()
                                        value_159 = len(value_158.cells)
                                        value_160 = int(value_159) & ((1 << 64) - 1)
                                        value_161 = value_160 > 0
                                        if value_161:
                                            value_162 = local_t2p_l59_1390630493_0
                                            value_163 = local_t2p_l59_1390630493_0
                                            if value_163 is None:
                                                raise PortableFault(1, None)
                                            value_164 = value_163._value if not value_163._state else value_163.get()
                                            value_165 = len(value_164.cells)
                                            value_166 = int(value_165) & ((1 << 64) - 1)
                                            value_167 = value_166 - 1
                                            value_168 = int(value_167) & ((1 << 64) - 1)
                                            if value_162 is None:
                                                raise PortableFault(1, None)
                                            value_169 = value_162._value if not value_162._state else value_162.get()
                                            if value_168 < 0 or value_168 > len(value_169.cells):
                                                raise PortableFault(1, None)
                                            for value_170 in value_169.cells[value_168:]:
                                                value_170.clear()
                                            del value_169.cells[value_168:]
                                        else:
                                            pass
                                        raise _Return(True)
                                    else:
                                        pass
                                value_90()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                def value_171():
                                    nonlocal local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l62_b3013a9588_17, local_t2p_l70_df915044d4_80
                                    value_172 = local_t2p_l70_df915044d4_80
                                    value_173 = value_172 + 1.0
                                    local_t2p_l70_df915044d4_80 = value_173
                                value_171()
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_174 = local_t2p_l62_b3013a9588_17
                        value_175 = value_174 + 1.0
                        local_t2p_l62_b3013a9588_17 = value_175
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_176 = local_t2p_l60_9f8a8b22eb_1
                value_177 = value_176 + 1.0
                local_t2p_l60_9f8a8b22eb_1 = value_177
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3 = False
def fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, local_t2p_l74_dfd2936577_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l75_8904cfc5f1_2 = _Cell(value_2)
        value_4 = local_t2p_l75_8904cfc5f1_2
        value_5 = value_4
        local_t2p_l76_7abea40ec6_5 = value_5
        local_t2p_l77_93acd82ba8_6 = 0.0
        while True:
            value_8 = local_t2p_l77_93acd82ba8_6
            value_9 = local_t2p_l74_dfd2936577_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l76_7abea40ec6_5
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = _Vector([], 0)
                local_t2p_l78_74f2c69a00_18 = _Cell(value_18)
                value_20 = local_t2p_l78_74f2c69a00_18
                value_21 = value_20
                value_22 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_21))
                    value_23 = len(value_17.cells)
                    value_17.capacity = value_22 if value_23 <= value_22 else max(value_23, max(1, value_22 * 2))
                    if value_17.capacity != value_22:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_24 = local_t2p_l77_93acd82ba8_6
                value_25 = value_24 + 1.0
                local_t2p_l77_93acd82ba8_6 = value_25
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l79_e582939d8a_25 = 0.0
        while True:
            value_27 = local_t2p_l79_e582939d8a_25
            value_28 = local_t2p_l74_dfd2936577_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_27 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l74_dfd2936577_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l79_e582939d8a_25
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
                local_t2p_l80_57d75c6e32_40 = value_40
                value_42 = local_t2p_l79_e582939d8a_25
                local_t2p_l81_ac80d6242e_42 = value_42
                local_t2p_l82_620cd159b2_43 = False
                local_t2p_l83_8862fa430a_44 = 0.0
                while True:
                    value_46 = local_t2p_l83_8862fa430a_44
                    value_47 = local_t2p_l80_57d75c6e32_40
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = len(value_48.cells)
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    value_51 = float(value_50)
                    value_52 = value_46 < value_51
                    value_53 = value_52
                    if value_52:
                        value_54 = local_t2p_l82_620cd159b2_43
                        value_55 = not (value_54)
                        value_53 = value_55
                    value_56 = value_53
                    if not value_56:
                        break
                    try:
                        value_57 = local_t2p_l80_57d75c6e32_40
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_59 = local_t2p_l83_8862fa430a_44
                        value_60 = value_59
                        if math.isnan(value_60):
                            value_60 = 0
                        elif math.isinf(value_60):
                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                        else:
                            value_60 = int(value_60)
                        value_61 = int(value_60) & ((1 << 64) - 1)
                        if value_61 < 0 or value_61 >= len(value_58.cells):
                            raise PortableFault(1, None)
                        value_62 = value_58.cells[value_61]
                        value_62 = value_62._value if not value_62._state else value_62.get()
                        local_t2p_l84_b80febd6a6_62 = value_62
                        value_64 = local_t2p_l84_b80febd6a6_62
                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "beforeGroupContaining", True)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
                        if value_66:
                            value_67 = local_t2p_l84_b80febd6a6_62
                            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "beforeGroupContaining", True)
                            value_69 = local_t2p_l74_dfd2936577_0
                            value_70 = _Cell(value_69)
                            value_71 = local_t2p_l76_7abea40ec6_5
                            value_72 = _Cell(value_71)
                            value_73 = local_t2p_l81_ac80d6242e_42
                            value_74 = _Cell(value_73)
                            def value_75(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_76 = capture0._value if not capture0._state else capture0.get()
                                    value_77 = _Cell(value_76)
                                    value_78 = capture1._value if not capture1._state else capture1.get()
                                    value_79 = _Cell(value_78)
                                    value_80 = capture2._value if not capture2._state else capture2.get()
                                    value_81 = _Cell(value_80)
                                    return value_75(value_77, value_79, value_81)
                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868), (state, capture0, capture1, capture2,))
                            value_82 = value_75(value_70, value_72, value_74)
                            value_83 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_68, value_82, True)
                            local_t2p_l82_620cd159b2_43 = value_83
                        else:
                            pass
                        value_84 = local_t2p_l82_620cd159b2_43
                        value_85 = not (value_84)
                        value_86 = value_85
                        if value_85:
                            value_87 = local_t2p_l84_b80febd6a6_62
                            value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "afterGroupContaining", True)
                            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_88, True)
                            value_86 = value_89
                        if value_86:
                            value_90 = local_t2p_l84_b80febd6a6_62
                            value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "afterGroupContaining", True)
                            value_92 = local_t2p_l74_dfd2936577_0
                            value_93 = _Cell(value_92)
                            value_94 = local_t2p_l76_7abea40ec6_5
                            value_95 = _Cell(value_94)
                            value_96 = local_t2p_l81_ac80d6242e_42
                            value_97 = _Cell(value_96)
                            def value_98(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_99 = capture0._value if not capture0._state else capture0.get()
                                    value_100 = _Cell(value_99)
                                    value_101 = capture1._value if not capture1._state else capture1.get()
                                    value_102 = _Cell(value_101)
                                    value_103 = capture2._value if not capture2._state else capture2.get()
                                    value_104 = _Cell(value_103)
                                    return value_98(value_100, value_102, value_104)
                                return _Function(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb), (state, capture0, capture1, capture2,))
                            value_105 = value_98(value_93, value_95, value_97)
                            value_106 = fn_t2p_rt_electron_menu_order_ts_jsMenuSome_d15ff03e80(state, value_91, value_105, True)
                            local_t2p_l82_620cd159b2_43 = value_106
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_107 = local_t2p_l83_8862fa430a_44
                        value_108 = value_107 + 1.0
                        local_t2p_l83_8862fa430a_44 = value_108
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l79_e582939d8a_25
                value_110 = value_109 + 1.0
                local_t2p_l79_e582939d8a_25 = value_110
            except _Continue:
                continue
            except _Break:
                break
        value_111 = local_t2p_l76_7abea40ec6_5
        value_112 = fn_t2p_rt_electron_menu_order_ts_topologica_9781b6ba0d(state, value_111, True)
        local_t2p_l85_d19e62c43f_112 = value_112
        value_114 = _Vector([], 0)
        local_t2p_l86_e42fdd540d_114 = _Cell(value_114)
        value_116 = local_t2p_l86_e42fdd540d_114
        value_117 = value_116
        local_t2p_l87_b8501ed3b0_117 = value_117
        local_t2p_l88_53a4f681e3_118 = 0.0
        while True:
            value_120 = local_t2p_l88_53a4f681e3_118
            value_121 = local_t2p_l85_d19e62c43f_112
            if value_121 is None:
                raise PortableFault(1, None)
            value_122 = value_121._value if not value_121._state else value_121.get()
            value_123 = len(value_122.cells)
            value_124 = int(value_123) & ((1 << 64) - 1)
            value_125 = float(value_124)
            value_126 = value_120 < value_125
            value_127 = value_126
            if not value_127:
                break
            try:
                value_128 = local_t2p_l87_b8501ed3b0_117
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = local_t2p_l74_dfd2936577_0
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130._value if not value_130._state else value_130.get()
                value_132 = local_t2p_l85_d19e62c43f_112
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                value_134 = local_t2p_l88_53a4f681e3_118
                value_135 = value_134
                if math.isnan(value_135):
                    value_135 = 0
                elif math.isinf(value_135):
                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                else:
                    value_135 = int(value_135)
                value_136 = int(value_135) & ((1 << 64) - 1)
                if value_136 < 0 or value_136 >= len(value_133.cells):
                    raise PortableFault(1, None)
                value_137 = value_133.cells[value_136]
                value_137 = value_137._value if not value_137._state else value_137.get()
                value_138 = value_137
                if math.isnan(value_138):
                    value_138 = 0
                elif math.isinf(value_138):
                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                else:
                    value_138 = int(value_138)
                value_139 = int(value_138) & ((1 << 64) - 1)
                if value_139 < 0 or value_139 >= len(value_131.cells):
                    raise PortableFault(1, None)
                value_140 = value_131.cells[value_139]
                value_140 = value_140._value if not value_140._state else value_140.get()
                value_141 = value_129.capacity
                try:
                    value_129.cells.append(_Cell(value_140))
                    value_142 = len(value_129.cells)
                    value_129.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                    if value_129.capacity != value_141:
                        value_129.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_143 = local_t2p_l88_53a4f681e3_118
                value_144 = value_143 + 1.0
                local_t2p_l88_53a4f681e3_118 = value_144
            except _Continue:
                continue
            except _Break:
                break
        value_145 = local_t2p_l87_b8501ed3b0_117
        return value_145
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e"
    if not _by_value:
        local_t2p_l89_8ab40717a2_0 = local_t2p_l89_8ab40717a2_0._value if not local_t2p_l89_8ab40717a2_0._state else local_t2p_l89_8ab40717a2_0.get()
        local_t2p_l90_7eadb0def4_1 = local_t2p_l90_7eadb0def4_1._value if not local_t2p_l90_7eadb0def4_1._state else local_t2p_l90_7eadb0def4_1.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e = True
    try:
        value_3 = local_t2p_l89_8ab40717a2_0
        value_4 = local_t2p_l90_7eadb0def4_1
        value_5 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_3, value_4, True)
        value_6 = _Vector([], 0)
        local_t2p_l91_73f9084c56_6 = _Cell(value_6)
        value_8 = local_t2p_l91_73f9084c56_6
        value_9 = value_8
        local_t2p_l92_887e886a3b_9 = value_9
        value_11 = local_t2p_l90_7eadb0def4_1
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "length", True)
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_12, True)
        local_t2p_l93_bae8f70828_13 = value_13
        local_t2p_l94_457d2acd90_14 = 0.0
        while True:
            value_16 = local_t2p_l94_457d2acd90_14
            value_17 = local_t2p_l93_bae8f70828_13
            value_18 = value_16 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l90_7eadb0def4_1
                value_21 = local_t2p_l94_457d2acd90_14
                local_t2p_l95_83189293b8_21 = value_21
                value_23 = local_t2p_l95_83189293b8_21
                value_24 = value_23 == 0.0
                if value_24:
                    value_25 = "0"
                else:
                    value_26 = local_t2p_l95_83189293b8_21
                    value_27 = _t2p_float_text(value_26, 64, "Decimal")
                    value_25 = value_27
                value_28 = value_25
                value_29 = "" + value_28
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_20, value_29, True)
                if value_30:
                    value_31 = local_t2p_l90_7eadb0def4_1
                    value_32 = local_t2p_l94_457d2acd90_14
                    value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_31, value_32, True)
                    local_t2p_l96_15cb31a92e_33 = value_33
                    value_35 = local_t2p_l96_15cb31a92e_33
                    value_36 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_35, True)
                    if value_36:
                        value_37 = local_t2p_l92_887e886a3b_9
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = local_t2p_l96_15cb31a92e_33
                        value_40 = value_38.capacity
                        try:
                            value_38.cells.append(_Cell(value_39))
                            value_41 = len(value_38.cells)
                            value_38.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                            if value_38.capacity != value_40:
                                value_38.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l94_457d2acd90_14
                value_43 = value_42 + 1.0
                local_t2p_l94_457d2acd90_14 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l90_7eadb0def4_1
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "length", True)
        value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_45, True)
        local_t2p_l97_710aa6b62f_46 = value_46
        value_48 = _Vector([], 0)
        local_t2p_l98_fb80d8a83a_48 = _Cell(value_48)
        value_50 = local_t2p_l98_fb80d8a83a_48
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l99_92f082e013_53 = _Cell(value_53)
        value_55 = local_t2p_l99_92f082e013_53
        value_56 = value_55
        local_t2p_l100_b145b592de_56 = value_56
        local_t2p_l101_11840e347f_57 = 0.0
        while True:
            value_59 = local_t2p_l101_11840e347f_57
            value_60 = local_t2p_l97_710aa6b62f_46
            value_61 = value_59 < value_60
            value_62 = value_61
            if not value_62:
                break
            try:
                value_63 = local_t2p_l90_7eadb0def4_1
                value_64 = local_t2p_l101_11840e347f_57
                local_t2p_l102_cfdbf1cea5_64 = value_64
                value_66 = local_t2p_l102_cfdbf1cea5_64
                value_67 = value_66 == 0.0
                if value_67:
                    value_68 = "0"
                else:
                    value_69 = local_t2p_l102_cfdbf1cea5_64
                    value_70 = _t2p_float_text(value_69, 64, "Decimal")
                    value_68 = value_70
                value_71 = value_68
                value_72 = "" + value_71
                value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_63, value_72, True)
                if value_73:
                    value_74 = local_t2p_l90_7eadb0def4_1
                    value_75 = local_t2p_l101_11840e347f_57
                    value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_74, value_75, True)
                    local_t2p_l103_c6600a5705_76 = value_76
                    value_78 = local_t2p_l100_b145b592de_56
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = local_t2p_l100_b145b592de_56
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = len(value_81.cells)
                    value_83 = int(value_82) & ((1 << 64) - 1)
                    value_84 = float(value_83)
                    value_85 = value_84 - 1.0
                    value_86 = value_85
                    if math.isnan(value_86):
                        value_86 = 0
                    elif math.isinf(value_86):
                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                    else:
                        value_86 = int(value_86)
                    value_87 = int(value_86) & ((1 << 64) - 1)
                    if value_87 < 0 or value_87 >= len(value_79.cells):
                        raise PortableFault(1, None)
                    value_88 = value_79.cells[value_87]
                    value_88 = value_88._value if not value_88._state else value_88.get()
                    local_t2p_l104_7e36effbcb_88 = value_88
                    value_90 = local_t2p_l103_c6600a5705_76
                    value_91 = fn_t2p_rt_electron_menu_order_ts_separator__92b23218e0(state, value_90, True)
                    if value_91:
                        value_92 = local_t2p_l104_7e36effbcb_88
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_94 = len(value_93.cells)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        value_96 = float(value_95)
                        value_97 = value_96 > 0.0
                        if value_97:
                            value_98 = local_t2p_l100_b145b592de_56
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = _Vector([], 0)
                            local_t2p_l105_94afa48e74_100 = _Cell(value_100)
                            value_102 = local_t2p_l105_94afa48e74_100
                            value_103 = value_102
                            value_104 = value_99.capacity
                            try:
                                value_99.cells.append(_Cell(value_103))
                                value_105 = len(value_99.cells)
                                value_99.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                if value_99.capacity != value_104:
                                    value_99.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    else:
                        value_106 = local_t2p_l104_7e36effbcb_88
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = local_t2p_l103_c6600a5705_76
                        value_109 = value_107.capacity
                        try:
                            value_107.cells.append(_Cell(value_108))
                            value_110 = len(value_107.cells)
                            value_107.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                            if value_107.capacity != value_109:
                                value_107.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_111 = local_t2p_l101_11840e347f_57
                value_112 = value_111 + 1.0
                local_t2p_l101_11840e347f_57 = value_112
            except _Continue:
                continue
            except _Break:
                break
        value_113 = local_t2p_l100_b145b592de_56
        if value_113 is None:
            raise PortableFault(1, None)
        value_114 = value_113._value if not value_113._state else value_113.get()
        value_115 = local_t2p_l100_b145b592de_56
        if value_115 is None:
            raise PortableFault(1, None)
        value_116 = value_115._value if not value_115._state else value_115.get()
        value_117 = len(value_116.cells)
        value_118 = int(value_117) & ((1 << 64) - 1)
        value_119 = float(value_118)
        value_120 = value_119 - 1.0
        value_121 = value_120
        if math.isnan(value_121):
            value_121 = 0
        elif math.isinf(value_121):
            value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
        else:
            value_121 = int(value_121)
        value_122 = int(value_121) & ((1 << 64) - 1)
        if value_122 < 0 or value_122 >= len(value_114.cells):
            raise PortableFault(1, None)
        value_123 = value_114.cells[value_122]
        value_123 = value_123._value if not value_123._state else value_123.get()
        if value_123 is None:
            raise PortableFault(1, None)
        value_124 = value_123._value if not value_123._state else value_123.get()
        value_125 = len(value_124.cells)
        value_126 = int(value_125) & ((1 << 64) - 1)
        value_127 = float(value_126)
        value_128 = value_127 == 0.0
        if value_128:
            value_129 = local_t2p_l100_b145b592de_56
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_131 = len(value_130.cells)
            value_132 = int(value_131) & ((1 << 64) - 1)
            value_133 = value_132 > 0
            if value_133:
                value_134 = local_t2p_l100_b145b592de_56
                value_135 = local_t2p_l100_b145b592de_56
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = len(value_136.cells)
                value_138 = int(value_137) & ((1 << 64) - 1)
                value_139 = value_138 - 1
                value_140 = int(value_139) & ((1 << 64) - 1)
                if value_134 is None:
                    raise PortableFault(1, None)
                value_141 = value_134._value if not value_134._state else value_134.get()
                if value_140 < 0 or value_140 > len(value_141.cells):
                    raise PortableFault(1, None)
                for value_142 in value_141.cells[value_140:]:
                    value_142.clear()
                del value_141.cells[value_140:]
            else:
                pass
        else:
            pass
        while True:
            value_143 = local_t2p_l100_b145b592de_56
            value_144 = fn_t2p_rt_electron_menu_order_ts_mergeOne_4_f7039ab34a(state, value_143, True)
            value_145 = value_144
            if not value_145:
                break
            try:
                pass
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
        value_146 = _Vector([], 0)
        local_t2p_l106_ce297db04e_146 = _Cell(value_146)
        value_148 = local_t2p_l106_ce297db04e_146
        value_149 = value_148
        local_t2p_l107_4e12ac27c8_149 = value_149
        local_t2p_l108_d9cd7b3475_150 = 0.0
        while True:
            value_152 = local_t2p_l108_d9cd7b3475_150
            value_153 = local_t2p_l100_b145b592de_56
            if value_153 is None:
                raise PortableFault(1, None)
            value_154 = value_153._value if not value_153._state else value_153.get()
            value_155 = len(value_154.cells)
            value_156 = int(value_155) & ((1 << 64) - 1)
            value_157 = float(value_156)
            value_158 = value_152 < value_157
            value_159 = value_158
            if not value_159:
                break
            try:
                value_160 = local_t2p_l107_4e12ac27c8_149
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = local_t2p_l100_b145b592de_56
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162._value if not value_162._state else value_162.get()
                value_164 = local_t2p_l108_d9cd7b3475_150
                value_165 = value_164
                if math.isnan(value_165):
                    value_165 = 0
                elif math.isinf(value_165):
                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                else:
                    value_165 = int(value_165)
                value_166 = int(value_165) & ((1 << 64) - 1)
                if value_166 < 0 or value_166 >= len(value_163.cells):
                    raise PortableFault(1, None)
                value_167 = value_163.cells[value_166]
                value_167 = value_167._value if not value_167._state else value_167.get()
                value_168 = fn_t2p_rt_electron_menu_order_ts_sortGroup__02f2ecf476(state, value_167, True)
                value_169 = value_161.capacity
                try:
                    value_161.cells.append(_Cell(value_168))
                    value_170 = len(value_161.cells)
                    value_161.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                    if value_161.capacity != value_169:
                        value_161.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_171 = local_t2p_l108_d9cd7b3475_150
                value_172 = value_171 + 1.0
                local_t2p_l108_d9cd7b3475_150 = value_172
            except _Continue:
                continue
            except _Break:
                break
        value_173 = local_t2p_l107_4e12ac27c8_149
        value_174 = fn_t2p_rt_electron_menu_order_ts_sortGroups_f2bc9454f3(state, value_173, True)
        local_t2p_l109_9cb708f1bd_174 = value_174
        value_176 = _Vector([], 0)
        local_t2p_l110_ea352cdc7a_176 = _Cell(value_176)
        value_178 = local_t2p_l110_ea352cdc7a_176
        value_179 = value_178
        local_t2p_l111_90fcc95819_179 = value_179
        local_t2p_l112_d2555c70f0_180 = 0.0
        local_t2p_l113_2af19f2002_181 = 0.0
        while True:
            value_183 = local_t2p_l113_2af19f2002_181
            value_184 = local_t2p_l109_9cb708f1bd_174
            if value_184 is None:
                raise PortableFault(1, None)
            value_185 = value_184._value if not value_184._state else value_184.get()
            value_186 = len(value_185.cells)
            value_187 = int(value_186) & ((1 << 64) - 1)
            value_188 = float(value_187)
            value_189 = value_183 < value_188
            value_190 = value_189
            if not value_190:
                break
            try:
                value_191 = local_t2p_l109_9cb708f1bd_174
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191._value if not value_191._state else value_191.get()
                value_193 = local_t2p_l113_2af19f2002_181
                value_194 = value_193
                if math.isnan(value_194):
                    value_194 = 0
                elif math.isinf(value_194):
                    value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                else:
                    value_194 = int(value_194)
                value_195 = int(value_194) & ((1 << 64) - 1)
                if value_195 < 0 or value_195 >= len(value_192.cells):
                    raise PortableFault(1, None)
                value_196 = value_192.cells[value_195]
                value_196 = value_196._value if not value_196._state else value_196.get()
                local_t2p_l114_c1b047f1d0_196 = value_196
                value_198 = local_t2p_l113_2af19f2002_181
                value_199 = value_198 > 0.0
                value_200 = value_199
                if value_199:
                    value_201 = local_t2p_l114_c1b047f1d0_196
                    if value_201 is None:
                        raise PortableFault(1, None)
                    value_202 = value_201._value if not value_201._state else value_201.get()
                    value_203 = len(value_202.cells)
                    value_204 = int(value_203) & ((1 << 64) - 1)
                    value_205 = float(value_204)
                    value_206 = value_205 > 0.0
                    value_200 = value_206
                if value_200:
                    value_207 = local_t2p_l112_d2555c70f0_180
                    value_208 = local_t2p_l92_887e886a3b_9
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_210 = len(value_209.cells)
                    value_211 = int(value_210) & ((1 << 64) - 1)
                    value_212 = float(value_211)
                    value_213 = value_207 < value_212
                    if value_213:
                        value_214 = local_t2p_l111_90fcc95819_179
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214._value if not value_214._state else value_214.get()
                        value_216 = local_t2p_l92_887e886a3b_9
                        if value_216 is None:
                            raise PortableFault(1, None)
                        value_217 = value_216._value if not value_216._state else value_216.get()
                        value_218 = local_t2p_l112_d2555c70f0_180
                        value_219 = value_218
                        if math.isnan(value_219):
                            value_219 = 0
                        elif math.isinf(value_219):
                            value_219 = ((1 << 64) - 1) if value_219 > 0 else 0
                        else:
                            value_219 = int(value_219)
                        value_220 = int(value_219) & ((1 << 64) - 1)
                        if value_220 < 0 or value_220 >= len(value_217.cells):
                            raise PortableFault(1, None)
                        value_221 = value_217.cells[value_220]
                        value_221 = value_221._value if not value_221._state else value_221.get()
                        value_222 = value_215.capacity
                        try:
                            value_215.cells.append(_Cell(value_221))
                            value_223 = len(value_215.cells)
                            value_215.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                            if value_215.capacity != value_222:
                                value_215.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_224 = local_t2p_l112_d2555c70f0_180
                        value_225 = value_224 + 1.0
                        local_t2p_l112_d2555c70f0_180 = value_225
                    else:
                        value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l115_7d3eede67d_226 = value_226
                        value_228 = local_t2p_l115_7d3eede67d_226
                        value_229 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "type", value_229, True)
                        value_231 = local_t2p_l111_90fcc95819_179
                        if value_231 is None:
                            raise PortableFault(1, None)
                        value_232 = value_231._value if not value_231._state else value_231.get()
                        value_233 = local_t2p_l115_7d3eede67d_226
                        value_234 = value_232.capacity
                        try:
                            value_232.cells.append(_Cell(value_233))
                            value_235 = len(value_232.cells)
                            value_232.capacity = value_234 if value_235 <= value_234 else max(value_235, max(1, value_234 * 2))
                            if value_232.capacity != value_234:
                                value_232.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
                local_t2p_l116_1b5eaeac14_235 = 0.0
                while True:
                    value_237 = local_t2p_l116_1b5eaeac14_235
                    value_238 = local_t2p_l114_c1b047f1d0_196
                    if value_238 is None:
                        raise PortableFault(1, None)
                    value_239 = value_238._value if not value_238._state else value_238.get()
                    value_240 = len(value_239.cells)
                    value_241 = int(value_240) & ((1 << 64) - 1)
                    value_242 = float(value_241)
                    value_243 = value_237 < value_242
                    value_244 = value_243
                    if not value_244:
                        break
                    try:
                        value_245 = local_t2p_l111_90fcc95819_179
                        if value_245 is None:
                            raise PortableFault(1, None)
                        value_246 = value_245._value if not value_245._state else value_245.get()
                        value_247 = local_t2p_l114_c1b047f1d0_196
                        if value_247 is None:
                            raise PortableFault(1, None)
                        value_248 = value_247._value if not value_247._state else value_247.get()
                        value_249 = local_t2p_l116_1b5eaeac14_235
                        value_250 = value_249
                        if math.isnan(value_250):
                            value_250 = 0
                        elif math.isinf(value_250):
                            value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                        else:
                            value_250 = int(value_250)
                        value_251 = int(value_250) & ((1 << 64) - 1)
                        if value_251 < 0 or value_251 >= len(value_248.cells):
                            raise PortableFault(1, None)
                        value_252 = value_248.cells[value_251]
                        value_252 = value_252._value if not value_252._state else value_252.get()
                        value_253 = value_246.capacity
                        try:
                            value_246.cells.append(_Cell(value_252))
                            value_254 = len(value_246.cells)
                            value_246.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                            if value_246.capacity != value_253:
                                value_246.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_255 = local_t2p_l116_1b5eaeac14_235
                        value_256 = value_255 + 1.0
                        local_t2p_l116_1b5eaeac14_235 = value_256
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_257 = local_t2p_l113_2af19f2002_181
                value_258 = value_257 + 1.0
                local_t2p_l113_2af19f2002_181 = value_258
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l117_eddef7ff3e_258 = 0.0
        while True:
            value_260 = local_t2p_l117_eddef7ff3e_258
            value_261 = local_t2p_l111_90fcc95819_179
            if value_261 is None:
                raise PortableFault(1, None)
            value_262 = value_261._value if not value_261._state else value_261.get()
            value_263 = len(value_262.cells)
            value_264 = int(value_263) & ((1 << 64) - 1)
            value_265 = float(value_264)
            value_266 = value_260 < value_265
            value_267 = value_266
            if not value_267:
                break
            try:
                value_268 = local_t2p_l111_90fcc95819_179
                if value_268 is None:
                    raise PortableFault(1, None)
                value_269 = value_268._value if not value_268._state else value_268.get()
                value_270 = local_t2p_l117_eddef7ff3e_258
                value_271 = value_270
                if math.isnan(value_271):
                    value_271 = 0
                elif math.isinf(value_271):
                    value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                else:
                    value_271 = int(value_271)
                value_272 = int(value_271) & ((1 << 64) - 1)
                if value_272 < 0 or value_272 >= len(value_269.cells):
                    raise PortableFault(1, None)
                value_273 = value_269.cells[value_272]
                value_273 = value_273._value if not value_273._state else value_273.get()
                local_t2p_l118_0f6ac37989_273 = value_273
                value_275 = local_t2p_l118_0f6ac37989_273
                value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_275, "submenu", True)
                local_t2p_l119_ee62bc8e3f_276 = value_276
                value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                value_279 = local_t2p_l119_ee62bc8e3f_276
                value_280 = _Cell(value_279)
                value_281 = _Vector([value_280], 1)
                local_t2p_l120_83e9545801_281 = _Cell(value_281)
                value_283 = local_t2p_l120_83e9545801_281
                value_284 = value_283
                value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_278, "isArray", value_284, True)
                value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_285, True)
                if value_286:
                    value_287 = local_t2p_l118_0f6ac37989_273
                    value_288 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "submenu", True)
                    value_289 = local_t2p_l89_8ab40717a2_0
                    value_290 = local_t2p_l118_0f6ac37989_273
                    value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_290, "submenu", True)
                    value_292 = fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_289, value_291, True)
                    value_293 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_287, value_288, value_292, True, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_294 = local_t2p_l117_eddef7ff3e_258
                value_295 = value_294 + 1.0
                local_t2p_l117_eddef7ff3e_258 = value_295
            except _Continue:
                continue
            except _Break:
                break
        value_296 = local_t2p_l89_8ab40717a2_0
        value_297 = local_t2p_l90_7eadb0def4_1
        value_298 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_296, value_297, True)
        value_299 = local_t2p_l111_90fcc95819_179
        value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_299, True)
        return value_300
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1 = False
def fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
    global _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1 = True
    try:
        value_3 = local_t2p_l121_e79894b9e9_0
        value_4 = local_t2p_l122_6062ad4e09_1
        value_5 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_3, value_4, True)
        value_6 = local_t2p_l122_6062ad4e09_1
        value_7 = fn_t2p_rt_electron_menu_order_ts_items_2150_f5ab225f0c(state, value_6, True)
        local_t2p_l123_b768544202_7 = value_7
        value_9 = _Vector([], 0)
        local_t2p_l124_90f030d837_9 = _Cell(value_9)
        value_11 = local_t2p_l124_90f030d837_9
        value_12 = value_11
        local_t2p_l125_dfc203f750_12 = value_12
        value_14 = _Vector([], 0)
        local_t2p_l126_a538c967b7_14 = _Cell(value_14)
        value_16 = local_t2p_l126_a538c967b7_14
        value_17 = value_16
        local_t2p_l127_ca7e0756c7_17 = value_17
        local_t2p_l128_3a025aedb1_18 = 0.0
        while True:
            value_20 = local_t2p_l128_3a025aedb1_18
            value_21 = local_t2p_l123_b768544202_7
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l123_b768544202_7
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l128_3a025aedb1_18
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
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "visible", True)
                value_35 = False
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
                value_38 = value_37
                if not value_37:
                    value_39 = local_t2p_l123_b768544202_7
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = local_t2p_l128_3a025aedb1_18
                    value_42 = value_41
                    if math.isnan(value_42):
                        value_42 = 0
                    elif math.isinf(value_42):
                        value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                    else:
                        value_42 = int(value_42)
                    value_43 = int(value_42) & ((1 << 64) - 1)
                    if value_43 < 0 or value_43 >= len(value_40.cells):
                        raise PortableFault(1, None)
                    value_44 = value_40.cells[value_43]
                    value_44 = value_44._value if not value_44._state else value_44.get()
                    value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "type", True)
                    value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                    value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_46, True)
                    value_48 = not (value_47)
                    value_38 = value_48
                value_49 = value_38
                if not value_38:
                    value_50 = local_t2p_l128_3a025aedb1_18
                    value_51 = value_50 == 0.0
                    value_49 = value_51
                value_52 = value_49
                if not value_49:
                    value_53 = local_t2p_l123_b768544202_7
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l128_3a025aedb1_18
                    value_56 = value_55 - 1.0
                    value_57 = value_56
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_59 = value_54.cells[value_58]
                    value_59 = value_59._value if not value_59._state else value_59.get()
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "type", True)
                    value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                    value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_61, True)
                    value_63 = not (value_62)
                    value_52 = value_63
                if value_52:
                    value_64 = local_t2p_l125_dfc203f750_12
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = local_t2p_l123_b768544202_7
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = local_t2p_l128_3a025aedb1_18
                    value_69 = value_68
                    if math.isnan(value_69):
                        value_69 = 0
                    elif math.isinf(value_69):
                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                    else:
                        value_69 = int(value_69)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    if value_70 < 0 or value_70 >= len(value_67.cells):
                        raise PortableFault(1, None)
                    value_71 = value_67.cells[value_70]
                    value_71 = value_71._value if not value_71._state else value_71.get()
                    value_72 = value_65.capacity
                    try:
                        value_65.cells.append(_Cell(value_71))
                        value_73 = len(value_65.cells)
                        value_65.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                        if value_65.capacity != value_72:
                            value_65.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l128_3a025aedb1_18
                value_75 = value_74 + 1.0
                local_t2p_l128_3a025aedb1_18 = value_75
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l129_56603719a4_75 = 0.0
        while True:
            value_77 = local_t2p_l129_56603719a4_75
            value_78 = local_t2p_l125_dfc203f750_12
            if value_78 is None:
                raise PortableFault(1, None)
            value_79 = value_78._value if not value_78._state else value_78.get()
            value_80 = len(value_79.cells)
            value_81 = int(value_80) & ((1 << 64) - 1)
            value_82 = float(value_81)
            value_83 = value_77 < value_82
            value_84 = value_83
            if not value_84:
                break
            try:
                value_85 = local_t2p_l125_dfc203f750_12
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85._value if not value_85._state else value_85.get()
                value_87 = local_t2p_l129_56603719a4_75
                value_88 = value_87
                if math.isnan(value_88):
                    value_88 = 0
                elif math.isinf(value_88):
                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                else:
                    value_88 = int(value_88)
                value_89 = int(value_88) & ((1 << 64) - 1)
                if value_89 < 0 or value_89 >= len(value_86.cells):
                    raise PortableFault(1, None)
                value_90 = value_86.cells[value_89]
                value_90 = value_90._value if not value_90._state else value_90.get()
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "visible", True)
                value_92 = False
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_91, value_93, True)
                value_95 = value_94
                if not value_94:
                    value_96 = local_t2p_l125_dfc203f750_12
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = local_t2p_l129_56603719a4_75
                    value_99 = value_98
                    if math.isnan(value_99):
                        value_99 = 0
                    elif math.isinf(value_99):
                        value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                    else:
                        value_99 = int(value_99)
                    value_100 = int(value_99) & ((1 << 64) - 1)
                    if value_100 < 0 or value_100 >= len(value_97.cells):
                        raise PortableFault(1, None)
                    value_101 = value_97.cells[value_100]
                    value_101 = value_101._value if not value_101._state else value_101.get()
                    value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "type", True)
                    value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "separator", True)
                    value_104 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_102, value_103, True)
                    value_105 = not (value_104)
                    value_95 = value_105
                value_106 = value_95
                if not value_95:
                    value_107 = local_t2p_l129_56603719a4_75
                    value_108 = value_107 != 0.0
                    value_109 = value_108
                    if value_108:
                        value_110 = local_t2p_l129_56603719a4_75
                        value_111 = local_t2p_l125_dfc203f750_12
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111._value if not value_111._state else value_111.get()
                        value_113 = len(value_112.cells)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        value_115 = float(value_114)
                        value_116 = value_115 - 1.0
                        value_117 = value_110 != value_116
                        value_109 = value_117
                    value_106 = value_109
                if value_106:
                    value_118 = local_t2p_l127_ca7e0756c7_17
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = local_t2p_l125_dfc203f750_12
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120._value if not value_120._state else value_120.get()
                    value_122 = local_t2p_l129_56603719a4_75
                    value_123 = value_122
                    if math.isnan(value_123):
                        value_123 = 0
                    elif math.isinf(value_123):
                        value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                    else:
                        value_123 = int(value_123)
                    value_124 = int(value_123) & ((1 << 64) - 1)
                    if value_124 < 0 or value_124 >= len(value_121.cells):
                        raise PortableFault(1, None)
                    value_125 = value_121.cells[value_124]
                    value_125 = value_125._value if not value_125._state else value_125.get()
                    value_126 = value_119.capacity
                    try:
                        value_119.cells.append(_Cell(value_125))
                        value_127 = len(value_119.cells)
                        value_119.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                        if value_119.capacity != value_126:
                            value_119.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_128 = local_t2p_l129_56603719a4_75
                value_129 = value_128 + 1.0
                local_t2p_l129_56603719a4_75 = value_129
            except _Continue:
                continue
            except _Break:
                break
        value_130 = local_t2p_l121_e79894b9e9_0
        value_131 = local_t2p_l122_6062ad4e09_1
        value_132 = fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_130, value_131, True)
        value_133 = local_t2p_l127_ca7e0756c7_17
        value_134 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_133, True)
        return value_134
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_5f06cf28fe"
    if not _by_value:
        local_t2p_l130_57da4bd172_0 = local_t2p_l130_57da4bd172_0._value if not local_t2p_l130_57da4bd172_0._state else local_t2p_l130_57da4bd172_0.get()
        local_t2p_l131_8161343142_1 = local_t2p_l131_8161343142_1._value if not local_t2p_l131_8161343142_1._state else local_t2p_l131_8161343142_1.get()
    try:
        value_3 = local_t2p_l130_57da4bd172_0
        value_4 = local_t2p_l131_8161343142_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_5 = value_3.invoke(value_4)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_1d65a8cfa2"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
    try:
        value_5 = -(1.0)
        local_t2p_l136_ae846fa7aa_5 = value_5
        local_t2p_l137_81d478ef98_6 = 0.0
        while True:
            value_8 = local_t2p_l137_81d478ef98_6
            value_9 = local_t2p_l132_5f21fb8a24_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l132_5f21fb8a24_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l137_81d478ef98_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                value_22 = local_t2p_l135_096085a258_3
                value_23 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_21, value_22, True)
                if value_23:
                    value_24 = local_t2p_l137_81d478ef98_6
                    local_t2p_l136_ae846fa7aa_5 = value_24
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l137_81d478ef98_6
                value_26 = value_25 + 1.0
                local_t2p_l137_81d478ef98_6 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = local_t2p_l136_ae846fa7aa_5
        value_28 = value_27 >= 0.0
        if value_28:
            value_29 = local_t2p_l133_93c8fd8dd5_1
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = local_t2p_l136_ae846fa7aa_5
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
            value_36 = local_t2p_l134_a802cd0be7_2
            value_37 = value_35.capacity
            try:
                value_35.cells.append(_Cell(value_36))
                value_38 = len(value_35.cells)
                value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                if value_35.capacity != value_37:
                    value_35.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470(state, local_t2p_l138_ca7e7b6362_0, local_t2p_l139_5521bc3a57_1, local_t2p_l140_e536a2cffc_2, local_t2p_l141_870182163f_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_3827ea1470"
    if not _by_value:
        local_t2p_l138_ca7e7b6362_0 = local_t2p_l138_ca7e7b6362_0._value if not local_t2p_l138_ca7e7b6362_0._state else local_t2p_l138_ca7e7b6362_0.get()
        local_t2p_l139_5521bc3a57_1 = local_t2p_l139_5521bc3a57_1._value if not local_t2p_l139_5521bc3a57_1._state else local_t2p_l139_5521bc3a57_1.get()
        local_t2p_l140_e536a2cffc_2 = local_t2p_l140_e536a2cffc_2._value if not local_t2p_l140_e536a2cffc_2._state else local_t2p_l140_e536a2cffc_2.get()
        local_t2p_l141_870182163f_3 = local_t2p_l141_870182163f_3._value if not local_t2p_l141_870182163f_3._state else local_t2p_l141_870182163f_3.get()
    try:
        value_5 = -(1.0)
        local_t2p_l142_7614050236_5 = value_5
        local_t2p_l143_6d81c35155_6 = 0.0
        while True:
            value_8 = local_t2p_l143_6d81c35155_6
            value_9 = local_t2p_l138_ca7e7b6362_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l138_ca7e7b6362_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l143_6d81c35155_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                value_22 = local_t2p_l141_870182163f_3
                value_23 = fn_t2p_rt_electron_menu_order_ts_sameKey_28_45d1b15bfb(state, value_21, value_22, True)
                if value_23:
                    value_24 = local_t2p_l143_6d81c35155_6
                    local_t2p_l142_7614050236_5 = value_24
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_25 = local_t2p_l143_6d81c35155_6
                value_26 = value_25 + 1.0
                local_t2p_l143_6d81c35155_6 = value_26
            except _Continue:
                continue
            except _Break:
                break
        value_27 = local_t2p_l142_7614050236_5
        value_28 = value_27 >= 0.0
        if value_28:
            value_29 = local_t2p_l139_5521bc3a57_1
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = local_t2p_l140_e536a2cffc_2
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
            value_36 = local_t2p_l142_7614050236_5
            value_37 = value_35.capacity
            try:
                value_35.cells.append(_Cell(value_36))
                value_38 = len(value_35.cells)
                value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                if value_35.capacity != value_37:
                    value_35.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f(state, local_t2p_l144_afba9a0f90_0, local_t2p_l145_0cd52f4c23_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_a0b370977f"
    if not _by_value:
        local_t2p_l144_afba9a0f90_0 = local_t2p_l144_afba9a0f90_0._value if not local_t2p_l144_afba9a0f90_0._state else local_t2p_l144_afba9a0f90_0.get()
        local_t2p_l145_0cd52f4c23_1 = local_t2p_l145_0cd52f4c23_1._value if not local_t2p_l145_0cd52f4c23_1._state else local_t2p_l145_0cd52f4c23_1.get()
    try:
        value_3 = local_t2p_l144_afba9a0f90_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l145_0cd52f4c23_1
        value_6 = value_4.capacity
        try:
            value_4.cells.append(_Cell(value_5))
            value_7 = len(value_4.cells)
            value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
            if value_4.capacity != value_6:
                value_4.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c4ed9de1a9"
    if not _by_value:
        local_t2p_l146_e0c98ecf34_0 = local_t2p_l146_e0c98ecf34_0._value if not local_t2p_l146_e0c98ecf34_0._state else local_t2p_l146_e0c98ecf34_0.get()
        local_t2p_l147_f90dc91665_1 = local_t2p_l147_f90dc91665_1._value if not local_t2p_l147_f90dc91665_1._state else local_t2p_l147_f90dc91665_1.get()
    try:
        value_3 = local_t2p_l146_e0c98ecf34_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l147_f90dc91665_1
        value_6 = value_4.capacity
        try:
            value_4.cells.append(_Cell(value_5))
            value_7 = len(value_4.cells)
            value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
            if value_4.capacity != value_6:
                value_4.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_c788196868"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
        local_t2p_l150_e87f8ce08f_2 = local_t2p_l150_e87f8ce08f_2._value if not local_t2p_l150_e87f8ce08f_2._state else local_t2p_l150_e87f8ce08f_2.get()
        local_t2p_l151_9fc4f6207a_3 = local_t2p_l151_9fc4f6207a_3._value if not local_t2p_l151_9fc4f6207a_3._state else local_t2p_l151_9fc4f6207a_3.get()
    try:
        value_5 = local_t2p_l148_6d4368a803_0
        value_6 = local_t2p_l151_9fc4f6207a_3
        value_7 = local_t2p_l150_e87f8ce08f_2
        value_8 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_5, value_6, value_7, True)
        local_t2p_l152_3241db987f_8 = value_8
        value_10 = local_t2p_l152_3241db987f_8
        value_11 = value_10 >= 0.0
        if value_11:
            value_12 = local_t2p_l149_a3697c3e83_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = local_t2p_l152_3241db987f_8
            value_15 = value_14
            if math.isnan(value_15):
                value_15 = 0
            elif math.isinf(value_15):
                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
            else:
                value_15 = int(value_15)
            value_16 = int(value_15) & ((1 << 64) - 1)
            if value_16 < 0 or value_16 >= len(value_13.cells):
                raise PortableFault(1, None)
            value_17 = value_13.cells[value_16]
            value_17 = value_17._value if not value_17._state else value_17.get()
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = local_t2p_l150_e87f8ce08f_2
            value_20 = value_18.capacity
            try:
                value_18.cells.append(_Cell(value_19))
                value_21 = len(value_18.cells)
                value_18.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                if value_18.capacity != value_20:
                    value_18.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            return True
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_order_ts_t2p_static_cce214a7eb"
    if not _by_value:
        local_t2p_l153_32630c5be0_0 = local_t2p_l153_32630c5be0_0._value if not local_t2p_l153_32630c5be0_0._state else local_t2p_l153_32630c5be0_0.get()
        local_t2p_l154_d6377fcd0c_1 = local_t2p_l154_d6377fcd0c_1._value if not local_t2p_l154_d6377fcd0c_1._state else local_t2p_l154_d6377fcd0c_1.get()
        local_t2p_l155_a896252f35_2 = local_t2p_l155_a896252f35_2._value if not local_t2p_l155_a896252f35_2._state else local_t2p_l155_a896252f35_2.get()
        local_t2p_l156_cfe87aebb9_3 = local_t2p_l156_cfe87aebb9_3._value if not local_t2p_l156_cfe87aebb9_3._state else local_t2p_l156_cfe87aebb9_3.get()
    try:
        value_5 = local_t2p_l153_32630c5be0_0
        value_6 = local_t2p_l156_cfe87aebb9_3
        value_7 = local_t2p_l155_a896252f35_2
        value_8 = fn_t2p_rt_electron_menu_order_ts_groupConta_6b167358da(state, value_5, value_6, value_7, True)
        local_t2p_l157_50fb04dc1b_8 = value_8
        value_10 = local_t2p_l157_50fb04dc1b_8
        value_11 = value_10 >= 0.0
        if value_11:
            value_12 = local_t2p_l154_d6377fcd0c_1
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = local_t2p_l155_a896252f35_2
            value_15 = value_14
            if math.isnan(value_15):
                value_15 = 0
            elif math.isinf(value_15):
                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
            else:
                value_15 = int(value_15)
            value_16 = int(value_15) & ((1 << 64) - 1)
            if value_16 < 0 or value_16 >= len(value_13.cells):
                raise PortableFault(1, None)
            value_17 = value_13.cells[value_16]
            value_17 = value_17._value if not value_17._state else value_17.get()
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = local_t2p_l157_50fb04dc1b_8
            value_20 = value_18.capacity
            try:
                value_18.cells.append(_Cell(value_19))
                value_21 = len(value_18.cells)
                value_18.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                if value_18.capacity != value_20:
                    value_18.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            return True
        else:
            pass
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf(state):
    "Generated function: fn_t2p_rt_electron_menu_order_ts_methods_43_1d05240bdf"
    try:
        value_1 = [_Cell(item) for item in ("every", "filter", "reduce", "map", "findIndex", "some", "entries", "find", "push", "splice", "concat", "slice",)]
        value_2 = _Vector(value_1, 12)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value
