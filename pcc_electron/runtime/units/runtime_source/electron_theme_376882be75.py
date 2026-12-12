# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_theme_ts_JsNativeThemeHo_df2175797f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373436383635366436353566373437335f73346137333465363137343639373636353534363836353664363534383666373337343566333533393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_read_3316348dba(self):
        return self._cell(0)

    @property
    def _slot_write_10fd874b68(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_theme_ts_JsThemeMember_6_3cd084343b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373436383635366436353566373437335f7334613733353436383635366436353464363536643632363537323566333633393337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_get_2998b3232d(self):
        return self._cell(1)

    @property
    def _slot_set_6ee0eb490f(self):
        return self._cell(2)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(3)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(4)

class Type_t2p_rt_electron_theme_ts_JsElectronTheme_dd14f9e278(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373436383635366436353566373437335f733461373334353663363536333734373236663665353436383635366436353566333833303335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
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
    def _slot_global_8001c27439(self):
        return self._cell(3)

    @property
    def _slot_members_17373ca1c7(self):
        return self._cell(4)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(5)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(6)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(7)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(8)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(9)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(10)

_linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9 = False
def fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state):
    "Generated function: fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9"
    global _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron nativeTheme requires its native appearance host")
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

def fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state):
    "Generated function: fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_theme_ts_JsNativeThemeHo_df2175797f(value_2, value_4, value_6))
                        local_t2p_l13606_880df8cceb_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l13606_880df8cceb_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = False
def fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, local_t2p_l13607_d13ec95436_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152"
    global _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = True
    with state._heap.frame(state, (local_t2p_l13607_d13ec95436_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13607_d13ec95436_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = _Cell("t2p: Electron nativeTheme owner has retired")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                        _roots.operands[-1].append(value_7)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = False
def fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, local_t2p_l13608_cf6282481f_0, local_t2p_l13609_feef990996_1) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da"
    global _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = True
    with state._heap.frame(state, (local_t2p_l13608_cf6282481f_0, local_t2p_l13609_feef990996_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13608_cf6282481f_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13609_feef990996_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_7, value_10)
                value_12 = _roots.keep(not (value_11))
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Illegal invocation: Function must be called on an object of type NativeTheme")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _roots.operands[-1].append(value_14)
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l13608_cf6282481f_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = False
def fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, local_t2p_l13610_5a9475aa2a_0) -> str:
    "Generated function: fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219"
    global _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = True
    with state._heap.frame(state, (local_t2p_l13610_5a9475aa2a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13610_5a9475aa2a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l13610_5a9475aa2a_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6.tag != 4:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == "system"
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l13610_5a9475aa2a_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = value_11 == "light"
                        value_9 = value_12
                    value_13 = value_9
                    if not value_9:
                        value_14 = local_t2p_l13610_5a9475aa2a_0.get()
                        _roots.operands[-1].append(value_14)
                        if value_14.tag != 4:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15 == "dark"
                        value_13 = value_16
                    value_5 = value_13
                if value_5:
                    try:
                        value_17 = local_t2p_l13610_5a9475aa2a_0.get()
                        if value_17.tag != 4:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        return value_18
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l13610_5a9475aa2a_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 == 4
                if value_21:
                    value_23 = local_t2p_l13610_5a9475aa2a_0.get()
                    _roots.operands[-1].append(value_23)
                    if value_23.tag != 4:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l13610_5a9475aa2a_0.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                    value_27 = value_26 == 1
                    if value_27:
                        value_28 = "null"
                    else:
                        value_29 = local_t2p_l13610_5a9475aa2a_0.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                        value_31 = value_30 == 0
                        if value_31:
                            value_32 = "undefined"
                        else:
                            value_32 = ""
                        value_28 = value_32
                    value_22 = value_28
                local_t2p_l13611_03f50b8073_32 = value_22
            with _roots.heap.statement_context:
                value_34 = local_t2p_l13611_03f50b8073_32
                value_35 = "Error processing argument at index 0, conversion failure from " + value_34
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_36)
                _roots.operands[-1].append(value_37)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = False
def fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, local_t2p_l13612_df0f7dd0a4_0, local_t2p_l13613_59e7ce8a11_1):
    "Generated function: fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d"
    global _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = True
    with state._heap.frame(state, (local_t2p_l13612_df0f7dd0a4_0, local_t2p_l13613_59e7ce8a11_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13612_df0f7dd0a4_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_4)
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13612_df0f7dd0a4_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13613_59e7ce8a11_1.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_12 = value_10.invoke(value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l13614_25b9ecd663_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13613_59e7ce8a11_1.get()
                value_15 = value_14 == "themeSource"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l13614_25b9ecd663_12.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                        value_18 = value_17 == 4
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l13614_25b9ecd663_12.get()
                            _roots.operands[-1].append(value_20)
                            if value_20.tag != 4:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            value_22 = value_21 == "system"
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l13614_25b9ecd663_12.get()
                                _roots.operands[-1].append(value_24)
                                if value_24.tag != 4:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                value_26 = value_25 == "light"
                                value_23 = value_26
                            value_27 = value_23
                            if not value_23:
                                value_28 = local_t2p_l13614_25b9ecd663_12.get()
                                _roots.operands[-1].append(value_28)
                                if value_28.tag != 4:
                                    raise PortableFault(1, None)
                                value_29 = value_28._read(0)
                                value_30 = value_29 == "dark"
                                value_27 = value_30
                            value_19 = value_27
                        if value_19:
                            try:
                                value_31 = local_t2p_l13614_25b9ecd663_12.get()
                                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                _roots.operands[0].append(value_32)
                                return value_32
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l13614_25b9ecd663_12.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                        value_35 = value_34 == 2
                        if value_35:
                            try:
                                value_36 = local_t2p_l13614_25b9ecd663_12.get()
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[0].append(value_37)
                                return value_37
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l13613_59e7ce8a11_1.get()
                value_39 = "t2p: native appearance host returned an invalid " + value_38
                value_40 = value_39 + " value"
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_41)
                _roots.operands[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = False
def fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, local_t2p_l13615_8eaab54f69_0, local_t2p_l13616_0861c6a78e_1):
    "Generated function: fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b"
    global _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b, unit_232313f05355, unit_6ec0dbd18efc, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = True
    with state._heap.frame(state, (local_t2p_l13615_8eaab54f69_0, local_t2p_l13616_0861c6a78e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13616_0861c6a78e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l13617_cfa38f4705_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13618_dc9539c645_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l13618_dc9539c645_11
                            value_14 = local_t2p_l13615_8eaab54f69_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_13 < value_20
                            value_22 = value_21
                        finally:
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l13615_8eaab54f69_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l13618_dc9539c645_11
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l13619_6a9c6b95c0_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_32 = local_t2p_l13617_cfa38f4705_10.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = local_t2p_l13619_6a9c6b95c0_30.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = local_t2p_l13619_6a9c6b95c0_30.get()
                                    _roots.operands[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = local_t2p_l13619_6a9c6b95c0_30.get()
                                    _roots.operands[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = local_t2p_l13619_6a9c6b95c0_30.get()
                                    _roots.operands[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = local_t2p_l13619_6a9c6b95c0_30.get()
                                    _roots.operands[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _roots.operands[-1].append(value_54)
                                    value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_34, value_38, value_43, value_48, value_52, value_56)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l13618_dc9539c645_11
                                value_59 = value_58 + 1.0
                                local_t2p_l13618_dc9539c645_11 = value_59
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_60 = local_t2p_l13617_cfa38f4705_10.get()
                _roots.operands[-1].append(value_60)
                value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                value_62 = value_61 == 6
                if value_62:
                    try:
                        value_63 = None
                        try:
                            value_65 = local_t2p_l13617_cfa38f4705_10.get()
                            if value_65.tag != 6:
                                raise PortableFault(1, None)
                            value_66 = value_65._read(0)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_64 = value_67
                        except PortableFault as value_68:
                            value_63 = value_68
                            value_64 = None
                        if value_63 is not None:
                            raise value_63
                        value_64._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_69 = local_t2p_l13617_cfa38f4705_10.get()
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, local_t2p_l13620_5d73d1ef63_0, local_t2p_l13621_b132aac157_1, local_t2p_l13622_f15d68e802_2, local_t2p_l13623_c476be0d7d_3):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c, unit_232313f05355, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_8214ab73f18b, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = True
    with state._heap.frame(state, (local_t2p_l13620_5d73d1ef63_0, local_t2p_l13621_b132aac157_1, local_t2p_l13622_f15d68e802_2, local_t2p_l13623_c476be0d7d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13620_5d73d1ef63_0.get()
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
                local_t2p_l13624_2628f322f0_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l13624_2628f322f0_12.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l13623_c476be0d7d_3.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l13625_c042be9faf_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            value_22 = _roots.keep(local_t2p_l13625_c042be9faf_20)
                            value_23 = _roots.keep(value_22)
                        value_24 = local_t2p_l13621_b132aac157_1.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l13622_f15d68e802_2.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
                        _roots.operands[-1].append(value_26)
                        value_27 = _roots.keep(Type_t2p_rt_electron_theme_ts_JsElectronTheme_dd14f9e278(value_14, value_15, value_17, value_19, value_23, value_24, value_25, value_26, 0.0, False, True))
                        local_t2p_l13626_f73915ec9e_27 = _roots.bind(_Cell(value_27))
                    value_29 = _roots.keep(local_t2p_l13626_f73915ec9e_27)
                    value_30 = _roots.keep(value_29)
                local_t2p_l13627_d1b3894a43_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = _roots.keep(None)
                try:
                    value_34 = local_t2p_l13627_d1b3894a43_30.get()
                    _roots.operands[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _roots.operands[-1].append(value_35)
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = _Cell("NativeTheme")
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l13624_2628f322f0_12.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l13627_d1b3894a43_30.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_37f69ecb266d05(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        return value_43(value_46, value_48)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3), (state, capture0, capture1,))
                value_49 = _roots.keep(value_43(value_40, value_42))
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_37, value_50)
                _roots.operands[-1].append(value_51)
                if value_32 is not None:
                    raise value_32
                value_33._cell(1).value = _storage._store_37f69ecb266d05(value_33._cell(1).value, value_51)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l13627_d1b3894a43_30.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("prototype")
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l13624_2628f322f0_12.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(False)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(True)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(False)
                _roots.operands[-1].append(value_63)
                value_64 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_56, value_57, value_60, value_61, value_62, value_63)
            with _roots.heap.statement_context:
                value_65 = local_t2p_l13624_2628f322f0_12.get()
                _roots.operands[-1].append(value_65)
                value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell("constructor")
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l13627_d1b3894a43_30.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _roots.operands[-1].append(value_71)
                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(True)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(True)
                _roots.operands[-1].append(value_76)
                value_77 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_67, value_68, value_73, value_74, value_75, value_76)
            with _roots.heap.statement_context:
                value_78 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
                _roots.operands[-1].append(value_78)
                local_t2p_l13628_18042074cd_78 = _roots.bind(_Cell(value_78))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13629_0e893565b7_79 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_81 = local_t2p_l13629_0e893565b7_79
                            value_82 = local_t2p_l13628_18042074cd_78.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_81 < value_86
                            value_88 = value_87
                        finally:
                            _roots.heap.poll()
                        if not value_88:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l13628_18042074cd_78.get()
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_91 = local_t2p_l13629_0e893565b7_79
                                    value_92 = value_91
                                    if math.isnan(value_92):
                                        value_92 = 0
                                    elif math.isinf(value_92):
                                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                                    else:
                                        value_92 = int(value_92)
                                    value_93 = int(value_92) & ((1 << 64) - 1)
                                    if value_93 < 0 or value_93 >= len(value_90.cells):
                                        raise PortableFault(1, None)
                                    value_94 = value_90.cells[value_93].get()
                                    local_t2p_l13630_8c48b85cbc_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_96 = local_t2p_l13630_8c48b85cbc_94.get()
                                    _roots.operands[-1].append(value_96)
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                    value_99 = value_98 != "NativeTheme.instance"
                                    if value_99:
                                        def value_100():
                                            nonlocal local_t2p_l13629_0e893565b7_79
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_100()
                                    else:
                                        pass
                                try:
                                    value_101 = local_t2p_l13630_8c48b85cbc_94.get()
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101.get()
                                    value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                    local_t2p_l13631_ba1c38e715_103 = value_103
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_105 = local_t2p_l13631_ba1c38e715_103
                                    value_106 = "NativeTheme.instance." + value_105
                                    value_107 = value_106 + ".get"
                                    value_108 = _Cell(value_107)
                                    _roots.operands[-1].append(value_108)
                                    value_109 = local_t2p_l13627_d1b3894a43_30.get()
                                    _roots.operands[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = local_t2p_l13631_ba1c38e715_103
                                    value_112 = _Cell(value_111)
                                    _roots.operands[-1].append(value_112)
                                    def value_113(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_114 = capture0.get()
                                            value_115 = _Cell(value_114)
                                            value_116 = capture1.get()
                                            value_117 = _Cell(value_116)
                                            return value_113(value_115, value_117)
                                        return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16), (state, capture0, capture1,))
                                    value_118 = _roots.keep(value_113(value_110, value_112))
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_108, value_119)
                                    _roots.operands[-1].append(value_120)
                                    local_t2p_l13632_40638fb60a_120 = _roots.bind(_Cell(value_120))
                                with _roots.heap.statement_context:
                                    value_122 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_122)
                                    local_t2p_l13633_e77f762f5d_122 = _roots.bind(_Cell(value_122))
                                with _roots.heap.statement_context:
                                    value_124 = local_t2p_l13631_ba1c38e715_103
                                    value_125 = value_124 == "themeSource"
                                    if value_125:
                                        def value_126():
                                            nonlocal local_t2p_l13629_0e893565b7_79, local_t2p_l13631_ba1c38e715_103
                                            with _roots.heap.statement_context:
                                                value_127 = _Cell("NativeTheme.instance.themeSource.set")
                                                _roots.operands[-1].append(value_127)
                                                value_128 = local_t2p_l13627_d1b3894a43_30.get()
                                                _roots.operands[-1].append(value_128)
                                                value_129 = _Cell(value_128)
                                                _roots.operands[-1].append(value_129)
                                                def value_130(capture0):
                                                    def invoke(argument1, argument2, argument3, argument4):
                                                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_131 = capture0.get()
                                                        value_132 = _Cell(value_131)
                                                        return value_130(value_132)
                                                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5), (state, capture0,))
                                                value_133 = _roots.keep(value_130(value_129))
                                                value_134 = _Cell(value_133)
                                                _roots.operands[-1].append(value_134)
                                                value_135 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_127, value_134)
                                                _roots.operands[-1].append(value_135)
                                                local_t2p_l13633_e77f762f5d_122.value = _storage._store_37f69ecb266d05(local_t2p_l13633_e77f762f5d_122.value, value_135)
                                        value_126()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_136 = local_t2p_l13627_d1b3894a43_30.get()
                                    _roots.operands[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _roots.operands[-1].append(value_137)
                                    value_138 = (value_137._fields[4].get() if value_137._addressed & (1 << 4) else value_137._fields[4])
                                    _roots.operands[-1].append(value_138)
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_139 = value_138.get()
                                    _roots.operands[-1].append(value_139)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l13631_ba1c38e715_103
                                            value_141 = local_t2p_l13632_40638fb60a_120.get()
                                            value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                            value_143 = local_t2p_l13633_e77f762f5d_122.get()
                                            value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                            value_145 = local_t2p_l13630_8c48b85cbc_94.get()
                                            if value_145 is None:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.get()
                                            value_147 = (value_146._fields[2].get() if value_146._addressed & (1 << 2) else value_146._fields[2])
                                            value_148 = local_t2p_l13630_8c48b85cbc_94.get()
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_149 = value_148.get()
                                            value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                            value_151 = Type_t2p_rt_electron_theme_ts_JsThemeMember_6_3cd084343b(value_140, value_142, value_144, value_147, value_150)
                                            local_t2p_l13634_49aff9af89_151 = _roots.bind(_Cell(value_151))
                                        finally:
                                            _roots.heap.poll()
                                        value_153 = _roots.keep(local_t2p_l13634_49aff9af89_151)
                                        value_154 = _roots.keep(value_153)
                                    value_155 = _roots.keep(value_139.capacity)
                                    try:
                                        value_139.cells.append(_Cell(value_154))
                                        value_156 = _roots.keep(len(value_139.cells))
                                        value_139.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                        if value_139.capacity != value_155:
                                            value_139.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_157 = local_t2p_l13629_0e893565b7_79
                                value_158 = value_157 + 1.0
                                local_t2p_l13629_0e893565b7_79 = value_158
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_159 = _roots.keep(None)
                try:
                    value_161 = local_t2p_l13627_d1b3894a43_30.get()
                    _roots.operands[-1].append(value_161)
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161.get()
                    _roots.operands[-1].append(value_162)
                    value_160 = value_162
                except PortableFault as value_163:
                    value_159 = value_163
                    value_160 = None
                value_164 = local_t2p_l13627_d1b3894a43_30.get()
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(value_164)
                _roots.operands[-1].append(value_165)
                value_166 = local_t2p_l13624_2628f322f0_12.get()
                _roots.operands[-1].append(value_166)
                value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_165, value_168)
                _roots.operands[-1].append(value_169)
                if value_159 is not None:
                    raise value_159
                value_160._cell(0).value = _storage._store_37f69ecb266d05(value_160._cell(0).value, value_169)
            try:
                value_170 = local_t2p_l13627_d1b3894a43_30.get()
                _roots.operands[0].append(value_170)
                return value_170
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622(state, local_t2p_l13635_18b4b06a8a_0, local_t2p_l13636_f72dbc4881_1) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622"
    with state._heap.frame(state, (local_t2p_l13635_18b4b06a8a_0, local_t2p_l13636_f72dbc4881_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13635_18b4b06a8a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_4)
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l13635_18b4b06a8a_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l13636_f72dbc4881_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(7).value = value_11
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8(state, local_t2p_l13637_eefa234946_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = True
    with state._heap.frame(state, (local_t2p_l13637_eefa234946_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13637_eefa234946_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l13637_eefa234946_0.get()
                        _roots.operands[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                        value_8 = value_7 >= 1048576.0
                        if value_8:
                            with _roots.heap.statement_context:
                                value_9 = _Cell("t2p: native theme notification resource limit")
                                _roots.operands[-1].append(value_9)
                                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                                _roots.operands[-1].append(value_10)
                        else:
                            pass
                    try:
                        value_11 = None
                        try:
                            value_13 = local_t2p_l13637_eefa234946_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_12 = value_14
                        except PortableFault as value_15:
                            value_11 = value_15
                            value_12 = None
                        value_16 = local_t2p_l13637_eefa234946_0.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
                        value_19 = value_18 + 1.0
                        if value_11 is not None:
                            raise value_11
                        value_12._cell(8).value = value_19
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2(state, local_t2p_l13638_75851a2f2b_0) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = True
    with state._heap.frame(state, (local_t2p_l13638_75851a2f2b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13638_75851a2f2b_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = _roots.keep(not (value_4))
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l13638_75851a2f2b_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
                    value_6 = value_9
                value_10 = value_6
                if not value_6:
                    value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_10 = value_11
                value_12 = value_10
                if not value_10:
                    value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsJobsPending_289503____435b8def4e(state)
                    value_12 = value_13
                value_14 = value_12
                if not value_12:
                    value_15 = local_t2p_l13638_75851a2f2b_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[8].get() if value_16._addressed & (1 << 8) else value_16._fields[8])
                    value_18 = value_17 == 0.0
                    value_14 = value_18
                if value_14:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l13638_75851a2f2b_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l13638_75851a2f2b_0.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[8].get() if value_25._addressed & (1 << 8) else value_25._fields[8])
                value_27 = value_26 - 1.0
                if value_19 is not None:
                    raise value_19
                value_20._cell(8).value = value_27
            finally:
                _roots.heap.poll()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l13638_75851a2f2b_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(9).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_33 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l13638_75851a2f2b_0.get()
                            _roots.operands[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                            _roots.operands[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                            _roots.operands[-1].append(value_39)
                            value_40 = local_t2p_l13638_75851a2f2b_0.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            def value_42(capture0):
                                def invoke():
                                    return fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521(state, capture0)
                                def clone():
                                    value_43 = capture0.get()
                                    value_44 = _Cell(value_43)
                                    return value_42(value_44)
                                return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521), (state, capture0,))
                            value_45 = _roots.keep(value_42(value_41))
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_46 = value_39.invoke(value_45)
                            _roots.operands[-1].append(value_46)
                        with _roots.heap.statement_context:
                            raise _Return(True)
                    except _Thrown as value_34:
                        raise
                except BaseException as value_34:
                    value_33 = value_34
                if not isinstance(value_33, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_33):
                            try:
                                value_47 = None
                                try:
                                    value_49 = local_t2p_l13638_75851a2f2b_0.get()
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_48 = value_50
                                except PortableFault as value_51:
                                    value_47 = value_51
                                    value_48 = None
                                if value_47 is not None:
                                    raise value_47
                                value_48._cell(9).value = False
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_34:
                        value_33 = value_34
                if value_33 is not None:
                    raise value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa(state, local_t2p_l13639_1b3e898716_0) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa"
    with state._heap.frame(state, (local_t2p_l13639_1b3e898716_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13639_1b3e898716_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("shouldUseDarkColors")
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l13640_2c6693ceac_5 = _roots.bind(_Cell(value_5))
            try:
                value_7 = local_t2p_l13640_2c6693ceac_5.get()
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, None)
                value_9 = value_8 == 2
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l13640_2c6693ceac_5.get()
                    if value_11.tag != 2:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    value_10 = value_12
                return value_10
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, local_t2p_l13641_d459ddbe16_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5"
    with state._heap.frame(state, (local_t2p_l13641_d459ddbe16_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13641_d459ddbe16_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l13641_d459ddbe16_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(10).value = False
            finally:
                _roots.heap.poll()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l13641_d459ddbe16_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(8).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_18 = local_t2p_l13641_d459ddbe16_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                local_t2p_l13642_d756e223f1_20 = _roots.bind(_Cell(value_20))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_22 = _roots.keep(None)
                try:
                    value_24 = local_t2p_l13641_d459ddbe16_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
                _roots.operands[-1].append(value_27)
                if value_22 is not None:
                    raise value_22
                value_23._cell(7).value = value_27
            with _roots.heap.statement_context:
                value_28 = local_t2p_l13642_d756e223f1_20.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0(state, capture0)
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b(state, local_t2p_l13643_8b06aa5be4_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b"
    with state._heap.frame(state, (local_t2p_l13643_8b06aa5be4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f(state, local_t2p_l13644_108127d634_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f"
    with state._heap.frame(state, (local_t2p_l13644_108127d634_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
                _roots.operands[-1].append(value_2)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, local_t2p_l13645_74c70587da_0, local_t2p_l13646_0c0a10759e_1, local_t2p_l13647_8cf5d367d1_2, local_t2p_l13648_9b913c42ba_3, local_t2p_l13649_12e428f38a_4, local_t2p_l13650_a88fb4ab85_5):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, unit_232313f05355, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = True
    with state._heap.frame(state, (local_t2p_l13645_74c70587da_0, local_t2p_l13646_0c0a10759e_1, local_t2p_l13647_8cf5d367d1_2, local_t2p_l13648_9b913c42ba_3, local_t2p_l13649_12e428f38a_4, local_t2p_l13650_a88fb4ab85_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13648_9b913c42ba_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    value_11 = local_t2p_l13649_12e428f38a_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = local_t2p_l13646_0c0a10759e_1.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_13, value_18)
                    _roots.operands[-1].append(value_19)
                    value_10 = value_19
                else:
                    value_20 = local_t2p_l13646_0c0a10759e_1.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = local_t2p_l13648_9b913c42ba_3.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = local_t2p_l13647_8cf5d367d1_2.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_24, value_27)
                    value_29 = _roots.keep(not (value_28))
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l13649_12e428f38a_4.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                        value_33 = value_32 == 6
                        value_30 = value_33
                    if value_30:
                        value_35 = local_t2p_l13649_12e428f38a_4.get()
                        _roots.operands[-1].append(value_35)
                        if value_35.tag != 6:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_34 = value_39
                    else:
                        value_40 = local_t2p_l13645_74c70587da_0.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                        _roots.operands[-1].append(value_41)
                        value_34 = value_41
                    value_42 = _Cell(value_34)
                    _roots.operands[-1].append(value_42)
                    value_43 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_21, value_42)
                    _roots.operands[-1].append(value_43)
                    value_10 = value_43
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16(state, local_t2p_l13651_ca5522d65d_0, local_t2p_l13652_1722fced92_1, local_t2p_l13653_171379c987_2, local_t2p_l13654_428970feb2_3, local_t2p_l13655_f543ae3f17_4, local_t2p_l13656_62f290e846_5):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16"
    with state._heap.frame(state, (local_t2p_l13651_ca5522d65d_0, local_t2p_l13652_1722fced92_1, local_t2p_l13653_171379c987_2, local_t2p_l13654_428970feb2_3, local_t2p_l13655_f543ae3f17_4, local_t2p_l13656_62f290e846_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13651_ca5522d65d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13655_f543ae3f17_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_8, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l13651_ca5522d65d_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l13652_1722fced92_1.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5(state, local_t2p_l13657_7c7edf41a6_0, local_t2p_l13658_de3fc94576_1, local_t2p_l13659_7c91efe936_2, local_t2p_l13660_21c5ff1913_3, local_t2p_l13661_e2f866dd34_4):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5, unit_6ec0dbd18efc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = True
    with state._heap.frame(state, (local_t2p_l13657_7c7edf41a6_0, local_t2p_l13658_de3fc94576_1, local_t2p_l13659_7c91efe936_2, local_t2p_l13660_21c5ff1913_3, local_t2p_l13661_e2f866dd34_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13657_7c7edf41a6_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13660_21c5ff1913_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_7, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l13657_7c7edf41a6_0.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[7].get() if value_13._addressed & (1 << 7) else value_13._fields[7])
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l13661_e2f866dd34_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(0.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, value_21)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_23 = value_16.invoke(value_22)
            with _roots.heap.statement_context:
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59(state, local_t2p_l13662_1d56a288d5_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59, unit_8214ab73f18b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = True
    with state._heap.frame(state, (local_t2p_l13662_1d56a288d5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("updated")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = local_t2p_l13662_1d56a288d5_0.get()
                        _roots.operands[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_10], 2))
                        local_t2p_l13663_10696efdab_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l13663_10696efdab_11)
                    value_14 = _roots.keep(value_13)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521(state, local_t2p_l13664_93160bd6b8_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521, unit_3f738d404a83
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_3f738d404a83
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = True
    with state._heap.frame(state, (local_t2p_l13664_93160bd6b8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13664_93160bd6b8_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("emit")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13664_93160bd6b8_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59(state, capture0)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("nativeTheme.emit")
                _roots.operands[-1].append(value_15)
                value_16 = unit_3f738d404a83.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__1f0440d430(state, value_6, value_7, value_14, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0(state, local_t2p_l13665_c61ae3c00f_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0"
    with state._heap.frame(state, (local_t2p_l13665_c61ae3c00f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13665_c61ae3c00f_0.get()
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
