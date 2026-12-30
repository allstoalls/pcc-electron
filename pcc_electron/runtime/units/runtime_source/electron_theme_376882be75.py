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
    global _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron nativeTheme requires its native appearance host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state):
    "Generated function: fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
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
                        local_t2p_l24685_cdc9293a03_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l24685_cdc9293a03_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = False
def fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, local_t2p_l24686_dc0237163a_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152"
    global _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152 = True
    with state._heap.frame(state, (local_t2p_l24686_dc0237163a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24686_dc0237163a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron nativeTheme owner has retired")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = False
def fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, local_t2p_l24687_9abf7a16cc_0, local_t2p_l24688_16764da25c_1) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da"
    global _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da = True
    with state._heap.frame(state, (local_t2p_l24687_9abf7a16cc_0, local_t2p_l24688_16764da25c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24687_9abf7a16cc_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24688_16764da25c_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("Illegal invocation: Function must be called on an object of type NativeTheme")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l24687_9abf7a16cc_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = False
def fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, local_t2p_l24689_6f6b2cc4e5_0) -> str:
    "Generated function: fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219"
    global _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219 = True
    with state._heap.frame(state, (local_t2p_l24689_6f6b2cc4e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24689_6f6b2cc4e5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 4
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l24689_6f6b2cc4e5_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 4:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    value_8 = value_7 == "system"
                    value_9 = value_8
                    if not value_8:
                        value_10 = local_t2p_l24689_6f6b2cc4e5_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10.tag != 4:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        value_12 = value_11 == "light"
                        value_9 = value_12
                    value_13 = value_9
                    if not value_9:
                        value_14 = local_t2p_l24689_6f6b2cc4e5_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14.tag != 4:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        value_16 = value_15 == "dark"
                        value_13 = value_16
                    value_5 = value_13
                if value_5:
                    try:
                        value_17 = local_t2p_l24689_6f6b2cc4e5_0.get()
                        if value_17.tag != 4:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        return value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l24689_6f6b2cc4e5_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 4
                if value_21:
                    value_23 = local_t2p_l24689_6f6b2cc4e5_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23.tag != 4:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    value_22 = value_24
                else:
                    value_25 = local_t2p_l24689_6f6b2cc4e5_0.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                    value_27 = value_26 == 1
                    if value_27:
                        value_28 = "null"
                    else:
                        value_29 = local_t2p_l24689_6f6b2cc4e5_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                        value_31 = value_30 == 0
                        if value_31:
                            value_32 = "undefined"
                        else:
                            value_32 = ""
                        value_28 = value_32
                    value_22 = value_28
                local_t2p_l24690_11c1858d32_32 = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l24690_11c1858d32_32
                value_35 = "Error processing argument at index 0, conversion failure from " + value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36)
                _stmt_stack[-1].append(value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = False
def fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, local_t2p_l24691_52e271cc5b_0, local_t2p_l24692_bf4356e315_1):
    "Generated function: fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d"
    global _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d = True
    with state._heap.frame(state, (local_t2p_l24691_52e271cc5b_0, local_t2p_l24692_bf4356e315_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24691_52e271cc5b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24691_52e271cc5b_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[7].get() if value_7._addressed & (1 << 7) else value_7._fields[7])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24692_bf4356e315_1.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_12 = value_10.invoke(value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l24693_7621afb1cf_12 = value_12
                _roots.scopes[-1].append(local_t2p_l24693_7621afb1cf_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l24692_bf4356e315_1.get()
                value_15 = value_14 == "themeSource"
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l24693_7621afb1cf_12
                        value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                        value_18 = value_17 == 4
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l24693_7621afb1cf_12
                            if value_20.tag != 4:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            value_22 = value_21 == "system"
                            value_23 = value_22
                            if not value_22:
                                value_24 = local_t2p_l24693_7621afb1cf_12
                                if value_24.tag != 4:
                                    raise PortableFault(1, None)
                                value_25 = value_24._read(0)
                                value_26 = value_25 == "light"
                                value_23 = value_26
                            value_27 = value_23
                            if not value_23:
                                value_28 = local_t2p_l24693_7621afb1cf_12
                                if value_28.tag != 4:
                                    raise PortableFault(1, None)
                                value_29 = value_28._read(0)
                                value_30 = value_29 == "dark"
                                value_27 = value_30
                            value_19 = value_27
                        if value_19:
                            try:
                                value_31 = local_t2p_l24693_7621afb1cf_12
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                _roots.operands[0].append(value_32)
                                return value_32
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l24693_7621afb1cf_12
                        value_34 = _storage._read_tag_722c8d56560652(value_33, _roots.operands[-1])
                        value_35 = value_34 == 2
                        if value_35:
                            try:
                                value_36 = local_t2p_l24693_7621afb1cf_12
                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                _roots.operands[0].append(value_37)
                                return value_37
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l24692_bf4356e315_1.get()
                value_39 = "t2p: native appearance host returned an invalid " + value_38
                value_40 = value_39 + " value"
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = False
def fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, local_t2p_l24694_3e771d4f60_0, local_t2p_l24695_546c8be358_1):
    "Generated function: fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b"
    global _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b = True
    with state._heap.frame(state, (local_t2p_l24694_3e771d4f60_0, local_t2p_l24695_546c8be358_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24695_546c8be358_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l24696_c57c99dbe4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l24696_c57c99dbe4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24697_5121ea5d25_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l24697_5121ea5d25_11
                            value_14 = local_t2p_l24694_3e771d4f60_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l24694_3e771d4f60_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l24697_5121ea5d25_11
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
                                    local_t2p_l24698_5e2157251a_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l24698_5e2157251a_30)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l24696_c57c99dbe4_10
                                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l24698_5e2157251a_30
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l24698_5e2157251a_30
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _storage._copy_722c8d56560652(value_41, False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = local_t2p_l24698_5e2157251a_30
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l24698_5e2157251a_30
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l24698_5e2157251a_30
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_34, value_38, value_43, value_48, value_52, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l24697_5121ea5d25_11
                                value_59 = value_58 + 1.0
                                local_t2p_l24697_5121ea5d25_11 = value_59
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l24696_c57c99dbe4_10
                value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                value_62 = value_61 == 7
                if value_62:
                    try:
                        value_63 = None
                        try:
                            value_65 = local_t2p_l24696_c57c99dbe4_10
                            if value_65.tag != 7:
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
                        value_64._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_69 = local_t2p_l24696_c57c99dbe4_10
                value_70 = _storage._copy_722c8d56560652(value_69, False)
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c(state, local_t2p_l24699_548dfa771c_0, local_t2p_l24700_b1f122e3fc_1, local_t2p_l24701_00904ed22a_2, local_t2p_l24702_f075ba256f_3):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_8214ab73f18b, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c:
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_fc5ba1081c = True
    with state._heap.frame(state, (local_t2p_l24699_548dfa771c_0, local_t2p_l24700_b1f122e3fc_1, local_t2p_l24701_00904ed22a_2, local_t2p_l24702_f075ba256f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24699_548dfa771c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l24703_0c245f7801_12 = value_12
                _roots.scopes[-1].append(local_t2p_l24703_0c245f7801_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l24703_0c245f7801_12
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l24702_f075ba256f_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l24704_d738060f4f_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l24704_d738060f4f_20)
                            value_23 = value_22
                        value_24 = local_t2p_l24700_b1f122e3fc_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l24701_00904ed22a_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(Type_t2p_rt_electron_theme_ts_JsElectronTheme_dd14f9e278(value_14, value_15, value_17, value_19, value_23, value_24, value_25, value_26, 0.0, False, True))
                        local_t2p_l24705_a0e1a8e71f_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l24705_a0e1a8e71f_27)
                    value_30 = value_29
                local_t2p_l24706_6fd8e2a98d_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l24706_6fd8e2a98d_30.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = _Cell("NativeTheme")
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l24703_0c245f7801_12
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l24706_6fd8e2a98d_30.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_722c8d56560652(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        return value_43(value_46, value_48)
                    return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3), (state, capture0, capture1,))
                value_49 = _roots.keep(value_43(value_40, value_42))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_37, value_50)
                _stmt_stack[-1].append(value_51)
                if value_32 is not None:
                    raise value_32
                value_33._cell(1).value = _storage._store_722c8d56560652(value_33._cell(1).value, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l24706_6fd8e2a98d_30.get()
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("prototype")
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l24703_0c245f7801_12
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_56, value_57, value_60, value_61, value_62, value_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l24703_0c245f7801_12
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("constructor")
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l24706_6fd8e2a98d_30.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_67, value_68, value_73, value_74, value_75, value_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
                _stmt_stack[-1].append(value_78)
                local_t2p_l24707_fd0b2c038e_78 = value_78
                _roots.scopes[-1].append(local_t2p_l24707_fd0b2c038e_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l24708_6ceead08c9_79 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_81 = local_t2p_l24708_6ceead08c9_79
                            value_82 = local_t2p_l24707_fd0b2c038e_78
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_81 < value_86
                            value_88 = value_87
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_88:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_89 = local_t2p_l24707_fd0b2c038e_78
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_91 = local_t2p_l24708_6ceead08c9_79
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
                                    local_t2p_l24709_2e8f2edc0b_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l24709_2e8f2edc0b_94)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l24709_2e8f2edc0b_94
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                    value_99 = value_98 != "NativeTheme.instance"
                                    if value_99:
                                        def value_100():
                                            nonlocal local_t2p_l24708_6ceead08c9_79
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_100()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_101 = local_t2p_l24709_2e8f2edc0b_94
                                    if value_101 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_101.get()
                                    value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                    local_t2p_l24710_dc786e1f2f_103 = value_103
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l24710_dc786e1f2f_103
                                    value_106 = "NativeTheme.instance." + value_105
                                    value_107 = value_106 + ".get"
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l24706_6fd8e2a98d_30.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l24710_dc786e1f2f_103
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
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
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_108, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    local_t2p_l24711_c4f81cf2b4_120 = value_120
                                    _roots.scopes[-1].append(local_t2p_l24711_c4f81cf2b4_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_122)
                                    local_t2p_l24712_95f3827304_122 = _roots.bind(_Cell(value_122))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_124 = local_t2p_l24710_dc786e1f2f_103
                                    value_125 = value_124 == "themeSource"
                                    if value_125:
                                        def value_126():
                                            nonlocal local_t2p_l24708_6ceead08c9_79, local_t2p_l24710_dc786e1f2f_103
                                            with _roots.heap.statement_context:
                                                value_127 = _Cell("NativeTheme.instance.themeSource.set")
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = local_t2p_l24706_6fd8e2a98d_30.get()
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = _Cell(value_128)
                                                _stmt_stack[-1].append(value_129)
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
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_127, value_134)
                                                _stmt_stack[-1].append(value_135)
                                                local_t2p_l24712_95f3827304_122.value = _storage._store_722c8d56560652(local_t2p_l24712_95f3827304_122.value, value_135)
                                        value_126()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l24706_6fd8e2a98d_30.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = (value_137._fields[4].get() if value_137._addressed & (1 << 4) else value_137._fields[4])
                                    _stmt_stack[-1].append(value_138)
                                    if value_138 is None:
                                        raise PortableFault(1, None)
                                    value_139 = value_138.get()
                                    _stmt_stack[-1].append(value_139)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l24710_dc786e1f2f_103
                                            value_141 = local_t2p_l24711_c4f81cf2b4_120
                                            value_142 = _storage._copy_722c8d56560652(value_141, False)
                                            value_143 = local_t2p_l24712_95f3827304_122.get()
                                            value_144 = _storage._copy_722c8d56560652(value_143, False)
                                            value_145 = local_t2p_l24709_2e8f2edc0b_94
                                            if value_145 is None:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.get()
                                            value_147 = (value_146._fields[2].get() if value_146._addressed & (1 << 2) else value_146._fields[2])
                                            value_148 = local_t2p_l24709_2e8f2edc0b_94
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_149 = value_148.get()
                                            value_150 = (value_149._fields[3].get() if value_149._addressed & (1 << 3) else value_149._fields[3])
                                            value_151 = Type_t2p_rt_electron_theme_ts_JsThemeMember_6_3cd084343b(value_140, value_142, value_144, value_147, value_150)
                                            local_t2p_l24713_733dde461e_151 = _roots.bind(_Cell(value_151))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_153 = _roots.keep(local_t2p_l24713_733dde461e_151)
                                        value_154 = value_153
                                    value_155 = value_139.capacity
                                    try:
                                        value_139.cells.append(_Cell(value_154))
                                        value_156 = len(value_139.cells)
                                        value_139.capacity = value_155 if value_156 <= value_155 else max(value_156, max(1, value_155 * 2))
                                        if value_139.capacity != value_155:
                                            value_139.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_157 = local_t2p_l24708_6ceead08c9_79
                                value_158 = value_157 + 1.0
                                local_t2p_l24708_6ceead08c9_79 = value_158
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_159 = None
                try:
                    value_161 = local_t2p_l24706_6fd8e2a98d_30.get()
                    _stmt_stack[-1].append(value_161)
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161.get()
                    _stmt_stack[-1].append(value_162)
                    value_160 = value_162
                except PortableFault as value_163:
                    value_159 = value_163
                    value_160 = None
                value_164 = local_t2p_l24706_6fd8e2a98d_30.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l24703_0c245f7801_12
                value_167 = _storage._copy_722c8d56560652(value_166, False)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_165, value_168)
                _stmt_stack[-1].append(value_169)
                if value_159 is not None:
                    raise value_159
                value_160._cell(0).value = _storage._store_722c8d56560652(value_160._cell(0).value, value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_170 = local_t2p_l24706_6fd8e2a98d_30.get()
                _roots.operands[0].append(value_170)
                return value_170
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622(state, local_t2p_l24714_de68f9218a_0, local_t2p_l24715_4b200c77d7_1) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_6c9cbd3622"
    with state._heap.frame(state, (local_t2p_l24714_de68f9218a_0, local_t2p_l24715_4b200c77d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24714_de68f9218a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_ensure_1285____01b8f05152(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l24714_de68f9218a_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l24715_4b200c77d7_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(7).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8(state, local_t2p_l24716_8f68776d1b_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_f30fea0cd8 = True
    with state._heap.frame(state, (local_t2p_l24716_8f68776d1b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24716_8f68776d1b_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l24716_8f68776d1b_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                        value_8 = value_7 >= 1048576.0
                        if value_8:
                            _stmt_stack.append([])
                            try:
                                value_9 = _Cell("t2p: native theme notification resource limit")
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
                                _stmt_stack[-1].append(value_10)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = None
                        try:
                            value_13 = local_t2p_l24716_8f68776d1b_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_12 = value_14
                        except PortableFault as value_15:
                            value_11 = value_15
                            value_12 = None
                        value_16 = local_t2p_l24716_8f68776d1b_0.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
                        value_19 = value_18 + 1.0
                        if value_11 is not None:
                            raise value_11
                        value_12._cell(8).value = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = False
def fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2(state, local_t2p_l24717_b3cdebad2e_0) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2"
    global _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2, unit_4d89f1d7a209, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_theme_ts_jsElectronTheme_53f0d516f2 = True
    with state._heap.frame(state, (local_t2p_l24717_b3cdebad2e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24717_b3cdebad2e_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l24717_b3cdebad2e_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[9].get() if value_8._addressed & (1 << 9) else value_8._fields[9])
                    value_6 = value_9
                value_10 = value_6
                if not value_6:
                    value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state)
                    value_10 = value_11
                value_12 = value_10
                if not value_10:
                    value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739(state)
                    value_12 = value_13
                value_14 = value_12
                if not value_12:
                    value_15 = local_t2p_l24717_b3cdebad2e_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[8].get() if value_16._addressed & (1 << 8) else value_16._fields[8])
                    value_18 = value_17 == 0.0
                    value_14 = value_18
                if value_14:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l24717_b3cdebad2e_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l24717_b3cdebad2e_0.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[8].get() if value_25._addressed & (1 << 8) else value_25._fields[8])
                value_27 = value_26 - 1.0
                if value_19 is not None:
                    raise value_19
                value_20._cell(8).value = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l24717_b3cdebad2e_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l24717_b3cdebad2e_0.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l24717_b3cdebad2e_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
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
                            _stmt_stack[-1].append(value_46)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            raise _Return(True)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                                    value_49 = local_t2p_l24717_b3cdebad2e_0.get()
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
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_34:
                        value_33 = value_34
                if value_33 is not None:
                    raise value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa(state, local_t2p_l24718_b724df0f44_0) -> bool:
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa"
    with state._heap.frame(state, (local_t2p_l24718_b724df0f44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24718_b724df0f44_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("shouldUseDarkColors")
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l24719_bd5cd3621a_5 = value_5
                _roots.scopes[-1].append(local_t2p_l24719_bd5cd3621a_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l24719_bd5cd3621a_5
                value_8 = _storage._read_tag_722c8d56560652(value_7, None)
                value_9 = value_8 == 2
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l24719_bd5cd3621a_5
                    if value_11.tag != 2:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    value_10 = value_12
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5(state, local_t2p_l24720_5194d8a1a7_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_jsElectronTheme_b769d004e5"
    with state._heap.frame(state, (local_t2p_l24720_5194d8a1a7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24720_5194d8a1a7_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79, invoke, clone, state._function_code(fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l24720_5194d8a1a7_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l24720_5194d8a1a7_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l24720_5194d8a1a7_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                local_t2p_l24721_0de522b408_20 = value_20
                _roots.scopes[-1].append(local_t2p_l24721_0de522b408_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l24720_5194d8a1a7_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = fn_t2p_rt_electron_theme_ts_absent_1142____72ce9bc3c0(state)
                _stmt_stack[-1].append(value_27)
                if value_22 is not None:
                    raise value_22
                value_23._cell(7).value = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l24721_0de522b408_20
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b(state, local_t2p_l24722_521de44832_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_172f29940b"
    with state._heap.frame(state, (local_t2p_l24722_521de44832_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f(state, local_t2p_l24723_9c6d99f319_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_93ee6ac49f"
    with state._heap.frame(state, (local_t2p_l24723_9c6d99f319_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_theme_ts_missing_1034____edcd6f98f9(state)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_1_63b001da42"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3(state, local_t2p_l24724_e7bf19f0a1_0, local_t2p_l24725_b4841b67e1_1, local_t2p_l24726_0a618393cb_2, local_t2p_l24727_7341a32c59_3, local_t2p_l24728_b47c97d21c_4, local_t2p_l24729_75ab1c55ac_5):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3, unit_6ec0dbd18efc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_4df7654bd3 = True
    with state._heap.frame(state, (local_t2p_l24724_e7bf19f0a1_0, local_t2p_l24725_b4841b67e1_1, local_t2p_l24726_0a618393cb_2, local_t2p_l24727_7341a32c59_3, local_t2p_l24728_b47c97d21c_4, local_t2p_l24729_75ab1c55ac_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24727_7341a32c59_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    value_11 = local_t2p_l24728_b47c97d21c_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l24725_b4841b67e1_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, value_13, value_18)
                    _stmt_stack[-1].append(value_19)
                    value_10 = value_19
                else:
                    value_20 = local_t2p_l24725_b4841b67e1_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l24727_7341a32c59_3.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _storage._copy_722c8d56560652(value_22, False)
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l24726_0a618393cb_2.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_24, value_27)
                    value_29 = not (value_28)
                    value_30 = value_29
                    if value_29:
                        value_31 = local_t2p_l24728_b47c97d21c_4.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                        value_33 = value_32 == 7
                        value_30 = value_33
                    if value_30:
                        value_35 = local_t2p_l24728_b47c97d21c_4.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35.tag != 7:
                            raise PortableFault(1, None)
                        value_36 = value_35._read(0)
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_34 = value_39
                    else:
                        value_40 = local_t2p_l24724_e7bf19f0a1_0.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_34 = value_41
                    value_42 = _Cell(value_34)
                    _stmt_stack[-1].append(value_42)
                    value_43 = fn_t2p_rt_electron_theme_ts_object_2351____3e0f9c6c1b(state, value_21, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_10 = value_43
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16(state, local_t2p_l24730_2c8a20642f_0, local_t2p_l24731_689b94c14d_1, local_t2p_l24732_c7b199bd79_2, local_t2p_l24733_f1f3ff0565_3, local_t2p_l24734_0d2e59420a_4, local_t2p_l24735_b6c73fa274_5):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_d26ef7bd16"
    with state._heap.frame(state, (local_t2p_l24730_2c8a20642f_0, local_t2p_l24731_689b94c14d_1, local_t2p_l24732_c7b199bd79_2, local_t2p_l24733_f1f3ff0565_3, local_t2p_l24734_0d2e59420a_4, local_t2p_l24735_b6c73fa274_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24730_2c8a20642f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24734_0d2e59420a_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l24730_2c8a20642f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l24731_689b94c14d_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_theme_ts_read_1978____5e20a1721d(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5(state, local_t2p_l24736_0cbe2a1b1a_0, local_t2p_l24737_03bc6673f9_1, local_t2p_l24738_763be70cf2_2, local_t2p_l24739_ca92908eaa_3, local_t2p_l24740_8501942969_4):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5, unit_6ec0dbd18efc, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_3_41570a41c5 = True
    with state._heap.frame(state, (local_t2p_l24736_0cbe2a1b1a_0, local_t2p_l24737_03bc6673f9_1, local_t2p_l24738_763be70cf2_2, local_t2p_l24739_ca92908eaa_3, local_t2p_l24740_8501942969_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24736_0cbe2a1b1a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24739_ca92908eaa_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_theme_ts_brand_1401____4b05e3d3da(state, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l24736_0cbe2a1b1a_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[7].get() if value_13._addressed & (1 << 7) else value_13._fields[7])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l24740_8501942969_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_theme_ts_source_1604____5ecdd38219(state, value_21)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_23 = value_16.invoke(value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59(state, local_t2p_l24741_f0eb3bef61_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59, unit_8214ab73f18b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59:
        from pcc_electron.runtime.units.runtime_source import electron_event_1eb9ab9214 as unit_8214ab73f18b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_cc36c57b59 = True
    with state._heap.frame(state, (local_t2p_l24741_f0eb3bef61_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _Cell("updated")
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l24741_f0eb3bef61_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_8214ab73f18b.fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_10], 2))
                        local_t2p_l24742_b5087cb867_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24742_b5087cb867_11)
                    value_14 = value_13
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = False
def fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521(state, local_t2p_l24743_7cb1cb29c1_0):
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521"
    global _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_theme_ts_t2p_static_fn_4_50b830f521 = True
    with state._heap.frame(state, (local_t2p_l24743_7cb1cb29c1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24743_7cb1cb29c1_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("emit")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24743_7cb1cb29c1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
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
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("nativeTheme.emit")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_6, value_7, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_62abcdeb79"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0(state, local_t2p_l24744_a06c5d8d34_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_ts_t2p_static_fn_5_6a135274f0"
    with state._heap.frame(state, (local_t2p_l24744_a06c5d8d34_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24744_a06c5d8d34_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
