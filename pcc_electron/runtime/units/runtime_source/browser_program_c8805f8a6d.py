# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_program_ts_JsBrowserProgr_a2d9ee114e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356637303732366636373732363136643566373437335f73346137333432373236663737373336353732353037323666363737323631366435663331333133373333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(1)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00 = False
def fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00(state, local_t2p_l9918_3b8488f2ac_0):
    "Generated function: fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00"
    global _linked_fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00, unit_73e301235121, unit_7687066f878b
    if not _linked_fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import standard_globals_36d2477e07 as unit_7687066f878b
        _linked_fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00 = True
    with state._heap.frame(state, (local_t2p_l9918_3b8488f2ac_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9918_3b8488f2ac_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_7687066f878b.fn_t2p_rt_standard_globals_ts_jsStandardGlo_68e730b0f9(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l9919_47b5ae2679_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9919_47b5ae2679_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 == 0
                if value_8:
                    value_10 = local_t2p_l9918_3b8488f2ac_0.get()
                    value_11 = "t2p: source browser global needs its original provider: " + value_10
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                    _roots.operands[-1].append(value_13)
                    value_9 = value_13
                else:
                    value_14 = local_t2p_l9919_47b5ae2679_4.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_9 = value_15
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0885b59c5(state, local_t2p_l9920_73cd8338e8_0, local_t2p_l9921_42100aecd1_1, local_t2p_l9922_655ca60666_2, local_t2p_l9923_2fd1e881f9_3):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0885b59c5"
    with state._heap.frame(state, (local_t2p_l9920_73cd8338e8_0, local_t2p_l9921_42100aecd1_1, local_t2p_l9922_655ca60666_2, local_t2p_l9923_2fd1e881f9_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9920_73cd8338e8_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l9921_42100aecd1_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9922_655ca60666_2.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l9923_2fd1e881f9_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__438fcedfea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__438fcedfea, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__438fcedfea), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_800ac91249(state, value_7, value_9, value_11, value_13, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_800ac91249(state, local_t2p_l9924_88fe22a87d_0, local_t2p_l9925_36bb409012_1, local_t2p_l9926_c5af072ca8_2, local_t2p_l9927_f5be64b9cd_3, local_t2p_l9928_b946622776_4):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_800ac91249"
    with state._heap.frame(state, (local_t2p_l9924_88fe22a87d_0, local_t2p_l9925_36bb409012_1, local_t2p_l9926_c5af072ca8_2, local_t2p_l9927_f5be64b9cd_3, local_t2p_l9928_b946622776_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l9924_88fe22a87d_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9925_36bb409012_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9926_c5af072ca8_2.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l9927_f5be64b9cd_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9928_b946622776_4.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__e60e7cada6(state, _Cell(argument0))
                    def clone():
                        return value_17()
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__e60e7cada6, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__e60e7cada6), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3(state, value_8, value_10, value_12, value_14, value_16, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3(state, local_t2p_l9929_bed101c3a7_0, local_t2p_l9930_e242ab2a05_1, local_t2p_l9931_88830a608c_2, local_t2p_l9932_4980b6a934_3, local_t2p_l9933_30d4558398_4, local_t2p_l9934_1670375ecd_5):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3, unit_1724ceb56ad6, unit_68caf223e804, unit_be1e21d1ef0d
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_web.runtime.units.runtime_source import browser_document_owner_9302bd9740 as unit_68caf223e804
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3 = True
    with state._heap.frame(state, (local_t2p_l9929_bed101c3a7_0, local_t2p_l9930_e242ab2a05_1, local_t2p_l9931_88830a608c_2, local_t2p_l9932_4980b6a934_3, local_t2p_l9933_30d4558398_4, local_t2p_l9934_1670375ecd_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l9929_bed101c3a7_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l9932_4980b6a934_3.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_standard_1296__e62a6e2e00), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_68caf223e804.fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65(state, value_9, value_11, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l9935_c4d63ad7c5_15 = _roots.bind(_Cell(value_15))
            try:
                value_17 = local_t2p_l9935_c4d63ad7c5_15.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                local_t2p_l9936_4b92fd56ee_22 = _roots.bind(_Cell(value_22))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_24 = local_t2p_l9935_c4d63ad7c5_15.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l9931_88830a608c_2.get()
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_68caf223e804.fn_t2p_rt_browser_document_owner_ts_jsBrows_dfebaaa130(state, value_25, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l9937_0ddc3e7820_28 = _roots.bind(_Cell(value_28))
            try:
                value_30 = None
                try:
                    value_32 = local_t2p_l9935_c4d63ad7c5_15.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_31 = value_35
                except PortableFault as value_36:
                    value_30 = value_36
                    value_31 = None
                value_37 = local_t2p_l9933_30d4558398_4.get()
                if value_30 is not None:
                    raise value_30
                value_31._cell(1).value = value_37
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_38 = _roots.keep(None)
                try:
                    value_40 = local_t2p_l9935_c4d63ad7c5_15.get()
                    _roots.operands[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _roots.operands[-1].append(value_41)
                    value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                    _roots.operands[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _roots.operands[-1].append(value_43)
                    value_39 = value_43
                except PortableFault as value_44:
                    value_38 = value_44
                    value_39 = None
                value_45 = local_t2p_l9936_4b92fd56ee_22.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b(state, capture0, _Cell(argument1))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _storage._copy_37f69ecb266d05(value_49, True)
                        value_51 = _Cell(value_50)
                        return value_48(value_51)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b), (state, capture0,))
                value_52 = _roots.keep(value_48(value_47))
                if value_38 is not None:
                    raise value_38
                value_39._cell(6).value = value_52
            with _roots.heap.statement_context:
                value_53 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_55 = local_t2p_l9934_1670375ecd_5.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l9935_c4d63ad7c5_15.get()
                                _roots.operands[-1].append(value_56)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_55.invoke(value_56)
                            with _roots.heap.statement_context:
                                value_58 = local_t2p_l9935_c4d63ad7c5_15.get()
                                _roots.operands[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = (value_59._fields[11].get() if value_59._addressed & (1 << 11) else value_59._fields[11])
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = local_t2p_l9935_c4d63ad7c5_15.get()
                                _roots.operands[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = (value_63._fields[11].get() if value_63._addressed & (1 << 11) else value_63._fields[11])
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = (value_65._fields[6].get() if value_65._addressed & (1 << 6) else value_65._fields[6])
                                _roots.operands[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.invoke()
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_61, value_68)
                            with _roots.heap.statement_context:
                                value_70 = local_t2p_l9936_4b92fd56ee_22.get()
                                _roots.operands[-1].append(value_70)
                                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = local_t2p_l9930_e242ab2a05_1.get()
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                def value_75(capture0):
                                    def invoke():
                                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b(state, capture0)
                                    def clone():
                                        value_76 = capture0.get()
                                        value_77 = _Cell(value_76)
                                        return value_75(value_77)
                                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b), (state, capture0,))
                                value_78 = _roots.keep(value_75(value_74))
                                value_79 = _Cell(value_78)
                                _roots.operands[-1].append(value_79)
                                value_80 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d(state, value_72, value_79)
                                _roots.operands[-1].append(value_80)
                                local_t2p_l9938_a6732355b1_80 = _roots.bind(_Cell(value_80))
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_82 = local_t2p_l9935_c4d63ad7c5_15.get()
                                        value_83 = local_t2p_l9937_0ddc3e7820_28.get()
                                        value_84 = local_t2p_l9938_a6732355b1_80.get()
                                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                        value_86 = Type_t2p_rt_browser_program_ts_JsBrowserProgr_a2d9ee114e(value_82, value_83, value_85)
                                        local_t2p_l9939_d02d1cb2f8_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l9939_d02d1cb2f8_86)
                                    value_89 = _roots.keep(value_88)
                                raise _Return(value_89)
                    except _Thrown as value_54:
                        if value_54.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l9940_1304ebd7d0_89 = _roots.bind(_Cell(value_54.value))
                                with _roots.heap.statement_context:
                                    value_91 = local_t2p_l9935_c4d63ad7c5_15.get()
                                    _roots.operands[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _roots.operands[-1].append(value_92)
                                    value_93 = (value_92._fields[14].get() if value_92._addressed & (1 << 14) else value_92._fields[14])
                                    _roots.operands[-1].append(value_93)
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93.invoke()
                                with _roots.heap.statement_context:
                                    value_95 = local_t2p_l9940_1304ebd7d0_89.get()
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                    _roots.operands[-1].append(value_96)
                                    raise _Thrown("_exception_37f69ecb266d05", value_96, True)
                        else:
                            raise
                except BaseException as value_54:
                    value_53 = value_54
                if not isinstance(value_53, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_53):
                            pass
                    except BaseException as value_54:
                        value_53 = value_54
                if value_53 is not None:
                    raise value_53
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_7a4764201d(state, local_t2p_l9941_98c50534ea_0, local_t2p_l9942_f85e688bc3_1, local_t2p_l9943_a89b3c1ed4_2):
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_7a4764201d"
    with state._heap.frame(state, (local_t2p_l9941_98c50534ea_0, local_t2p_l9942_f85e688bc3_1, local_t2p_l9943_a89b3c1ed4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9941_98c50534ea_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l9941_98c50534ea_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l9942_f85e688bc3_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9943_a89b3c1ed4_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4(state, capture0, capture1, capture2)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_25 = value_10.invoke(value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda(state, local_t2p_l9944_c9cdcd4459_0, local_t2p_l9945_5d273e6678_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda, unit_4e0e3de72375
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda:
        from pcc_web.runtime.units.runtime_source import browser_media_c10fec1b50 as unit_4e0e3de72375
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda = True
    with state._heap.frame(state, (local_t2p_l9944_c9cdcd4459_0, local_t2p_l9945_5d273e6678_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9946_c4e2b4363a_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l9946_c4e2b4363a_2
                            value_5 = local_t2p_l9944_c9cdcd4459_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_4 < value_13
                            value_15 = value_14
                        finally:
                            _roots.heap.poll()
                        if not value_15:
                            break
                        try:
                            try:
                                value_16 = None
                                try:
                                    value_18 = local_t2p_l9944_c9cdcd4459_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = (value_21._fields[12].get() if value_21._addressed & (1 << 12) else value_21._fields[12])
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = local_t2p_l9946_c4e2b4363a_2
                                    value_25 = value_24
                                    if math.isnan(value_25):
                                        value_25 = 0
                                    elif math.isinf(value_25):
                                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                    else:
                                        value_25 = int(value_25)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    if value_26 < 0 or value_26 >= len(value_23.cells):
                                        raise PortableFault(1, None)
                                    value_27 = value_23.cells[value_26].get()
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_17 = value_30
                                except PortableFault as value_31:
                                    value_16 = value_31
                                    value_17 = None
                                value_32 = local_t2p_l9945_5d273e6678_1.get()
                                if value_16 is not None:
                                    raise value_16
                                value_17._cell(0).value = value_32
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_33 = local_t2p_l9946_c4e2b4363a_2
                                value_34 = value_33 + 1.0
                                local_t2p_l9946_c4e2b4363a_2 = value_34
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_35 = local_t2p_l9944_c9cdcd4459_0.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l9945_5d273e6678_1.get()
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaSe_f31dcc7f03(state, value_38, value_40)
            with _roots.heap.statement_context:
                value_42 = local_t2p_l9944_c9cdcd4459_0.get()
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_4e0e3de72375.fn_t2p_rt_browser_media_ts_jsBrowserMediaNo_dae0896e98(state, value_45)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126(state, local_t2p_l9947_2fb549b889_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_9494e69126 = True
    with state._heap.frame(state, (local_t2p_l9947_2fb549b889_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9947_2fb549b889_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("Event")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("pagehide")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_7, value_8, value_9, value_10, value_11, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l9948_ec0da9a10e_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l9947_2fb549b889_0.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l9947_2fb549b889_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l9948_ec0da9a10e_14.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b(state, capture0, capture1)
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b, invoke, clone, state._function_code(fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                if value_22 is None:
                    raise PortableFault(1, None)
                value_33 = value_22.invoke(value_32)
                _roots.operands[-1].append(value_33)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_jsBrowserProgr_7ffd9f5a41(state, local_t2p_l9949_deab8814d4_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_7ffd9f5a41"
    with state._heap.frame(state, (local_t2p_l9949_deab8814d4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9949_deab8814d4_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308(state, local_t2p_l9950_e8ff760928_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308, unit_e90ebee151f7
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308:
        from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308 = True
    with state._heap.frame(state, (local_t2p_l9950_e8ff760928_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9950_e8ff760928_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_da26f52ca9(state, value_7)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1 = False
def fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1(state, local_t2p_l9951_460a76537f_0) -> bool:
    "Generated function: fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1"
    global _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1, unit_58fc1b143dd3
    if not _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1:
        from pcc_web.runtime.units.runtime_source import browser_images_7984f087ec as unit_58fc1b143dd3
        _linked_fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1 = True
    with state._heap.frame(state, (local_t2p_l9951_460a76537f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9951_460a76537f_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_58fc1b143dd3.fn_t2p_rt_browser_images_ts_jsBrowserImageT_37c0040d85(state, value_7)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__438fcedfea(state, local_t2p_l9952_960372de12_0, local_t2p_l9953_58a7de5f0f_1) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__438fcedfea"
    with state._heap.frame(state, (local_t2p_l9952_960372de12_0, local_t2p_l9953_58a7de5f0f_1,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_program_ts_t2p_static_fn__e60e7cada6(state, local_t2p_l9954_a189286bcd_0) -> None:
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__e60e7cada6"
    with state._heap.frame(state, (local_t2p_l9954_a189286bcd_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b(state, local_t2p_l9955_75cb27439f_0, local_t2p_l9956_1b21a0623f_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b, unit_be1e21d1ef0d
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__7f37b2687b = True
    with state._heap.frame(state, (local_t2p_l9955_75cb27439f_0, local_t2p_l9956_1b21a0623f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9955_75cb27439f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l9956_1b21a0623f_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsWithBrowserGlobal_23_b82e81fa6d(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b(state, local_t2p_l9957_2bb43c75b8_0):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__b1092b276b = True
    with state._heap.frame(state, (local_t2p_l9957_2bb43c75b8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9957_2bb43c75b8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l9957_2bb43c75b8_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9957_2bb43c75b8_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_8972484688(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4 = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4(state, local_t2p_l9958_f4a765cf42_0, local_t2p_l9959_7d715aaf17_1, local_t2p_l9960_1e90b3a9cc_2):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__56659ea3a4 = True
    with state._heap.frame(state, (local_t2p_l9958_f4a765cf42_0, local_t2p_l9959_7d715aaf17_1, local_t2p_l9960_1e90b3a9cc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l9958_f4a765cf42_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9959_7d715aaf17_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l9960_1e90b3a9cc_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_14, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b = False
def fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b(state, local_t2p_l9961_7c1ae1fafa_0, local_t2p_l9962_512c38cec8_1):
    "Generated function: fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b"
    global _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_program_ts_t2p_static_fn__f832f3b55b = True
    with state._heap.frame(state, (local_t2p_l9961_7c1ae1fafa_0, local_t2p_l9962_512c38cec8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l9961_7c1ae1fafa_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l9961_7c1ae1fafa_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_8, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l9962_512c38cec8_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_19, value_21)
            with _roots.heap.statement_context:
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
