# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373036663737363537323566373437335f73346137333530366637373635373234383666373337343566333533343333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(0)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373036663737363537323566373437335f733461373334353663363536333734373236663665353036663737363537323566333633353335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(3)

    @property
    def _slot_native_bef32d2c31(self):
        return self._cell(4)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(5)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(6)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(7)

_linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = False
def fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_missing_823____8e0419817c"
    global _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron powerMonitor requires its native platform host")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(value_2, value_4, value_6))
                        local_t2p_l12629_6932682602_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l12629_6932682602_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = False
def fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, local_t2p_l12630_5c8f7e8917_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f"
    global _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = True
    with state._heap.frame(state, (local_t2p_l12630_5c8f7e8917_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12630_5c8f7e8917_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: Electron powerMonitor owner has retired")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = False
def fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, local_t2p_l12631_aaf3c5bacb_0, local_t2p_l12632_963edfaa54_1):
    "Generated function: fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047"
    global _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047, unit_3f738d404a83, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = True
    with state._heap.frame(state, (local_t2p_l12631_aaf3c5bacb_0, local_t2p_l12632_963edfaa54_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12631_aaf3c5bacb_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12631_aaf3c5bacb_0.get()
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
                value_10 = (value_9._fields[10].get() if value_9._addressed & (1 << 10) else value_9._fields[10])
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l12631_aaf3c5bacb_0.get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l12633_c5ead78dee_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l12633_c5ead78dee_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_12, value_14, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l12631_aaf3c5bacb_0.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_26, value_33)
                value_35 = _roots.keep(not (value_34))
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = _Cell("t2p: changed PowerMonitor superclass requires its original constructor protocol")
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                        _roots.operands[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l12631_aaf3c5bacb_0.get()
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l12632_963edfaa54_1.get()
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                with _roots.heap.scope_context:
                    try:
                        value_48 = _Vector([], 0)
                        local_t2p_l12634_7548f8fdfa_48 = _roots.bind(_Cell(value_48))
                    finally:
                        _roots.heap.poll()
                    value_50 = _roots.keep(local_t2p_l12634_7548f8fdfa_48)
                    value_51 = _roots.keep(value_50)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_44, value_47, value_52)
                _roots.operands[-1].append(value_53)
            with _roots.heap.statement_context:
                value_54 = local_t2p_l12632_963edfaa54_1.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("once")
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l12631_aaf3c5bacb_0.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l12632_963edfaa54_1.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, capture0, capture1)
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _storage._copy_37f69ecb266d05(value_66, True)
                        value_68 = _Cell(value_67)
                        return value_63(value_65, value_68)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6), (state, capture0, capture1,))
                value_69 = _roots.keep(value_63(value_59, value_62))
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("this.once")
                _roots.operands[-1].append(value_71)
                value_72 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_56, value_57, value_70, value_71)
                _roots.operands[-1].append(value_72)
            try:
                value_73 = local_t2p_l12632_963edfaa54_1.get()
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f(state, local_t2p_l12635_8c11f0c886_0):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f, unit_1d8e9e05779f
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_2 as unit_1d8e9e05779f
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = True
    with state._heap.frame(state, (local_t2p_l12635_8c11f0c886_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12635_8c11f0c886_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_1d8e9e05779f.fn_t2p_rt_node24_events_ts_jsNode24Emitter__3c2d13eb79(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_3, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, local_t2p_l12636_ad89f201fa_0, local_t2p_l12637_8b733d8b46_1):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc, unit_232313f05355, unit_37fa0439de43, unit_3d0c4d3b503e, unit_3f738d404a83, unit_51fda80c043a, unit_7f4a941242ea, unit_8bbb157562b1, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d577c6c56bab, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_37fa0439de43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = True
    with state._heap.frame(state, (local_t2p_l12636_ad89f201fa_0, local_t2p_l12637_8b733d8b46_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12637_8b733d8b46_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l12638_ddc2d2255b_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l12638_ddc2d2255b_12.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l12637_8b733d8b46_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_19)
                        value_20 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
                        _roots.operands[-1].append(value_20)
                        value_21 = local_t2p_l12636_ad89f201fa_0.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _roots.keep(Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(value_14, value_15, value_17, value_18, value_19, value_20, value_21, True))
                        local_t2p_l12639_9659a19380_22 = _roots.bind(_Cell(value_22))
                    value_24 = _roots.keep(local_t2p_l12639_9659a19380_22)
                    value_25 = _roots.keep(value_24)
                local_t2p_l12640_0f98d3f9e6_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                _roots.operands[-1].append(value_27)
                local_t2p_l12641_f1b8fbd683_27 = _roots.bind(_Cell(value_27))
            try:
                local_t2p_l12642_5d2c407e71_28 = ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12643_8df44c30e8_29 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l12643_8df44c30e8_29
                            value_32 = local_t2p_l12641_f1b8fbd683_27.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            _roots.heap.poll()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l12641_f1b8fbd683_27.get()
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l12643_8df44c30e8_29
                                value_42 = _roots.keep(value_41)
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                if value_43 < 0 or value_43 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_44 = value_40.cells[value_43].get()
                                _roots.operands[-1].append(value_44)
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
                                _roots.operands[-1].append(value_45)
                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                value_47 = value_46 == "PowerMonitor"
                                if value_47:
                                    try:
                                        value_48 = local_t2p_l12641_f1b8fbd683_27.get()
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        value_50 = local_t2p_l12643_8df44c30e8_29
                                        value_51 = value_50
                                        if math.isnan(value_51):
                                            value_51 = 0
                                        elif math.isinf(value_51):
                                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                        else:
                                            value_51 = int(value_51)
                                        value_52 = int(value_51) & ((1 << 64) - 1)
                                        if value_52 < 0 or value_52 >= len(value_49.cells):
                                            raise PortableFault(1, None)
                                        value_53 = value_49.cells[value_52].get()
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                                        local_t2p_l12642_5d2c407e71_28 = value_55
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_56 = local_t2p_l12643_8df44c30e8_29
                                value_57 = value_56 + 1.0
                                local_t2p_l12643_8df44c30e8_29 = value_57
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_58 = _roots.keep(None)
                try:
                    value_60 = local_t2p_l12640_0f98d3f9e6_25.get()
                    _roots.operands[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _roots.operands[-1].append(value_61)
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = _Cell("PowerMonitor")
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(0.0)
                _roots.operands[-1].append(value_64)
                def value_65():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_65()
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2), (state, ))
                value_66 = _roots.keep(value_65())
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                def value_70(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_71 = capture0.get()
                        value_72 = _Cell(value_71)
                        return value_70(value_72)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58), (state, capture0,))
                value_73 = _roots.keep(value_70(value_69))
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = local_t2p_l12642_5d2c407e71_28
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_63, value_64, value_67, value_74, value_76)
                _roots.operands[-1].append(value_77)
                if value_58 is not None:
                    raise value_58
                value_59._cell(1).value = _storage._store_37f69ecb266d05(value_59._cell(1).value, value_77)
            with _roots.heap.statement_context:
                value_78 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _roots.operands[-1].append(value_79)
                value_80 = (value_79._fields[1].get() if value_79._addressed & (1 << 1) else value_79._fields[1])
                _roots.operands[-1].append(value_80)
                value_81 = _storage._read_tag_37f69ecb266d05(value_80, _roots.operands[-1])
                value_82 = value_81 == 6
                if value_82:
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l12640_0f98d3f9e6_25.get()
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                            if value_87.tag != 6:
                                raise PortableFault(1, None)
                            value_88 = value_87._read(0)
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_84 = value_89
                        except PortableFault as value_90:
                            value_83 = value_90
                            value_84 = None
                        value_91 = local_t2p_l12637_8b733d8b46_1.get()
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(0).value = _storage._store_37f69ecb266d05(value_84._cell(0).value, value_94)
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_95 = local_t2p_l12640_0f98d3f9e6_25.get()
                        _roots.operands[-1].append(value_95)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        _roots.operands[-1].append(value_97)
                        if value_97.tag != 6:
                            raise PortableFault(1, None)
                        value_98 = value_97._read(0)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = _Cell("prototype")
                        _roots.operands[-1].append(value_100)
                        value_101 = local_t2p_l12638_ddc2d2255b_12.get()
                        _roots.operands[-1].append(value_101)
                        value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                        _roots.operands[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = _Cell(False)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(False)
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell(False)
                        _roots.operands[-1].append(value_106)
                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_99, value_100, value_103, value_104, value_105, value_106)
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l12638_ddc2d2255b_12.get()
                _roots.operands[-1].append(value_108)
                value_109 = _storage._read_tag_37f69ecb266d05(value_108, _roots.operands[-1])
                value_110 = value_109 == 6
                if value_110:
                    with _roots.heap.statement_context:
                        value_111 = local_t2p_l12638_ddc2d2255b_12.get()
                        _roots.operands[-1].append(value_111)
                        if value_111.tag != 6:
                            raise PortableFault(1, None)
                        value_112 = value_111._read(0)
                        _roots.operands[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell("constructor")
                        _roots.operands[-1].append(value_114)
                        value_115 = local_t2p_l12640_0f98d3f9e6_25.get()
                        _roots.operands[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _roots.operands[-1].append(value_116)
                        value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                        _roots.operands[-1].append(value_117)
                        value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                        _roots.operands[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        value_120 = _Cell(False)
                        _roots.operands[-1].append(value_120)
                        value_121 = _Cell(True)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(True)
                        _roots.operands[-1].append(value_122)
                        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_113, value_114, value_119, value_120, value_121, value_122)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_124 = [_Cell(item) for item in ("getSystemIdleState", "getCurrentThermalState", "getSystemIdleTime", "isOnBatteryPower",)]
                        value_125 = _Vector(value_124, 4)
                        local_t2p_l12644_59f99d8966_125 = _roots.bind(_Cell(value_125))
                    finally:
                        _roots.heap.poll()
                    value_127 = _roots.keep(local_t2p_l12644_59f99d8966_125)
                    value_128 = _roots.keep(value_127)
                local_t2p_l12645_56c0eb60d9_128 = _roots.bind(_Cell(value_128))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12646_6a3d18e665_129 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_131 = local_t2p_l12646_6a3d18e665_129
                            value_132 = local_t2p_l12645_56c0eb60d9_128.get()
                            if value_132 is None:
                                raise PortableFault(1, None)
                            value_133 = value_132.get()
                            value_134 = len(value_133.cells)
                            value_135 = int(value_134) & ((1 << 64) - 1)
                            value_136 = float(value_135)
                            value_137 = value_131 < value_136
                            value_138 = value_137
                        finally:
                            _roots.heap.poll()
                        if not value_138:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_139 = local_t2p_l12645_56c0eb60d9_128.get()
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    value_141 = local_t2p_l12646_6a3d18e665_129
                                    value_142 = value_141
                                    if math.isnan(value_142):
                                        value_142 = 0
                                    elif math.isinf(value_142):
                                        value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                                    else:
                                        value_142 = int(value_142)
                                    value_143 = int(value_142) & ((1 << 64) - 1)
                                    if value_143 < 0 or value_143 >= len(value_140.cells):
                                        raise PortableFault(1, None)
                                    value_144 = value_140.cells[value_143].get()
                                    local_t2p_l12647_1580ef30bd_144 = value_144
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_146 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                                    _roots.operands[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _roots.operands[-1].append(value_147)
                                    value_148 = local_t2p_l12647_1580ef30bd_144
                                    value_149 = "PowerMonitor.prototype." + value_148
                                    value_150 = _Cell(value_149)
                                    _roots.operands[-1].append(value_150)
                                    value_151 = local_t2p_l12640_0f98d3f9e6_25.get()
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = local_t2p_l12647_1580ef30bd_144
                                    value_154 = _Cell(value_153)
                                    _roots.operands[-1].append(value_154)
                                    def value_155(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_156 = capture0.get()
                                            value_157 = _Cell(value_156)
                                            value_158 = capture1.get()
                                            value_159 = _Cell(value_158)
                                            return value_155(value_157, value_159)
                                        return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac), (state, capture0, capture1,))
                                    value_160 = _roots.keep(value_155(value_152, value_154))
                                    value_161 = _Cell(value_160)
                                    _roots.operands[-1].append(value_161)
                                    value_162 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5(state, value_147, value_150, value_161)
                                    _roots.operands[-1].append(value_162)
                                    local_t2p_l12648_698475b37d_162 = _roots.bind(_Cell(value_162))
                                with _roots.heap.statement_context:
                                    value_164 = local_t2p_l12638_ddc2d2255b_12.get()
                                    _roots.operands[-1].append(value_164)
                                    value_165 = _storage._read_tag_37f69ecb266d05(value_164, _roots.operands[-1])
                                    value_166 = value_165 == 6
                                    if value_166:
                                        def value_167():
                                            nonlocal local_t2p_l12642_5d2c407e71_28, local_t2p_l12646_6a3d18e665_129, local_t2p_l12647_1580ef30bd_144
                                            with _roots.heap.statement_context:
                                                value_168 = local_t2p_l12638_ddc2d2255b_12.get()
                                                _roots.operands[-1].append(value_168)
                                                if value_168.tag != 6:
                                                    raise PortableFault(1, None)
                                                value_169 = value_168._read(0)
                                                _roots.operands[-1].append(value_169)
                                                value_170 = _Cell(value_169)
                                                _roots.operands[-1].append(value_170)
                                                value_171 = local_t2p_l12647_1580ef30bd_144
                                                value_172 = _Cell(value_171)
                                                _roots.operands[-1].append(value_172)
                                                value_173 = local_t2p_l12648_698475b37d_162.get()
                                                _roots.operands[-1].append(value_173)
                                                value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                                                _roots.operands[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _roots.operands[-1].append(value_175)
                                                value_176 = _Cell(False)
                                                _roots.operands[-1].append(value_176)
                                                value_177 = _Cell(True)
                                                _roots.operands[-1].append(value_177)
                                                value_178 = _Cell(True)
                                                _roots.operands[-1].append(value_178)
                                                value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_170, value_172, value_175, value_176, value_177, value_178)
                                        value_167()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_180 = local_t2p_l12646_6a3d18e665_129
                                value_181 = value_180 + 1.0
                                local_t2p_l12646_6a3d18e665_129 = value_181
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_182 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                _roots.operands[-1].append(value_182)
                value_183 = _Cell(value_182)
                _roots.operands[-1].append(value_183)
                value_184 = _Cell("PowerMonitor.prototype.onBatteryPower.get")
                _roots.operands[-1].append(value_184)
                value_185 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[-1].append(value_185)
                value_186 = _Cell(value_185)
                _roots.operands[-1].append(value_186)
                def value_187(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_188 = capture0.get()
                        value_189 = _Cell(value_188)
                        return value_187(value_189)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0), (state, capture0,))
                value_190 = _roots.keep(value_187(value_186))
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5(state, value_183, value_184, value_191)
                _roots.operands[-1].append(value_192)
                local_t2p_l12649_73481683f9_192 = _roots.bind(_Cell(value_192))
            with _roots.heap.statement_context:
                value_194 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_195)
                _roots.operands[-1].append(value_196)
                value_197 = _Cell(value_196)
                _roots.operands[-1].append(value_197)
                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(value_198)
                _roots.operands[-1].append(value_199)
                value_200 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_197, value_199)
                _roots.operands[-1].append(value_200)
                value_201 = _Cell(value_200)
                _roots.operands[-1].append(value_201)
                value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_201)
                _roots.operands[-1].append(value_202)
                local_t2p_l12650_8c887f364a_202 = _roots.bind(_Cell(value_202))
            with _roots.heap.statement_context:
                value_204 = local_t2p_l12650_8c887f364a_202.get()
                _roots.operands[-1].append(value_204)
                value_205 = _storage._read_tag_37f69ecb266d05(value_204, _roots.operands[-1])
                value_206 = value_205 == 6
                if value_206:
                    with _roots.heap.statement_context:
                        value_207 = local_t2p_l12650_8c887f364a_202.get()
                        _roots.operands[-1].append(value_207)
                        if value_207.tag != 6:
                            raise PortableFault(1, None)
                        value_208 = value_207._read(0)
                        _roots.operands[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _roots.operands[-1].append(value_209)
                        value_210 = _Cell("get")
                        _roots.operands[-1].append(value_210)
                        value_211 = local_t2p_l12649_73481683f9_192.get()
                        _roots.operands[-1].append(value_211)
                        value_212 = _storage._copy_37f69ecb266d05(value_211, False)
                        _roots.operands[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _roots.operands[-1].append(value_213)
                        value_214 = _Cell(True)
                        _roots.operands[-1].append(value_214)
                        value_215 = _Cell(True)
                        _roots.operands[-1].append(value_215)
                        value_216 = _Cell(True)
                        _roots.operands[-1].append(value_216)
                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_209, value_210, value_213, value_214, value_215, value_216)
                    with _roots.heap.statement_context:
                        value_218 = local_t2p_l12650_8c887f364a_202.get()
                        _roots.operands[-1].append(value_218)
                        if value_218.tag != 6:
                            raise PortableFault(1, None)
                        value_219 = value_218._read(0)
                        _roots.operands[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        value_221 = _Cell("configurable")
                        _roots.operands[-1].append(value_221)
                        value_222 = True
                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_222,))
                        _roots.operands[-1].append(value_223)
                        value_224 = _Cell(value_223)
                        _roots.operands[-1].append(value_224)
                        value_225 = _Cell(True)
                        _roots.operands[-1].append(value_225)
                        value_226 = _Cell(True)
                        _roots.operands[-1].append(value_226)
                        value_227 = _Cell(True)
                        _roots.operands[-1].append(value_227)
                        value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_220, value_221, value_224, value_225, value_226, value_227)
                else:
                    pass
            with _roots.heap.statement_context:
                value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_229)
                value_230 = _Cell(value_229)
                _roots.operands[-1].append(value_230)
                value_231 = _Cell("defineProperty")
                _roots.operands[-1].append(value_231)
                value_232 = local_t2p_l12638_ddc2d2255b_12.get()
                _roots.operands[-1].append(value_232)
                value_233 = _storage._copy_37f69ecb266d05(value_232, False)
                _roots.operands[-1].append(value_233)
                value_234 = _Cell(value_233)
                _roots.operands[-1].append(value_234)
                value_235 = local_t2p_l12650_8c887f364a_202.get()
                _roots.operands[-1].append(value_235)
                value_236 = _storage._copy_37f69ecb266d05(value_235, False)
                _roots.operands[-1].append(value_236)
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                def value_238(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, capture0, capture1)
                    def clone():
                        value_239 = capture0.get()
                        value_240 = _storage._copy_37f69ecb266d05(value_239, True)
                        value_241 = _Cell(value_240)
                        value_242 = capture1.get()
                        value_243 = _storage._copy_37f69ecb266d05(value_242, True)
                        value_244 = _Cell(value_243)
                        return value_238(value_241, value_244)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a), (state, capture0, capture1,))
                value_245 = _roots.keep(value_238(value_234, value_237))
                value_246 = _Cell(value_245)
                _roots.operands[-1].append(value_246)
                value_247 = _Cell("Object.defineProperty")
                _roots.operands[-1].append(value_247)
                value_248 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_230, value_231, value_246, value_247)
                _roots.operands[-1].append(value_248)
            with _roots.heap.statement_context:
                value_249 = local_t2p_l12637_8b733d8b46_1.get()
                _roots.operands[-1].append(value_249)
                value_250 = _Cell(value_249)
                _roots.operands[-1].append(value_250)
                value_251 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[-1].append(value_251)
                if value_251 is None:
                    raise PortableFault(1, None)
                value_252 = value_251.get()
                _roots.operands[-1].append(value_252)
                value_253 = (value_252._fields[1].get() if value_252._addressed & (1 << 1) else value_252._fields[1])
                _roots.operands[-1].append(value_253)
                value_254 = _storage._copy_37f69ecb266d05(value_253, False)
                _roots.operands[-1].append(value_254)
                value_255 = _Cell(value_254)
                _roots.operands[-1].append(value_255)
                value_256 = _Cell("PowerMonitor")
                _roots.operands[-1].append(value_256)
                def value_257():
                    def invoke():
                        return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
                    def clone():
                        return value_257()
                    return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
                value_258 = _roots.keep(value_257())
                value_259 = _Cell(value_258)
                _roots.operands[-1].append(value_259)
                value_260 = unit_37fa0439de43.fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b(state, value_250, value_255, value_256, value_259)
            with _roots.heap.statement_context:
                value_261 = local_t2p_l12637_8b733d8b46_1.get()
                _roots.operands[-1].append(value_261)
                value_262 = _Cell(value_261)
                _roots.operands[-1].append(value_262)
                value_263 = local_t2p_l12638_ddc2d2255b_12.get()
                _roots.operands[-1].append(value_263)
                value_264 = _storage._copy_37f69ecb266d05(value_263, False)
                _roots.operands[-1].append(value_264)
                value_265 = _Cell(value_264)
                _roots.operands[-1].append(value_265)
                value_266 = _Cell("PowerMonitor.prototype")
                _roots.operands[-1].append(value_266)
                def value_267():
                    def invoke():
                        return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
                    def clone():
                        return value_267()
                    return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
                value_268 = _roots.keep(value_267())
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                value_270 = unit_37fa0439de43.fn_t2p_rt_node24_events_ts_jsEmitterComplet_71bb8ac61b(state, value_262, value_265, value_266, value_269)
            with _roots.heap.statement_context:
                value_271 = _roots.keep(None)
                try:
                    value_273 = local_t2p_l12640_0f98d3f9e6_25.get()
                    _roots.operands[-1].append(value_273)
                    if value_273 is None:
                        raise PortableFault(1, None)
                    value_274 = value_273.get()
                    _roots.operands[-1].append(value_274)
                    value_272 = value_274
                except PortableFault as value_275:
                    value_271 = value_275
                    value_272 = None
                value_276 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[-1].append(value_276)
                value_277 = _Cell(value_276)
                _roots.operands[-1].append(value_277)
                value_278 = local_t2p_l12638_ddc2d2255b_12.get()
                _roots.operands[-1].append(value_278)
                value_279 = _storage._copy_37f69ecb266d05(value_278, False)
                _roots.operands[-1].append(value_279)
                value_280 = _Cell(value_279)
                _roots.operands[-1].append(value_280)
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_281)
                value_282 = _Cell(value_281)
                _roots.operands[-1].append(value_282)
                value_283 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_280, value_282)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell(value_283)
                _roots.operands[-1].append(value_284)
                value_285 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_284)
                _roots.operands[-1].append(value_285)
                value_286 = _Cell(value_285)
                _roots.operands[-1].append(value_286)
                value_287 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_277, value_286)
                _roots.operands[-1].append(value_287)
                if value_271 is not None:
                    raise value_271
                value_272._cell(0).value = _storage._store_37f69ecb266d05(value_272._cell(0).value, value_287)
            try:
                value_288 = local_t2p_l12640_0f98d3f9e6_25.get()
                _roots.operands[0].append(value_288)
                return value_288
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3(state, local_t2p_l12651_b18e305a91_0, local_t2p_l12652_61b75b343f_1) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3"
    with state._heap.frame(state, (local_t2p_l12651_b18e305a91_0, local_t2p_l12652_61b75b343f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12651_b18e305a91_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_4)
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l12651_b18e305a91_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l12652_61b75b343f_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(5).value = value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335(state, local_t2p_l12653_1e9ad696c3_0, local_t2p_l12654_65e08ad12a_1, local_t2p_l12655_cd53b4b949_2):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = True
    with state._heap.frame(state, (local_t2p_l12653_1e9ad696c3_0, local_t2p_l12654_65e08ad12a_1, local_t2p_l12655_cd53b4b949_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12653_1e9ad696c3_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
                value_7 = _roots.keep(not (value_6))
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l12653_1e9ad696c3_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l12654_65e08ad12a_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l12655_cd53b4b949_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, capture0, capture1)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                if value_13 is None:
                    raise PortableFault(1, None)
                value_26 = value_13.invoke(value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, local_t2p_l12656_6c61ed90c7_0):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = True
    with state._heap.frame(state, (local_t2p_l12656_6c61ed90c7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12656_6c61ed90c7_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l12656_6c61ed90c7_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(7).value = False
            finally:
                _roots.heap.poll()
            try:
                value_13 = local_t2p_l12656_6c61ed90c7_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                local_t2p_l12657_ca70295656_15 = _roots.bind(_Cell(value_15))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    value_19 = local_t2p_l12656_6c61ed90c7_0.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
                _roots.operands[-1].append(value_22)
                if value_17 is not None:
                    raise value_17
                value_18._cell(5).value = value_22
            with _roots.heap.statement_context:
                value_23 = _roots.keep(None)
                try:
                    value_25 = local_t2p_l12656_6c61ed90c7_0.get()
                    _roots.operands[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _roots.operands[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_28)
                if value_23 is not None:
                    raise value_23
                value_24._cell(4).value = _storage._store_37f69ecb266d05(value_24._cell(4).value, value_28)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l12657_ca70295656_15.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, capture0)
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                _roots.operands[0].append(value_34)
                return value_34
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d(state, local_t2p_l12658_709707d4a8_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d"
    with state._heap.frame(state, (local_t2p_l12658_709707d4a8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12658_709707d4a8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l12659_22d2f140c0_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12659_22d2f140c0_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, local_t2p_l12660_a2f0f7e26b_0, local_t2p_l12661_b34e8c6b7d_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b"
    with state._heap.frame(state, (local_t2p_l12660_a2f0f7e26b_0, local_t2p_l12661_b34e8c6b7d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, local_t2p_l12662_cee687ed6b_0):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811"
    with state._heap.frame(state, (local_t2p_l12662_cee687ed6b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l12662_cee687ed6b_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l12663_7a4d83bf5e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l12663_7a4d83bf5e_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, local_t2p_l12664_9f5351a54c_0, local_t2p_l12665_6b37f30451_1, local_t2p_l12666_d7f718d0d5_2, local_t2p_l12667_26225a8077_3):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, unit_3f738d404a83, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = True
    with state._heap.frame(state, (local_t2p_l12664_9f5351a54c_0, local_t2p_l12665_6b37f30451_1, local_t2p_l12666_d7f718d0d5_2, local_t2p_l12667_26225a8077_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12664_9f5351a54c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_6)
            with _roots.heap.statement_context:
                value_8 = _roots.keep(None)
                try:
                    value_10 = local_t2p_l12664_9f5351a54c_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l12664_9f5351a54c_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
                _roots.operands[-1].append(value_18)
                if value_8 is not None:
                    raise value_8
                value_9._cell(4).value = _storage._store_37f69ecb266d05(value_9._cell(4).value, value_18)
            try:
                value_19 = local_t2p_l12664_9f5351a54c_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                local_t2p_l12668_7ae87ac83b_22 = _roots.bind(_Cell(value_22))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_24 = local_t2p_l12665_6b37f30451_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("emit")
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l12669_a29d152858_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l12669_a29d152858_28.get()
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell("bind")
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l12665_6b37f30451_1.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                def value_37(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, capture0)
                    def clone():
                        value_38 = capture0.get()
                        value_39 = _storage._copy_37f69ecb266d05(value_38, True)
                        value_40 = _Cell(value_39)
                        return value_37(value_40)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811), (state, capture0,))
                value_41 = _roots.keep(value_37(value_36))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("this.emit.bind")
                _roots.operands[-1].append(value_43)
                value_44 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_32, value_33, value_42, value_43)
                _roots.operands[-1].append(value_44)
                local_t2p_l12670_3bf404b50e_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                value_46 = local_t2p_l12668_7ae87ac83b_22.get()
                _roots.operands[-1].append(value_46)
                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("emit")
                _roots.operands[-1].append(value_49)
                value_50 = local_t2p_l12670_3bf404b50e_44.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_48, value_49, value_52)
            with _roots.heap.statement_context:
                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, local_t2p_l12671_8ac2400eba_0, local_t2p_l12672_b904f2391f_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, unit_7f4a941242ea, unit_a3f5c78ce292, unit_d577c6c56bab
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_e as unit_7f4a941242ea
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = True
    with state._heap.frame(state, (local_t2p_l12671_8ac2400eba_0, local_t2p_l12672_b904f2391f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("newListener")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("powerBootstrap")
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l12671_8ac2400eba_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l12672_b904f2391f_1.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_37f69ecb266d05(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_10, value_13))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_7f4a941242ea.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_f5f2e6e4c5(state, value_7, value_8, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_5, value_23], 2))
                        local_t2p_l12673_8fd8a707d6_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l12673_8fd8a707d6_24)
                    value_27 = _roots.keep(value_26)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, local_t2p_l12674_3c71062865_0, local_t2p_l12675_5f4add7862_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = True
    with state._heap.frame(state, (local_t2p_l12674_3c71062865_0, local_t2p_l12675_5f4add7862_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Class constructor PowerMonitor cannot be invoked without 'new'")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, local_t2p_l12676_2eeba27087_0, local_t2p_l12677_1acf22ddb6_1, local_t2p_l12678_af64cb6c57_2):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58"
    with state._heap.frame(state, (local_t2p_l12676_2eeba27087_0, local_t2p_l12677_1acf22ddb6_1, local_t2p_l12678_af64cb6c57_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12676_2eeba27087_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l12677_1acf22ddb6_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, local_t2p_l12679_9c06bf02d1_0, local_t2p_l12680_226f293ee8_1, local_t2p_l12681_0bca678425_2, local_t2p_l12682_68f2ad041e_3):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = True
    with state._heap.frame(state, (local_t2p_l12679_9c06bf02d1_0, local_t2p_l12680_226f293ee8_1, local_t2p_l12681_0bca678425_2, local_t2p_l12682_68f2ad041e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12679_9c06bf02d1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_6)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l12683_a7da6bf484_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l12683_a7da6bf484_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l12684_02e90f1ef7_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l12680_226f293ee8_1.get()
                value_14 = value_13 == "getSystemIdleState"
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l12684_02e90f1ef7_11.get()
                        _roots.operands[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l12682_68f2ad041e_3.get()
                        _roots.operands[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _roots.keep(len(value_18.cells))
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = value_21 > 0.0
                        if value_22:
                            value_24 = local_t2p_l12682_68f2ad041e_3.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _roots.keep(0.0)
                            if math.isnan(value_26):
                                value_26 = 0
                            elif math.isinf(value_26):
                                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                            else:
                                value_26 = int(value_26)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            if value_27 < 0 or value_27 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_28 = value_25.cells[value_27].get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_23 = value_29
                        else:
                            value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_30)
                            value_23 = value_30
                        value_31 = _roots.keep(value_16.capacity)
                        try:
                            value_16.cells.append(_Cell(value_23))
                            value_32 = _roots.keep(len(value_16.cells))
                            value_16.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                            if value_16.capacity != value_31:
                                value_16.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = local_t2p_l12679_9c06bf02d1_0.get()
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = (value_34._fields[5].get() if value_34._addressed & (1 << 5) else value_34._fields[5])
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l12680_226f293ee8_1.get()
                value_39 = local_t2p_l12684_02e90f1ef7_11.get()
                _roots.operands[-1].append(value_39)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_40 = value_37.invoke(value_38, value_39)
                _roots.operands[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l12685_9c389928a3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l12685_9c389928a3_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, local_t2p_l12686_5f44360b49_0, local_t2p_l12687_10e57c10e0_1, local_t2p_l12688_15251490e6_2):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, unit_3f738d404a83
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = True
    with state._heap.frame(state, (local_t2p_l12686_5f44360b49_0, local_t2p_l12687_10e57c10e0_1, local_t2p_l12688_15251490e6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12686_5f44360b49_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12687_10e57c10e0_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("isOnBatteryPower")
                _roots.operands[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state)
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("this.isOnBatteryPower")
                _roots.operands[-1].append(value_14)
                value_15 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_9, value_10, value_13, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, local_t2p_l12689_8d17dc021e_0, local_t2p_l12690_18ee06058a_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = True
    with state._heap.frame(state, (local_t2p_l12689_8d17dc021e_0, local_t2p_l12690_18ee06058a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l12689_8d17dc021e_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("onBatteryPower")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l12690_18ee06058a_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_8, value_11], 3))
                        local_t2p_l12691_39bf8ede81_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l12691_39bf8ede81_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, local_t2p_l12692_515e905333_0):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l12692_515e905333_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l12692_515e905333_0, _leaf_result))

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, local_t2p_l12693_5e8d965356_0, local_t2p_l12694_508b0b716a_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, unit_3f738d404a83
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = True
    with state._heap.frame(state, (local_t2p_l12693_5e8d965356_0, local_t2p_l12694_508b0b716a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12693_5e8d965356_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("emit")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12694_508b0b716a_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, capture0)
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        return value_9(value_11)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb), (state, capture0,))
                value_12 = _roots.keep(value_9(value_8))
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("native.emit")
                _roots.operands[-1].append(value_14)
                value_15 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_5, value_6, value_13, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, local_t2p_l12695_6f9ef38aaf_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc"
    with state._heap.frame(state, (local_t2p_l12695_6f9ef38aaf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12695_6f9ef38aaf_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            return None
        except _Return as returned:
            return returned.value
