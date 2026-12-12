# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663634363936313663366636373566373437335f733461373334343639363136633666363734383666373337343566333633323330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_isWindow_cb4fb88ff8(self):
        return self._cell(1)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(2)

    @property
    def _slot_close_310ff20014(self):
        return self._cell(3)

class Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663634363936313663366636373566373437335f7334613733343536633635363337343732366636653434363936313663366636373566333733373336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(3)

    @property
    def _slot_normalizer_fbbb4f94f1(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = False
def fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03"
    global _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron dialog requires its native desktop host")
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

def fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke():
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _roots.keep(Type_t2p_rt_electron_dialog_ts_JsDialogHost_6_b04b5c76e4(value_2, value_4, value_6, value_8))
                        local_t2p_l12470_3a22389c34_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l12470_3a22389c34_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = False
def fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, local_t2p_l12471_0d5d03b801_0, local_t2p_l12472_a7faab183e_1, local_t2p_l12473_431d2b6b9a_2):
    "Generated function: fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe"
    global _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe = True
    with state._heap.frame(state, (local_t2p_l12471_0d5d03b801_0, local_t2p_l12472_a7faab183e_1, local_t2p_l12473_431d2b6b9a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12471_0d5d03b801_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12472_a7faab183e_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l12474_99fd57cf00_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l12474_99fd57cf00_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                value_13 = value_12 == 0
                if value_13:
                    value_15 = local_t2p_l12473_431d2b6b9a_2.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                else:
                    value_17 = local_t2p_l12474_99fd57cf00_9.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_14 = value_18
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = False
def fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, local_t2p_l12475_72eca26849_0, local_t2p_l12476_f428f23761_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireString__849840766e"
    global _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_dialog_ts_requireString__849840766e = True
    with state._heap.frame(state, (local_t2p_l12475_72eca26849_0, local_t2p_l12476_f428f23761_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12475_72eca26849_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 4
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l12476_f428f23761_1.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_7)
                        _roots.operands[-1].append(value_8)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = False
def fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, local_t2p_l12477_9950dce504_0, local_t2p_l12478_3486cb8855_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a"
    global _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a = True
    with state._heap.frame(state, (local_t2p_l12477_9950dce504_0, local_t2p_l12478_3486cb8855_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12477_9950dce504_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l12478_3486cb8855_1.get()
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_7)
                        _roots.operands[-1].append(value_8)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = False
def fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, local_t2p_l12479_f987475315_0) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f"
    global _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f = True
    with state._heap.frame(state, (local_t2p_l12479_f987475315_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayGlobal_261937____22e6b9e806(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("isArray")
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l12479_f987475315_0.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l12480_65c999c5cb_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    value_10 = _roots.keep(local_t2p_l12480_65c999c5cb_8)
                    value_11 = _roots.keep(value_10)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_3, value_4, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                return value_15
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = False
def fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, local_t2p_l12481_5be2b5cd4b_0, local_t2p_l12482_43fa36cd2d_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022"
    global _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022 = True
    with state._heap.frame(state, (local_t2p_l12481_5be2b5cd4b_0, local_t2p_l12482_43fa36cd2d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_5 = local_t2p_l12481_5be2b5cd4b_0.get()
                            _roots.operands[-1].append(value_5)
                            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                            _roots.operands[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_7)
                    except _Thrown as value_4:
                        if value_4.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12483_0cde7017a9_8 = _roots.bind(_Cell(value_4.value))
                        else:
                            raise
                except BaseException as value_4:
                    value_3 = value_4
                if not isinstance(value_3, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_3):
                            pass
                    except BaseException as value_4:
                        value_3 = value_4
                if value_3 is not None:
                    raise value_3
            with _roots.heap.statement_context:
                value_10 = local_t2p_l12482_43fa36cd2d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_12)
                _roots.operands[-1].append(value_13)
                raise _Return(value_13)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = False
def fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, local_t2p_l12484_13bd0e4d73_0):
    "Generated function: fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792"
    global _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792, unit_881de94e997a, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792 = True
    with state._heap.frame(state, (local_t2p_l12484_13bd0e4d73_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12484_13bd0e4d73_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                if value_4:
                    try:
                        value_5 = local_t2p_l12484_13bd0e4d73_0.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[0].append(value_6)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12484_13bd0e4d73_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("replaceAll")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l12485_d4ffda01fd_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l12485_d4ffda01fd_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l12484_13bd0e4d73_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("&(&?)")
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell("g")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_881de94e997a.fn_t2p_rt_regexp_ts_jsRegExpNew_35490____44b5a1b302(state, value_19, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell("$1")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _roots.keep(_Vector([value_22, value_25], 2))
                        local_t2p_l12486_ec48f3cfe9_26 = _roots.bind(_Cell(value_26))
                    value_28 = _roots.keep(local_t2p_l12486_ec48f3cfe9_26)
                    value_29 = _roots.keep(value_28)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("e.replaceAll")
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(True)
                _roots.operands[-1].append(value_32)
                value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_18, value_30, value_31, value_32)
                _roots.operands[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = False
def fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, local_t2p_l12487_b4c9b47c5f_0, local_t2p_l12488_f2906bbefd_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c"
    global _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c = True
    with state._heap.frame(state, (local_t2p_l12487_b4c9b47c5f_0, local_t2p_l12488_f2906bbefd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12488_f2906bbefd_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_5, value_8)
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l12487_b4c9b47c5f_0.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell("length")
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_16)
                    value_18 = value_17 > 1.0
                    value_10 = value_18
                if value_10:
                    value_19 = 1.0
                else:
                    value_19 = 0.0
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_20)
                _roots.operands[-1].append(value_21)
                local_t2p_l12489_e9917f9123_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l12487_b4c9b47c5f_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("entries")
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l12487_b4c9b47c5f_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = _Vector([], 0)
                        local_t2p_l12490_83460de367_32 = _roots.bind(_Cell(value_32))
                    finally:
                        _roots.heap.poll()
                    value_34 = _roots.keep(local_t2p_l12490_83460de367_32)
                    value_35 = _roots.keep(value_34)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell("n.entries")
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(True)
                _roots.operands[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_28, value_31, value_36, value_37, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l12491_ef33bcbf7f_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l12491_ef33bcbf7f_39.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_43)
                _roots.operands[-1].append(value_44)
                local_t2p_l12492_a72bbdfc6d_44 = _roots.bind(_Cell(value_44))
            with _roots.heap.statement_context:
                value_46 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_48 = local_t2p_l12492_a72bbdfc6d_44.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(0.0)
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_50, value_51)
                            local_t2p_l12493_cf0a22261b_52 = value_52
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_54 = local_t2p_l12493_cf0a22261b_52
                                    value_55 = value_54 >= 0.0
                                    value_56 = value_55
                                finally:
                                    _roots.heap.poll()
                                if not value_56:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_57 = local_t2p_l12492_a72bbdfc6d_44.get()
                                            _roots.operands[-1].append(value_57)
                                            value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                            _roots.operands[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _roots.operands[-1].append(value_59)
                                            value_60 = local_t2p_l12493_cf0a22261b_52
                                            value_61 = _Cell(value_60)
                                            _roots.operands[-1].append(value_61)
                                            value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_59, value_61)
                                            _roots.operands[-1].append(value_62)
                                            value_63 = _Cell(value_62)
                                            _roots.operands[-1].append(value_63)
                                            value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_63)
                                            _roots.operands[-1].append(value_64)
                                            local_t2p_l12494_89f90c3a09_64 = _roots.bind(_Cell(value_64))
                                        with _roots.heap.statement_context:
                                            value_66 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_66)
                                            local_t2p_l12495_36911a87b4_66 = _roots.bind(_Cell(value_66))
                                        with _roots.heap.statement_context:
                                            value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_68)
                                            local_t2p_l12496_fac248a022_68 = _roots.bind(_Cell(value_68))
                                        with _roots.heap.statement_context:
                                            value_70 = _roots.keep(None)
                                            try:
                                                try:
                                                    def value_72():
                                                        nonlocal local_t2p_l12493_cf0a22261b_52
                                                        with _roots.heap.statement_context:
                                                            value_73 = local_t2p_l12494_89f90c3a09_64.get()
                                                            _roots.operands[-1].append(value_73)
                                                            value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                                                            _roots.operands[-1].append(value_74)
                                                            value_75 = _Cell(value_74)
                                                            _roots.operands[-1].append(value_75)
                                                            value_76 = _Cell(0.0)
                                                            _roots.operands[-1].append(value_76)
                                                            value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_75, value_76)
                                                            local_t2p_l12497_c08e0583d7_77 = value_77
                                                        with _roots.heap.statement_context:
                                                            value_79 = local_t2p_l12497_c08e0583d7_77
                                                            value_80 = value_79 >= 0.0
                                                            if value_80:
                                                                with _roots.heap.statement_context:
                                                                    value_81 = local_t2p_l12494_89f90c3a09_64.get()
                                                                    _roots.operands[-1].append(value_81)
                                                                    value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                                                                    _roots.operands[-1].append(value_82)
                                                                    value_83 = _Cell(value_82)
                                                                    _roots.operands[-1].append(value_83)
                                                                    value_84 = local_t2p_l12497_c08e0583d7_77
                                                                    value_85 = _Cell(value_84)
                                                                    _roots.operands[-1].append(value_85)
                                                                    value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_83, value_85)
                                                                    _roots.operands[-1].append(value_86)
                                                                    local_t2p_l12495_36911a87b4_66.value = _storage._store_37f69ecb266d05(local_t2p_l12495_36911a87b4_66.value, value_86)
                                                                with _roots.heap.statement_context:
                                                                    value_87 = local_t2p_l12494_89f90c3a09_64.get()
                                                                    _roots.operands[-1].append(value_87)
                                                                    value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                                                    _roots.operands[-1].append(value_88)
                                                                    value_89 = _Cell(value_88)
                                                                    _roots.operands[-1].append(value_89)
                                                                    value_90 = local_t2p_l12497_c08e0583d7_77
                                                                    value_91 = value_90 + 1.0
                                                                    value_92 = _Cell(value_91)
                                                                    _roots.operands[-1].append(value_92)
                                                                    value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_89, value_92)
                                                                    local_t2p_l12498_1c45a941c5_93 = value_93
                                                                with _roots.heap.statement_context:
                                                                    value_95 = local_t2p_l12498_1c45a941c5_93
                                                                    value_96 = value_95 >= 0.0
                                                                    if value_96:
                                                                        with _roots.heap.statement_context:
                                                                            value_97 = local_t2p_l12494_89f90c3a09_64.get()
                                                                            _roots.operands[-1].append(value_97)
                                                                            value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                                                            _roots.operands[-1].append(value_98)
                                                                            value_99 = _Cell(value_98)
                                                                            _roots.operands[-1].append(value_99)
                                                                            value_100 = local_t2p_l12498_1c45a941c5_93
                                                                            value_101 = _Cell(value_100)
                                                                            _roots.operands[-1].append(value_101)
                                                                            value_102 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_99, value_101)
                                                                            _roots.operands[-1].append(value_102)
                                                                            local_t2p_l12496_fac248a022_68.value = _storage._store_37f69ecb266d05(local_t2p_l12496_fac248a022_68.value, value_102)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_103 = local_t2p_l12494_89f90c3a09_64.get()
                                                            _roots.operands[-1].append(value_103)
                                                            value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                                            _roots.operands[-1].append(value_104)
                                                            value_105 = _Cell(value_104)
                                                            _roots.operands[-1].append(value_105)
                                                            value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_105)
                                                    value_72()
                                                except _Thrown as value_71:
                                                    if value_71.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l12499_356bcbc43c_106 = _roots.bind(_Cell(value_71.value))
                                                            with _roots.heap.statement_context:
                                                                value_108 = local_t2p_l12494_89f90c3a09_64.get()
                                                                _roots.operands[-1].append(value_108)
                                                                value_109 = _storage._copy_37f69ecb266d05(value_108, False)
                                                                _roots.operands[-1].append(value_109)
                                                                value_110 = _Cell(value_109)
                                                                _roots.operands[-1].append(value_110)
                                                                value_111 = local_t2p_l12499_356bcbc43c_106.get()
                                                                _roots.operands[-1].append(value_111)
                                                                value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                                                                _roots.operands[-1].append(value_112)
                                                                value_113 = _Cell(value_112)
                                                                _roots.operands[-1].append(value_113)
                                                                value_114 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_110, value_113)
                                                                _roots.operands[-1].append(value_114)
                                                    else:
                                                        raise
                                            except BaseException as value_71:
                                                value_70 = value_71
                                            if not isinstance(value_70, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_70):
                                                        pass
                                                except BaseException as value_71:
                                                    value_70 = value_71
                                            if value_70 is not None:
                                                raise value_70
                                        with _roots.heap.statement_context:
                                            value_115 = local_t2p_l12496_fac248a022_68.get()
                                            _roots.operands[-1].append(value_115)
                                            value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                            _roots.operands[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _roots.operands[-1].append(value_117)
                                            value_118 = _Cell("toLowerCase")
                                            _roots.operands[-1].append(value_118)
                                            value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_117, value_118)
                                            _roots.operands[-1].append(value_119)
                                            value_120 = _Cell(value_119)
                                            _roots.operands[-1].append(value_120)
                                            value_121 = local_t2p_l12496_fac248a022_68.get()
                                            _roots.operands[-1].append(value_121)
                                            value_122 = _storage._copy_37f69ecb266d05(value_121, False)
                                            _roots.operands[-1].append(value_122)
                                            value_123 = _Cell(value_122)
                                            _roots.operands[-1].append(value_123)
                                            def value_124():
                                                nonlocal local_t2p_l12493_cf0a22261b_52
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_125 = _Vector([], 0)
                                                        local_t2p_l12500_ed7d7eee8f_125 = _roots.bind(_Cell(value_125))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_127 = _roots.keep(local_t2p_l12500_ed7d7eee8f_125)
                                                    value_128 = _roots.keep(value_127)
                                                return value_128
                                            value_129 = _roots.keep(value_124())
                                            value_130 = _Cell(value_129)
                                            _roots.operands[-1].append(value_130)
                                            value_131 = _Cell("t.toLowerCase")
                                            _roots.operands[-1].append(value_131)
                                            value_132 = _Cell(True)
                                            _roots.operands[-1].append(value_132)
                                            value_133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_120, value_123, value_130, value_131, value_132)
                                            _roots.operands[-1].append(value_133)
                                            local_t2p_l12501_c06c4e8a7b_133 = _roots.bind(_Cell(value_133))
                                        with _roots.heap.statement_context:
                                            value_135 = local_t2p_l12501_c06c4e8a7b_133.get()
                                            _roots.operands[-1].append(value_135)
                                            value_136 = _storage._copy_37f69ecb266d05(value_135, False)
                                            _roots.operands[-1].append(value_136)
                                            value_137 = _Cell(value_136)
                                            _roots.operands[-1].append(value_137)
                                            value_138 = _Cell("cancel")
                                            _roots.operands[-1].append(value_138)
                                            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_138)
                                            _roots.operands[-1].append(value_139)
                                            value_140 = _Cell(value_139)
                                            _roots.operands[-1].append(value_140)
                                            value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_137, value_140)
                                            value_142 = value_141
                                            if not value_141:
                                                value_143 = local_t2p_l12501_c06c4e8a7b_133.get()
                                                _roots.operands[-1].append(value_143)
                                                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                                                _roots.operands[-1].append(value_144)
                                                value_145 = _Cell(value_144)
                                                _roots.operands[-1].append(value_145)
                                                value_146 = _Cell("no")
                                                _roots.operands[-1].append(value_146)
                                                value_147 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_146)
                                                _roots.operands[-1].append(value_147)
                                                value_148 = _Cell(value_147)
                                                _roots.operands[-1].append(value_148)
                                                value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_145, value_148)
                                                value_142 = value_149
                                            if value_142:
                                                def value_150():
                                                    nonlocal local_t2p_l12493_cf0a22261b_52
                                                    try:
                                                        value_151 = local_t2p_l12495_36911a87b4_66.get()
                                                        value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                                        local_t2p_l12489_e9917f9123_21.value = _storage._store_37f69ecb266d05(local_t2p_l12489_e9917f9123_21.value, value_152)
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_153 = local_t2p_l12492_a72bbdfc6d_44.get()
                                                        _roots.operands[-1].append(value_153)
                                                        value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                                                        _roots.operands[-1].append(value_154)
                                                        value_155 = _Cell(value_154)
                                                        _roots.operands[-1].append(value_155)
                                                        value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_155)
                                                    with _roots.heap.statement_context:
                                                        value_157 = local_t2p_l12489_e9917f9123_21.get()
                                                        _roots.operands[-1].append(value_157)
                                                        value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                                        _roots.operands[-1].append(value_158)
                                                        raise _Return(value_158)
                                                value_150()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_159 = local_t2p_l12492_a72bbdfc6d_44.get()
                                            _roots.operands[-1].append(value_159)
                                            value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                                            _roots.operands[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _roots.operands[-1].append(value_161)
                                            value_162 = local_t2p_l12493_cf0a22261b_52
                                            value_163 = value_162 + 1.0
                                            value_164 = _Cell(value_163)
                                            _roots.operands[-1].append(value_164)
                                            value_165 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_161, value_164)
                                            local_t2p_l12493_cf0a22261b_52 = value_165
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
                    except _Thrown as value_47:
                        if value_47.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12502_ae2ec2874a_165 = _roots.bind(_Cell(value_47.value))
                                with _roots.heap.statement_context:
                                    value_167 = local_t2p_l12492_a72bbdfc6d_44.get()
                                    _roots.operands[-1].append(value_167)
                                    value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                                    _roots.operands[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _roots.operands[-1].append(value_169)
                                    value_170 = local_t2p_l12502_ae2ec2874a_165.get()
                                    _roots.operands[-1].append(value_170)
                                    value_171 = _storage._copy_37f69ecb266d05(value_170, False)
                                    _roots.operands[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _roots.operands[-1].append(value_172)
                                    value_173 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_169, value_172)
                                    _roots.operands[-1].append(value_173)
                                    raise _Return(value_173)
                        else:
                            raise
                except BaseException as value_47:
                    value_46 = value_47
                if not isinstance(value_46, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_46):
                            pass
                    except BaseException as value_47:
                        value_46 = value_47
                if value_46 is not None:
                    raise value_46
            with _roots.heap.statement_context:
                value_174 = local_t2p_l12489_e9917f9123_21.get()
                _roots.operands[-1].append(value_174)
                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                _roots.operands[-1].append(value_175)
                raise _Return(value_175)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = False
def fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, local_t2p_l12503_5528146a2d_0, local_t2p_l12504_623c5a276a_1, local_t2p_l12505_ab9dc140bf_2, local_t2p_l12506_5632fc671d_3):
    "Generated function: fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb"
    global _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb, unit_14232b3dff1b, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb = True
    with state._heap.frame(state, (local_t2p_l12503_5528146a2d_0, local_t2p_l12504_623c5a276a_1, local_t2p_l12505_ab9dc140bf_2, local_t2p_l12506_5632fc671d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l12506_5632fc671d_3.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._read_tag_37f69ecb266d05(value_9, _roots.operands[-1])
                    value_11 = value_10 == 1
                    value_8 = value_11
                if value_8:
                    with _roots.heap.statement_context:
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_12)
                        local_t2p_l12506_5632fc671d_3.value = _storage._store_37f69ecb266d05(local_t2p_l12506_5632fc671d_3.value, value_12)
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l12506_5632fc671d_3.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("type")
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("none")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l12506_5632fc671d_3.get()
                        _roots.operands[-1].append(value_21)
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("message")
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell("")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_27)
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("buttons")
                _roots.operands[-1].append(value_32)
                with _roots.heap.scope_context:
                    try:
                        value_33 = _Vector([], 0)
                        local_t2p_l12507_5193892595_33 = _roots.bind(_Cell(value_33))
                    finally:
                        _roots.heap.poll()
                    value_35 = _roots.keep(local_t2p_l12507_5193892595_33)
                    value_36 = _roots.keep(value_35)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_31, value_32, value_39)
                _roots.operands[-1].append(value_40)
                local_t2p_l12508_85951263bf_40 = _roots.bind(_Cell(value_40))
            with _roots.heap.statement_context:
                value_42 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("cancelId")
                _roots.operands[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_44, value_45)
                _roots.operands[-1].append(value_46)
                local_t2p_l12509_281e67e9ff_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("signal")
                _roots.operands[-1].append(value_51)
                value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_51)
                _roots.operands[-1].append(value_52)
                local_t2p_l12510_182b6e5531_52 = _roots.bind(_Cell(value_52))
            with _roots.heap.statement_context:
                value_54 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("checkboxLabel")
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("")
                _roots.operands[-1].append(value_58)
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_58)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_56, value_57, value_60)
                _roots.operands[-1].append(value_61)
                local_t2p_l12511_9ba1f07cc2_61 = _roots.bind(_Cell(value_61))
            with _roots.heap.statement_context:
                value_63 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_63)
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell("checkboxChecked")
                _roots.operands[-1].append(value_66)
                value_67 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_65, value_66)
                _roots.operands[-1].append(value_67)
                local_t2p_l12512_704c5c4d85_67 = _roots.bind(_Cell(value_67))
            with _roots.heap.statement_context:
                value_69 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell("defaultId")
                _roots.operands[-1].append(value_72)
                value_73 = _roots.keep(-(1.0))
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_74)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_71, value_72, value_76)
                _roots.operands[-1].append(value_77)
                local_t2p_l12513_9856f23610_77 = _roots.bind(_Cell(value_77))
            with _roots.heap.statement_context:
                value_79 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_79)
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell("detail")
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("")
                _roots.operands[-1].append(value_83)
                value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_83)
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_81, value_82, value_85)
                _roots.operands[-1].append(value_86)
                local_t2p_l12514_0bf6ac9d74_86 = _roots.bind(_Cell(value_86))
            with _roots.heap.statement_context:
                value_88 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_88)
                value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell("icon")
                _roots.operands[-1].append(value_91)
                value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                value_94 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_90, value_91, value_93)
                _roots.operands[-1].append(value_94)
                local_t2p_l12515_a5f3606f24_94 = _roots.bind(_Cell(value_94))
            with _roots.heap.statement_context:
                value_96 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_96)
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("textWidth")
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(0.0)
                _roots.operands[-1].append(value_100)
                value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_98, value_99, value_102)
                _roots.operands[-1].append(value_103)
                local_t2p_l12516_d1930e1970_103 = _roots.bind(_Cell(value_103))
            with _roots.heap.statement_context:
                value_105 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_105)
                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell("noLink")
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(False)
                _roots.operands[-1].append(value_109)
                value_110 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_109)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_107, value_108, value_111)
                _roots.operands[-1].append(value_112)
                local_t2p_l12517_0b49a55b83_112 = _roots.bind(_Cell(value_112))
            with _roots.heap.statement_context:
                value_114 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_114)
                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("message")
                _roots.operands[-1].append(value_117)
                value_118 = _Cell("")
                _roots.operands[-1].append(value_118)
                value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_118)
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_116, value_117, value_120)
                _roots.operands[-1].append(value_121)
                local_t2p_l12518_5c829ef338_121 = _roots.bind(_Cell(value_121))
            with _roots.heap.statement_context:
                value_123 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_123)
                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell(value_124)
                _roots.operands[-1].append(value_125)
                value_126 = _Cell("title")
                _roots.operands[-1].append(value_126)
                value_127 = _Cell("")
                _roots.operands[-1].append(value_127)
                value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_127)
                _roots.operands[-1].append(value_128)
                value_129 = _Cell(value_128)
                _roots.operands[-1].append(value_129)
                value_130 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_125, value_126, value_129)
                _roots.operands[-1].append(value_130)
                local_t2p_l12519_724e4ea676_130 = _roots.bind(_Cell(value_130))
            with _roots.heap.statement_context:
                value_132 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = _Cell("type")
                _roots.operands[-1].append(value_135)
                value_136 = _Cell("none")
                _roots.operands[-1].append(value_136)
                value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_136)
                _roots.operands[-1].append(value_137)
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_134, value_135, value_138)
                _roots.operands[-1].append(value_139)
                local_t2p_l12520_d405b1efca_139 = _roots.bind(_Cell(value_139))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_141 = []
                        for value_142 in (
                            ("none",),
                            ("info",),
                            ("warning",),
                            ("error",),
                            ("question",),
                        ):
                            value_143 = _Cell(value_142[0])
                            _roots.operands[-1].append(value_143)
                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_143)
                            _roots.operands[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _roots.operands[-1].append(value_145)
                            value_141.append(value_145)
                        value_146 = _roots.keep(_Vector(value_141, 5))
                        local_t2p_l12521_c9f98cd284_146 = _roots.bind(_Cell(value_146))
                    value_148 = _roots.keep(local_t2p_l12521_c9f98cd284_146)
                    value_149 = _roots.keep(value_148)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                value_151 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_150)
                _roots.operands[-1].append(value_151)
                local_t2p_l12522_3991196c40_151 = _roots.bind(_Cell(value_151))
            with _roots.heap.statement_context:
                value_153 = local_t2p_l12522_3991196c40_151.get()
                _roots.operands[-1].append(value_153)
                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = _Cell("indexOf")
                _roots.operands[-1].append(value_156)
                value_157 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_155, value_156)
                _roots.operands[-1].append(value_157)
                local_t2p_l12523_a84478c109_157 = _roots.bind(_Cell(value_157))
            with _roots.heap.statement_context:
                value_159 = local_t2p_l12523_a84478c109_157.get()
                _roots.operands[-1].append(value_159)
                value_160 = _storage._copy_37f69ecb266d05(value_159, False)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell(value_160)
                _roots.operands[-1].append(value_161)
                value_162 = local_t2p_l12522_3991196c40_151.get()
                _roots.operands[-1].append(value_162)
                value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                with _roots.heap.scope_context:
                    try:
                        value_165 = local_t2p_l12520_d405b1efca_139.get()
                        value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                        value_167 = _Cell(value_166)
                        value_168 = _Vector([value_167], 1)
                        local_t2p_l12524_380c245f73_168 = _roots.bind(_Cell(value_168))
                    finally:
                        _roots.heap.poll()
                    value_170 = _roots.keep(local_t2p_l12524_380c245f73_168)
                    value_171 = _roots.keep(value_170)
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = _Cell("[\"none\",\"info\",\"warning\",\"error\",\"question\"].indexOf")
                _roots.operands[-1].append(value_173)
                value_174 = _Cell(True)
                _roots.operands[-1].append(value_174)
                value_175 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_161, value_164, value_172, value_173, value_174)
                _roots.operands[-1].append(value_175)
                local_t2p_l12525_b4e7658aef_175 = _roots.bind(_Cell(value_175))
            with _roots.heap.statement_context:
                value_177 = local_t2p_l12525_b4e7658aef_175.get()
                _roots.operands[-1].append(value_177)
                value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                _roots.operands[-1].append(value_178)
                value_179 = _Cell(value_178)
                _roots.operands[-1].append(value_179)
                value_180 = _roots.keep(-(1.0))
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_181)
                _roots.operands[-1].append(value_182)
                value_183 = _Cell(value_182)
                _roots.operands[-1].append(value_183)
                value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_179, value_183)
                if value_184:
                    with _roots.heap.statement_context:
                        value_185 = _Cell("Invalid message box type")
                        _roots.operands[-1].append(value_185)
                        value_186 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_185)
                        _roots.operands[-1].append(value_186)
                        _roots.operands[0].append(value_186)
                        return value_186
                else:
                    pass
            with _roots.heap.statement_context:
                value_187 = local_t2p_l12508_85951263bf_40.get()
                _roots.operands[-1].append(value_187)
                value_188 = _storage._copy_37f69ecb266d05(value_187, False)
                _roots.operands[-1].append(value_188)
                value_189 = _Cell(value_188)
                _roots.operands[-1].append(value_189)
                value_190 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_189)
                value_191 = _roots.keep(not (value_190))
                if value_191:
                    with _roots.heap.statement_context:
                        value_192 = _Cell("Buttons must be an array")
                        _roots.operands[-1].append(value_192)
                        value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_192)
                        _roots.operands[-1].append(value_193)
                        _roots.operands[0].append(value_193)
                        return value_193
                else:
                    pass
            with _roots.heap.statement_context:
                value_194 = local_t2p_l12506_5632fc671d_3.get()
                _roots.operands[-1].append(value_194)
                value_195 = _storage._copy_37f69ecb266d05(value_194, False)
                _roots.operands[-1].append(value_195)
                value_196 = _Cell(value_195)
                _roots.operands[-1].append(value_196)
                value_197 = _Cell("normalizeAccessKeys")
                _roots.operands[-1].append(value_197)
                value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_196, value_197)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(value_198)
                _roots.operands[-1].append(value_199)
                value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_199)
                if value_200:
                    with _roots.heap.statement_context:
                        value_201 = local_t2p_l12508_85951263bf_40.get()
                        _roots.operands[-1].append(value_201)
                        value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                        _roots.operands[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _roots.operands[-1].append(value_203)
                        value_204 = _Cell("map")
                        _roots.operands[-1].append(value_204)
                        value_205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_203, value_204)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _roots.operands[-1].append(value_206)
                        value_207 = local_t2p_l12508_85951263bf_40.get()
                        _roots.operands[-1].append(value_207)
                        value_208 = _storage._copy_37f69ecb266d05(value_207, False)
                        _roots.operands[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _roots.operands[-1].append(value_209)
                        with _roots.heap.scope_context:
                            try:
                                value_210 = local_t2p_l12503_5528146a2d_0.get()
                                if value_210 is None:
                                    raise PortableFault(1, None)
                                value_211 = value_210.get()
                                value_212 = (value_211._fields[4].get() if value_211._addressed & (1 << 4) else value_211._fields[4])
                                value_213 = _storage._copy_37f69ecb266d05(value_212, False)
                                value_214 = _Cell(value_213)
                                value_215 = _Vector([value_214], 1)
                                local_t2p_l12526_692c34281f_215 = _roots.bind(_Cell(value_215))
                            finally:
                                _roots.heap.poll()
                            value_217 = _roots.keep(local_t2p_l12526_692c34281f_215)
                            value_218 = _roots.keep(value_217)
                        value_219 = _Cell(value_218)
                        _roots.operands[-1].append(value_219)
                        value_220 = _Cell("n.map")
                        _roots.operands[-1].append(value_220)
                        value_221 = _Cell(True)
                        _roots.operands[-1].append(value_221)
                        value_222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_206, value_209, value_219, value_220, value_221)
                        _roots.operands[-1].append(value_222)
                        local_t2p_l12508_85951263bf_40.value = _storage._store_37f69ecb266d05(local_t2p_l12508_85951263bf_40.value, value_222)
                else:
                    pass
            with _roots.heap.statement_context:
                value_223 = local_t2p_l12519_724e4ea676_130.get()
                _roots.operands[-1].append(value_223)
                value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                _roots.operands[-1].append(value_224)
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                value_226 = _Cell("Title must be a string")
                _roots.operands[-1].append(value_226)
                value_227 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_225, value_226)
            with _roots.heap.statement_context:
                value_228 = local_t2p_l12517_0b49a55b83_112.get()
                _roots.operands[-1].append(value_228)
                value_229 = _storage._read_tag_37f69ecb266d05(value_228, _roots.operands[-1])
                value_230 = value_229 != 2
                if value_230:
                    with _roots.heap.statement_context:
                        value_231 = _Cell("noLink must be a boolean")
                        _roots.operands[-1].append(value_231)
                        value_232 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_231)
                        _roots.operands[-1].append(value_232)
                        _roots.operands[0].append(value_232)
                        return value_232
                else:
                    pass
            with _roots.heap.statement_context:
                value_233 = local_t2p_l12518_5c829ef338_121.get()
                _roots.operands[-1].append(value_233)
                value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                _roots.operands[-1].append(value_234)
                value_235 = _Cell(value_234)
                _roots.operands[-1].append(value_235)
                value_236 = _Cell("Message must be a string")
                _roots.operands[-1].append(value_236)
                value_237 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_235, value_236)
            with _roots.heap.statement_context:
                value_238 = local_t2p_l12514_0bf6ac9d74_86.get()
                _roots.operands[-1].append(value_238)
                value_239 = _storage._copy_37f69ecb266d05(value_238, False)
                _roots.operands[-1].append(value_239)
                value_240 = _Cell(value_239)
                _roots.operands[-1].append(value_240)
                value_241 = _Cell("Detail must be a string")
                _roots.operands[-1].append(value_241)
                value_242 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_240, value_241)
            with _roots.heap.statement_context:
                value_243 = local_t2p_l12511_9ba1f07cc2_61.get()
                _roots.operands[-1].append(value_243)
                value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                _roots.operands[-1].append(value_244)
                value_245 = _Cell(value_244)
                _roots.operands[-1].append(value_245)
                value_246 = _Cell("checkboxLabel must be a string")
                _roots.operands[-1].append(value_246)
                value_247 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_245, value_246)
            with _roots.heap.statement_context:
                value_248 = local_t2p_l12512_704c5c4d85_67.get()
                _roots.operands[-1].append(value_248)
                value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                _roots.operands[-1].append(value_249)
                value_250 = _Cell(value_249)
                _roots.operands[-1].append(value_250)
                value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_250)
                local_t2p_l12527_1d404329b6_251 = value_251
            with _roots.heap.statement_context:
                value_253 = local_t2p_l12527_1d404329b6_251
                value_254 = value_253
                if value_253:
                    value_255 = local_t2p_l12511_9ba1f07cc2_61.get()
                    _roots.operands[-1].append(value_255)
                    value_256 = _storage._copy_37f69ecb266d05(value_255, False)
                    _roots.operands[-1].append(value_256)
                    value_257 = _Cell(value_256)
                    _roots.operands[-1].append(value_257)
                    value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_257)
                    value_259 = _roots.keep(not (value_258))
                    value_254 = value_259
                if value_254:
                    with _roots.heap.statement_context:
                        value_260 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _roots.operands[-1].append(value_261)
                        value_262 = _Cell("checkboxChecked requires that checkboxLabel also be passed")
                        _roots.operands[-1].append(value_262)
                        value_263 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_261, value_262)
                        _roots.operands[-1].append(value_263)
                        value_264 = _Cell(value_263)
                        _roots.operands[-1].append(value_264)
                        value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_264)
                        _roots.operands[-1].append(value_265)
                        _roots.operands[0].append(value_265)
                        return value_265
                else:
                    pass
            with _roots.heap.statement_context:
                value_266 = local_t2p_l12509_281e67e9ff_46.get()
                _roots.operands[-1].append(value_266)
                value_267 = _storage._read_tag_37f69ecb266d05(value_266, _roots.operands[-1])
                value_268 = value_267 == 0
                value_269 = value_268
                if not value_268:
                    value_270 = local_t2p_l12509_281e67e9ff_46.get()
                    _roots.operands[-1].append(value_270)
                    value_271 = _storage._read_tag_37f69ecb266d05(value_270, _roots.operands[-1])
                    value_272 = value_271 == 1
                    value_269 = value_272
                if value_269:
                    with _roots.heap.statement_context:
                        value_273 = local_t2p_l12508_85951263bf_40.get()
                        _roots.operands[-1].append(value_273)
                        value_274 = _storage._copy_37f69ecb266d05(value_273, False)
                        _roots.operands[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _roots.operands[-1].append(value_275)
                        value_276 = local_t2p_l12513_9856f23610_77.get()
                        _roots.operands[-1].append(value_276)
                        value_277 = _storage._copy_37f69ecb266d05(value_276, False)
                        _roots.operands[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _roots.operands[-1].append(value_278)
                        value_279 = fn_t2p_rt_electron_dialog_ts_cancelButton_2_bf7a47e39c(state, value_275, value_278)
                        _roots.operands[-1].append(value_279)
                        local_t2p_l12509_281e67e9ff_46.value = _storage._store_37f69ecb266d05(local_t2p_l12509_281e67e9ff_46.value, value_279)
                else:
                    pass
            with _roots.heap.statement_context:
                value_280 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_280)
                local_t2p_l12528_f4efed463f_280 = _roots.bind(_Cell(value_280))
            with _roots.heap.statement_context:
                value_282 = local_t2p_l12510_182b6e5531_52.get()
                _roots.operands[-1].append(value_282)
                value_283 = _storage._copy_37f69ecb266d05(value_282, False)
                _roots.operands[-1].append(value_283)
                value_284 = _Cell(value_283)
                _roots.operands[-1].append(value_284)
                value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_284)
                if value_285:
                    with _roots.heap.scope_context:
                        try:
                            value_286 = None
                            try:
                                value_288 = local_t2p_l12503_5528146a2d_0.get()
                                if value_288 is None:
                                    raise PortableFault(1, None)
                                value_289 = value_288.get()
                                value_287 = value_289
                            except PortableFault as value_290:
                                value_286 = value_290
                                value_287 = None
                            value_291 = local_t2p_l12503_5528146a2d_0.get()
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291.get()
                            value_293 = (value_292._fields[2].get() if value_292._addressed & (1 << 2) else value_292._fields[2])
                            value_294 = value_293 + 1.0
                            if value_286 is not None:
                                raise value_286
                            value_287._cell(2).value = value_294
                        finally:
                            _roots.heap.poll()
                        try:
                            value_295 = local_t2p_l12503_5528146a2d_0.get()
                            if value_295 is None:
                                raise PortableFault(1, None)
                            value_296 = value_295.get()
                            value_297 = (value_296._fields[2].get() if value_296._addressed & (1 << 2) else value_296._fields[2])
                            local_t2p_l12529_17eb6f1800_297 = value_297
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_299 = local_t2p_l12529_17eb6f1800_297
                            value_300 = _Cell(value_299)
                            _roots.operands[-1].append(value_300)
                            value_301 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_300)
                            _roots.operands[-1].append(value_301)
                            local_t2p_l12528_f4efed463f_280.value = _storage._store_37f69ecb266d05(local_t2p_l12528_f4efed463f_280.value, value_301)
                        with _roots.heap.statement_context:
                            value_302 = local_t2p_l12510_182b6e5531_52.get()
                            _roots.operands[-1].append(value_302)
                            value_303 = _storage._copy_37f69ecb266d05(value_302, False)
                            _roots.operands[-1].append(value_303)
                            value_304 = _Cell(value_303)
                            _roots.operands[-1].append(value_304)
                            value_305 = _Cell("aborted")
                            _roots.operands[-1].append(value_305)
                            value_306 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_304, value_305)
                            _roots.operands[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _roots.operands[-1].append(value_307)
                            value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_307)
                            if value_308:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_309 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_309)
                                        local_t2p_l12530_8ad4c8ee96_309 = _roots.bind(_Cell(value_309))
                                    with _roots.heap.statement_context:
                                        value_311 = local_t2p_l12530_8ad4c8ee96_309.get()
                                        _roots.operands[-1].append(value_311)
                                        value_312 = _storage._copy_37f69ecb266d05(value_311, False)
                                        _roots.operands[-1].append(value_312)
                                        value_313 = _Cell(value_312)
                                        _roots.operands[-1].append(value_313)
                                        value_314 = _Cell("cancelId")
                                        _roots.operands[-1].append(value_314)
                                        value_315 = local_t2p_l12509_281e67e9ff_46.get()
                                        _roots.operands[-1].append(value_315)
                                        value_316 = _storage._copy_37f69ecb266d05(value_315, False)
                                        _roots.operands[-1].append(value_316)
                                        value_317 = _Cell(value_316)
                                        _roots.operands[-1].append(value_317)
                                        value_318 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_313, value_314, value_317)
                                    with _roots.heap.statement_context:
                                        value_319 = local_t2p_l12530_8ad4c8ee96_309.get()
                                        _roots.operands[-1].append(value_319)
                                        value_320 = _storage._copy_37f69ecb266d05(value_319, False)
                                        _roots.operands[-1].append(value_320)
                                        value_321 = _Cell(value_320)
                                        _roots.operands[-1].append(value_321)
                                        value_322 = _Cell("checkboxChecked")
                                        _roots.operands[-1].append(value_322)
                                        value_323 = local_t2p_l12527_1d404329b6_251
                                        value_324 = _Cell(value_323)
                                        _roots.operands[-1].append(value_324)
                                        value_325 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_324)
                                        _roots.operands[-1].append(value_325)
                                        value_326 = _Cell(value_325)
                                        _roots.operands[-1].append(value_326)
                                        value_327 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_321, value_322, value_326)
                                    with _roots.heap.statement_context:
                                        value_328 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseGlobal_20871__073157b4df(state)
                                        _roots.operands[-1].append(value_328)
                                        value_329 = _Cell(value_328)
                                        _roots.operands[-1].append(value_329)
                                        value_330 = _Cell("resolve")
                                        _roots.operands[-1].append(value_330)
                                        def value_331():
                                            nonlocal local_t2p_l12527_1d404329b6_251, local_t2p_l12529_17eb6f1800_297
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_332 = local_t2p_l12530_8ad4c8ee96_309.get()
                                                    value_333 = _storage._copy_37f69ecb266d05(value_332, False)
                                                    value_334 = _Cell(value_333)
                                                    value_335 = _Vector([value_334], 1)
                                                    local_t2p_l12531_d74d7d8118_335 = _roots.bind(_Cell(value_335))
                                                finally:
                                                    _roots.heap.poll()
                                                value_337 = _roots.keep(local_t2p_l12531_d74d7d8118_335)
                                                value_338 = _roots.keep(value_337)
                                            return value_338
                                        value_339 = _roots.keep(value_331())
                                        value_340 = _Cell(value_339)
                                        _roots.operands[-1].append(value_340)
                                        value_341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_329, value_330, value_340)
                                        _roots.operands[-1].append(value_341)
                                        _roots.operands[0].append(value_341)
                                        return value_341
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_342 = _Cell("")
                            _roots.operands[-1].append(value_342)
                            value_343 = _Cell(0.0)
                            _roots.operands[-1].append(value_343)
                            value_344 = _Cell("()=>s._closeMessageBox(_)")
                            _roots.operands[-1].append(value_344)
                            value_345 = _Cell(False)
                            _roots.operands[-1].append(value_345)
                            value_346 = _Cell(True)
                            _roots.operands[-1].append(value_346)
                            value_347 = local_t2p_l12503_5528146a2d_0.get()
                            _roots.operands[-1].append(value_347)
                            value_348 = _Cell(value_347)
                            _roots.operands[-1].append(value_348)
                            value_349 = local_t2p_l12529_17eb6f1800_297
                            value_350 = _Cell(value_349)
                            _roots.operands[-1].append(value_350)
                            def value_351(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_352 = capture0.get()
                                    value_353 = _Cell(value_352)
                                    value_354 = capture1.get()
                                    value_355 = _Cell(value_354)
                                    return value_351(value_353, value_355)
                                return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1), (state, capture0, capture1,))
                            value_356 = _roots.keep(value_351(value_348, value_350))
                            value_357 = _Cell(value_356)
                            _roots.operands[-1].append(value_357)
                            value_358 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_342, value_343, value_344, value_345, value_346, value_357)
                            _roots.operands[-1].append(value_358)
                            local_t2p_l12532_3b67b1cd10_358 = _roots.bind(_Cell(value_358))
                        with _roots.heap.statement_context:
                            value_360 = local_t2p_l12510_182b6e5531_52.get()
                            _roots.operands[-1].append(value_360)
                            value_361 = _storage._copy_37f69ecb266d05(value_360, False)
                            _roots.operands[-1].append(value_361)
                            value_362 = _Cell(value_361)
                            _roots.operands[-1].append(value_362)
                            value_363 = _Cell("addEventListener")
                            _roots.operands[-1].append(value_363)
                            value_364 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_362, value_363)
                            _roots.operands[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _roots.operands[-1].append(value_365)
                            value_366 = local_t2p_l12510_182b6e5531_52.get()
                            _roots.operands[-1].append(value_366)
                            value_367 = _storage._copy_37f69ecb266d05(value_366, False)
                            _roots.operands[-1].append(value_367)
                            value_368 = _Cell(value_367)
                            _roots.operands[-1].append(value_368)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_369 = _Cell("abort")
                                    _roots.operands[-1].append(value_369)
                                    value_370 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_369)
                                    _roots.operands[-1].append(value_370)
                                    value_371 = _Cell(value_370)
                                    _roots.operands[-1].append(value_371)
                                    value_372 = local_t2p_l12532_3b67b1cd10_358.get()
                                    _roots.operands[-1].append(value_372)
                                    value_373 = _storage._copy_37f69ecb266d05(value_372, False)
                                    _roots.operands[-1].append(value_373)
                                    value_374 = _Cell(value_373)
                                    _roots.operands[-1].append(value_374)
                                    value_375 = _roots.keep(_Vector([value_371, value_374], 2))
                                    local_t2p_l12533_c81e46b16c_375 = _roots.bind(_Cell(value_375))
                                value_377 = _roots.keep(local_t2p_l12533_c81e46b16c_375)
                                value_378 = _roots.keep(value_377)
                            value_379 = _Cell(value_378)
                            _roots.operands[-1].append(value_379)
                            value_380 = _Cell("a.addEventListener")
                            _roots.operands[-1].append(value_380)
                            value_381 = _Cell(True)
                            _roots.operands[-1].append(value_381)
                            value_382 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_365, value_368, value_379, value_380, value_381)
                            _roots.operands[-1].append(value_382)
                else:
                    pass
            with _roots.heap.statement_context:
                value_383 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_383)
                local_t2p_l12534_0dfeb0549e_383 = _roots.bind(_Cell(value_383))
            with _roots.heap.statement_context:
                value_385 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_385)
                value_386 = _storage._copy_37f69ecb266d05(value_385, False)
                _roots.operands[-1].append(value_386)
                value_387 = _Cell(value_386)
                _roots.operands[-1].append(value_387)
                value_388 = _Cell("window")
                _roots.operands[-1].append(value_388)
                value_389 = local_t2p_l12505_ab9dc140bf_2.get()
                _roots.operands[-1].append(value_389)
                value_390 = _storage._copy_37f69ecb266d05(value_389, False)
                _roots.operands[-1].append(value_390)
                value_391 = _Cell(value_390)
                _roots.operands[-1].append(value_391)
                value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_387, value_388, value_391)
            with _roots.heap.statement_context:
                value_393 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_393)
                value_394 = _storage._copy_37f69ecb266d05(value_393, False)
                _roots.operands[-1].append(value_394)
                value_395 = _Cell(value_394)
                _roots.operands[-1].append(value_395)
                value_396 = _Cell("messageBoxType")
                _roots.operands[-1].append(value_396)
                value_397 = local_t2p_l12525_b4e7658aef_175.get()
                _roots.operands[-1].append(value_397)
                value_398 = _storage._copy_37f69ecb266d05(value_397, False)
                _roots.operands[-1].append(value_398)
                value_399 = _Cell(value_398)
                _roots.operands[-1].append(value_399)
                value_400 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_395, value_396, value_399)
            with _roots.heap.statement_context:
                value_401 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_401)
                value_402 = _storage._copy_37f69ecb266d05(value_401, False)
                _roots.operands[-1].append(value_402)
                value_403 = _Cell(value_402)
                _roots.operands[-1].append(value_403)
                value_404 = _Cell("buttons")
                _roots.operands[-1].append(value_404)
                value_405 = local_t2p_l12508_85951263bf_40.get()
                _roots.operands[-1].append(value_405)
                value_406 = _storage._copy_37f69ecb266d05(value_405, False)
                _roots.operands[-1].append(value_406)
                value_407 = _Cell(value_406)
                _roots.operands[-1].append(value_407)
                value_408 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_403, value_404, value_407)
            with _roots.heap.statement_context:
                value_409 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_409)
                value_410 = _storage._copy_37f69ecb266d05(value_409, False)
                _roots.operands[-1].append(value_410)
                value_411 = _Cell(value_410)
                _roots.operands[-1].append(value_411)
                value_412 = _Cell("id")
                _roots.operands[-1].append(value_412)
                value_413 = local_t2p_l12528_f4efed463f_280.get()
                _roots.operands[-1].append(value_413)
                value_414 = _storage._copy_37f69ecb266d05(value_413, False)
                _roots.operands[-1].append(value_414)
                value_415 = _Cell(value_414)
                _roots.operands[-1].append(value_415)
                value_416 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_411, value_412, value_415)
            with _roots.heap.statement_context:
                value_417 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_417)
                value_418 = _storage._copy_37f69ecb266d05(value_417, False)
                _roots.operands[-1].append(value_418)
                value_419 = _Cell(value_418)
                _roots.operands[-1].append(value_419)
                value_420 = _Cell("defaultId")
                _roots.operands[-1].append(value_420)
                value_421 = local_t2p_l12513_9856f23610_77.get()
                _roots.operands[-1].append(value_421)
                value_422 = _storage._copy_37f69ecb266d05(value_421, False)
                _roots.operands[-1].append(value_422)
                value_423 = _Cell(value_422)
                _roots.operands[-1].append(value_423)
                value_424 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_419, value_420, value_423)
            with _roots.heap.statement_context:
                value_425 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_425)
                value_426 = _storage._copy_37f69ecb266d05(value_425, False)
                _roots.operands[-1].append(value_426)
                value_427 = _Cell(value_426)
                _roots.operands[-1].append(value_427)
                value_428 = _Cell("cancelId")
                _roots.operands[-1].append(value_428)
                value_429 = local_t2p_l12509_281e67e9ff_46.get()
                _roots.operands[-1].append(value_429)
                value_430 = _storage._copy_37f69ecb266d05(value_429, False)
                _roots.operands[-1].append(value_430)
                value_431 = _Cell(value_430)
                _roots.operands[-1].append(value_431)
                value_432 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_427, value_428, value_431)
            with _roots.heap.statement_context:
                value_433 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_433)
                value_434 = _storage._copy_37f69ecb266d05(value_433, False)
                _roots.operands[-1].append(value_434)
                value_435 = _Cell(value_434)
                _roots.operands[-1].append(value_435)
                value_436 = _Cell("noLink")
                _roots.operands[-1].append(value_436)
                value_437 = local_t2p_l12517_0b49a55b83_112.get()
                _roots.operands[-1].append(value_437)
                value_438 = _storage._copy_37f69ecb266d05(value_437, False)
                _roots.operands[-1].append(value_438)
                value_439 = _Cell(value_438)
                _roots.operands[-1].append(value_439)
                value_440 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_435, value_436, value_439)
            with _roots.heap.statement_context:
                value_441 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_441)
                value_442 = _storage._copy_37f69ecb266d05(value_441, False)
                _roots.operands[-1].append(value_442)
                value_443 = _Cell(value_442)
                _roots.operands[-1].append(value_443)
                value_444 = _Cell("title")
                _roots.operands[-1].append(value_444)
                value_445 = local_t2p_l12519_724e4ea676_130.get()
                _roots.operands[-1].append(value_445)
                value_446 = _storage._copy_37f69ecb266d05(value_445, False)
                _roots.operands[-1].append(value_446)
                value_447 = _Cell(value_446)
                _roots.operands[-1].append(value_447)
                value_448 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_443, value_444, value_447)
            with _roots.heap.statement_context:
                value_449 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_449)
                value_450 = _storage._copy_37f69ecb266d05(value_449, False)
                _roots.operands[-1].append(value_450)
                value_451 = _Cell(value_450)
                _roots.operands[-1].append(value_451)
                value_452 = _Cell("message")
                _roots.operands[-1].append(value_452)
                value_453 = local_t2p_l12518_5c829ef338_121.get()
                _roots.operands[-1].append(value_453)
                value_454 = _storage._copy_37f69ecb266d05(value_453, False)
                _roots.operands[-1].append(value_454)
                value_455 = _Cell(value_454)
                _roots.operands[-1].append(value_455)
                value_456 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_451, value_452, value_455)
            with _roots.heap.statement_context:
                value_457 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_457)
                value_458 = _storage._copy_37f69ecb266d05(value_457, False)
                _roots.operands[-1].append(value_458)
                value_459 = _Cell(value_458)
                _roots.operands[-1].append(value_459)
                value_460 = _Cell("detail")
                _roots.operands[-1].append(value_460)
                value_461 = local_t2p_l12514_0bf6ac9d74_86.get()
                _roots.operands[-1].append(value_461)
                value_462 = _storage._copy_37f69ecb266d05(value_461, False)
                _roots.operands[-1].append(value_462)
                value_463 = _Cell(value_462)
                _roots.operands[-1].append(value_463)
                value_464 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_459, value_460, value_463)
            with _roots.heap.statement_context:
                value_465 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_465)
                value_466 = _storage._copy_37f69ecb266d05(value_465, False)
                _roots.operands[-1].append(value_466)
                value_467 = _Cell(value_466)
                _roots.operands[-1].append(value_467)
                value_468 = _Cell("checkboxLabel")
                _roots.operands[-1].append(value_468)
                value_469 = local_t2p_l12511_9ba1f07cc2_61.get()
                _roots.operands[-1].append(value_469)
                value_470 = _storage._copy_37f69ecb266d05(value_469, False)
                _roots.operands[-1].append(value_470)
                value_471 = _Cell(value_470)
                _roots.operands[-1].append(value_471)
                value_472 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_467, value_468, value_471)
            with _roots.heap.statement_context:
                value_473 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_473)
                value_474 = _storage._copy_37f69ecb266d05(value_473, False)
                _roots.operands[-1].append(value_474)
                value_475 = _Cell(value_474)
                _roots.operands[-1].append(value_475)
                value_476 = _Cell("checkboxChecked")
                _roots.operands[-1].append(value_476)
                value_477 = local_t2p_l12527_1d404329b6_251
                value_478 = _Cell(value_477)
                _roots.operands[-1].append(value_478)
                value_479 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_478)
                _roots.operands[-1].append(value_479)
                value_480 = _Cell(value_479)
                _roots.operands[-1].append(value_480)
                value_481 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_475, value_476, value_480)
            with _roots.heap.statement_context:
                value_482 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_482)
                value_483 = _storage._copy_37f69ecb266d05(value_482, False)
                _roots.operands[-1].append(value_483)
                value_484 = _Cell(value_483)
                _roots.operands[-1].append(value_484)
                value_485 = _Cell("icon")
                _roots.operands[-1].append(value_485)
                value_486 = local_t2p_l12515_a5f3606f24_94.get()
                _roots.operands[-1].append(value_486)
                value_487 = _storage._copy_37f69ecb266d05(value_486, False)
                _roots.operands[-1].append(value_487)
                value_488 = _Cell(value_487)
                _roots.operands[-1].append(value_488)
                value_489 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_484, value_485, value_488)
            with _roots.heap.statement_context:
                value_490 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_490)
                value_491 = _storage._copy_37f69ecb266d05(value_490, False)
                _roots.operands[-1].append(value_491)
                value_492 = _Cell(value_491)
                _roots.operands[-1].append(value_492)
                value_493 = _Cell("textWidth")
                _roots.operands[-1].append(value_493)
                value_494 = local_t2p_l12516_d1930e1970_103.get()
                _roots.operands[-1].append(value_494)
                value_495 = _storage._copy_37f69ecb266d05(value_494, False)
                _roots.operands[-1].append(value_495)
                value_496 = _Cell(value_495)
                _roots.operands[-1].append(value_496)
                value_497 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_492, value_493, value_496)
            with _roots.heap.statement_context:
                value_498 = local_t2p_l12503_5528146a2d_0.get()
                _roots.operands[-1].append(value_498)
                if value_498 is None:
                    raise PortableFault(1, None)
                value_499 = value_498.get()
                _roots.operands[-1].append(value_499)
                value_500 = (value_499._fields[1].get() if value_499._addressed & (1 << 1) else value_499._fields[1])
                _roots.operands[-1].append(value_500)
                if value_500 is None:
                    raise PortableFault(1, None)
                value_501 = value_500.get()
                _roots.operands[-1].append(value_501)
                value_502 = (value_501._fields[2].get() if value_501._addressed & (1 << 2) else value_501._fields[2])
                _roots.operands[-1].append(value_502)
                value_503 = local_t2p_l12504_623c5a276a_1.get()
                value_504 = local_t2p_l12534_0dfeb0549e_383.get()
                _roots.operands[-1].append(value_504)
                value_505 = _storage._copy_37f69ecb266d05(value_504, False)
                _roots.operands[-1].append(value_505)
                if value_502 is None:
                    raise PortableFault(1, None)
                value_506 = value_502.invoke(value_503, value_505)
                _roots.operands[-1].append(value_506)
                _roots.operands[0].append(value_506)
                return value_506
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = False
def fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, local_t2p_l12535_c4ac7fb408_0, local_t2p_l12536_62f2e287e7_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3"
    global _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3, unit_232313f05355, unit_51fda80c043a, unit_58f9b655bc45, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3 = True
    with state._heap.frame(state, (local_t2p_l12535_c4ac7fb408_0, local_t2p_l12536_62f2e287e7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12536_62f2e287e7_1.get()
                if value_3:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = [_Cell(item) for item in ("createDirectory", "showHiddenFiles", "treatPackageAsDirectory", "showOverwriteConfirmation", "dontAddToRecent",)]
                            value_6 = _Vector(value_5, 5)
                            local_t2p_l12537_40b57b1d76_6 = _roots.bind(_Cell(value_6))
                        finally:
                            _roots.heap.poll()
                        value_8 = _roots.keep(local_t2p_l12537_40b57b1d76_6)
                        value_9 = _roots.keep(value_8)
                    value_4 = value_9
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_10 = [_Cell(item) for item in ("openFile", "openDirectory", "multiSelections", "createDirectory", "showHiddenFiles", "promptToCreate", "noResolveAliases", "treatPackageAsDirectory", "dontAddToRecent",)]
                            value_11 = _Vector(value_10, 9)
                            local_t2p_l12538_925df8f5b3_11 = _roots.bind(_Cell(value_11))
                        finally:
                            _roots.heap.poll()
                        value_13 = _roots.keep(local_t2p_l12538_925df8f5b3_11)
                        value_14 = _roots.keep(value_13)
                    value_4 = value_14
                local_t2p_l12539_28783aeccf_14 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_16)
                local_t2p_l12540_6de205db41_16 = _roots.bind(_Cell(value_16))
            try:
                local_t2p_l12541_1f6f5559ff_17 = 1.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12542_898167c4a1_18 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l12542_898167c4a1_18
                            value_21 = local_t2p_l12539_28783aeccf_14.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            _roots.heap.poll()
                        if not value_27:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l12540_6de205db41_16.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l12539_28783aeccf_14.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l12542_898167c4a1_18
                                value_34 = _roots.keep(value_33)
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l12541_1f6f5559ff_17
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_30, value_37, value_41)
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l12540_6de205db41_16.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                with _roots.heap.scope_context:
                                    try:
                                        value_46 = local_t2p_l12541_1f6f5559ff_17
                                        local_t2p_l12543_9f6edb0353_46 = value_46
                                    finally:
                                        _roots.heap.poll()
                                    value_48 = local_t2p_l12543_9f6edb0353_46
                                    value_49 = value_48 == 0.0
                                    if value_49:
                                        value_50 = "0"
                                    else:
                                        value_51 = local_t2p_l12543_9f6edb0353_46
                                        value_52 = _roots.keep(_t2p_float_text(value_51, 64, "Decimal"))
                                        value_50 = value_52
                                    value_53 = _roots.keep(value_50)
                                value_54 = "" + value_53
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l12539_28783aeccf_14.get()
                                _roots.operands[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = local_t2p_l12542_898167c4a1_18
                                value_59 = _roots.keep(value_58)
                                if math.isnan(value_59):
                                    value_59 = 0
                                elif math.isinf(value_59):
                                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                else:
                                    value_59 = int(value_59)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                if value_60 < 0 or value_60 >= len(value_57.cells):
                                    raise PortableFault(1, None)
                                value_61 = value_57.cells[value_60].get()
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_45, value_55, value_64)
                            try:
                                value_66 = local_t2p_l12541_1f6f5559ff_17
                                value_67 = value_66 * 2.0
                                local_t2p_l12541_1f6f5559ff_17 = value_67
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_68 = local_t2p_l12542_898167c4a1_18
                                value_69 = value_68 + 1.0
                                local_t2p_l12542_898167c4a1_18 = value_69
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_70 = _Cell(0.0)
                _roots.operands[-1].append(value_70)
                value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_70)
                _roots.operands[-1].append(value_71)
                local_t2p_l12544_91cc5f8aa9_71 = _roots.bind(_Cell(value_71))
            with _roots.heap.statement_context:
                value_73 = local_t2p_l12535_c4ac7fb408_0.get()
                _roots.operands[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_75)
                _roots.operands[-1].append(value_76)
                local_t2p_l12545_bca84e6431_76 = _roots.bind(_Cell(value_76))
            with _roots.heap.statement_context:
                value_78 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_80 = local_t2p_l12545_bca84e6431_76.get()
                            _roots.operands[-1].append(value_80)
                            value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell(0.0)
                            _roots.operands[-1].append(value_83)
                            value_84 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_82, value_83)
                            local_t2p_l12546_b2161f6235_84 = value_84
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_86 = local_t2p_l12546_b2161f6235_84
                                    value_87 = value_86 >= 0.0
                                    value_88 = value_87
                                finally:
                                    _roots.heap.poll()
                                if not value_88:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l12545_bca84e6431_76.get()
                                            _roots.operands[-1].append(value_89)
                                            value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                                            _roots.operands[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _roots.operands[-1].append(value_91)
                                            value_92 = local_t2p_l12546_b2161f6235_84
                                            value_93 = _Cell(value_92)
                                            _roots.operands[-1].append(value_93)
                                            value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_91, value_93)
                                            _roots.operands[-1].append(value_94)
                                            local_t2p_l12547_98d3386f4c_94 = _roots.bind(_Cell(value_94))
                                        with _roots.heap.statement_context:
                                            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                                            _roots.operands[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _roots.operands[-1].append(value_97)
                                            value_98 = _Cell("hasOwn")
                                            _roots.operands[-1].append(value_98)
                                            def value_99():
                                                nonlocal local_t2p_l12541_1f6f5559ff_17, local_t2p_l12546_b2161f6235_84
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_100 = local_t2p_l12540_6de205db41_16.get()
                                                        value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                                        value_102 = _Cell(value_101)
                                                        value_103 = local_t2p_l12547_98d3386f4c_94.get()
                                                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                                        value_105 = _Cell(value_104)
                                                        value_106 = _Vector([value_102, value_105], 2)
                                                        local_t2p_l12548_7492b07c71_106 = _roots.bind(_Cell(value_106))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_108 = _roots.keep(local_t2p_l12548_7492b07c71_106)
                                                    value_109 = _roots.keep(value_108)
                                                return value_109
                                            value_110 = _roots.keep(value_99())
                                            value_111 = _Cell(value_110)
                                            _roots.operands[-1].append(value_111)
                                            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_97, value_98, value_111)
                                            _roots.operands[-1].append(value_112)
                                            value_113 = _Cell(value_112)
                                            _roots.operands[-1].append(value_113)
                                            value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_113)
                                            if value_114:
                                                def value_115():
                                                    nonlocal local_t2p_l12541_1f6f5559ff_17, local_t2p_l12546_b2161f6235_84
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l12544_91cc5f8aa9_71.get()
                                                        _roots.operands[-1].append(value_116)
                                                        value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                                                        _roots.operands[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _roots.operands[-1].append(value_118)
                                                        value_119 = local_t2p_l12540_6de205db41_16.get()
                                                        _roots.operands[-1].append(value_119)
                                                        value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                                        _roots.operands[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _roots.operands[-1].append(value_121)
                                                        value_122 = local_t2p_l12547_98d3386f4c_94.get()
                                                        _roots.operands[-1].append(value_122)
                                                        value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                                                        _roots.operands[-1].append(value_123)
                                                        value_124 = _Cell(value_123)
                                                        _roots.operands[-1].append(value_124)
                                                        value_125 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_121, value_124)
                                                        _roots.operands[-1].append(value_125)
                                                        value_126 = _Cell(value_125)
                                                        _roots.operands[-1].append(value_126)
                                                        value_127 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1004____c3eba3d4f6(state, value_118, value_126)
                                                        _roots.operands[-1].append(value_127)
                                                        local_t2p_l12544_91cc5f8aa9_71.value = _storage._store_37f69ecb266d05(local_t2p_l12544_91cc5f8aa9_71.value, value_127)
                                                value_115()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_128 = local_t2p_l12545_bca84e6431_76.get()
                                            _roots.operands[-1].append(value_128)
                                            value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                                            _roots.operands[-1].append(value_129)
                                            value_130 = _Cell(value_129)
                                            _roots.operands[-1].append(value_130)
                                            value_131 = local_t2p_l12546_b2161f6235_84
                                            value_132 = value_131 + 1.0
                                            value_133 = _Cell(value_132)
                                            _roots.operands[-1].append(value_133)
                                            value_134 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_130, value_133)
                                            local_t2p_l12546_b2161f6235_84 = value_134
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
                    except _Thrown as value_79:
                        if value_79.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12549_7499c9bc77_134 = _roots.bind(_Cell(value_79.value))
                                with _roots.heap.statement_context:
                                    value_136 = local_t2p_l12545_bca84e6431_76.get()
                                    _roots.operands[-1].append(value_136)
                                    value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                                    _roots.operands[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _roots.operands[-1].append(value_138)
                                    value_139 = local_t2p_l12549_7499c9bc77_134.get()
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                    _roots.operands[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _roots.operands[-1].append(value_141)
                                    value_142 = fn_t2p_rt_electron_dialog_ts_closeThrown_16_306ca01022(state, value_138, value_141)
                                    _roots.operands[-1].append(value_142)
                                    raise _Return(value_142)
                        else:
                            raise
                except BaseException as value_79:
                    value_78 = value_79
                if not isinstance(value_78, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_78):
                            pass
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
            with _roots.heap.statement_context:
                value_143 = local_t2p_l12544_91cc5f8aa9_71.get()
                _roots.operands[-1].append(value_143)
                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                _roots.operands[-1].append(value_144)
                raise _Return(value_144)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = False
def fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, local_t2p_l12550_ea62ea75c6_0, local_t2p_l12551_3b64d4971a_1, local_t2p_l12552_94ef5ed55b_2, local_t2p_l12553_055e27bf0f_3, local_t2p_l12554_0680136217_4):
    "Generated function: fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468"
    global _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468 = True
    with state._heap.frame(state, (local_t2p_l12550_ea62ea75c6_0, local_t2p_l12551_3b64d4971a_1, local_t2p_l12552_94ef5ed55b_2, local_t2p_l12553_055e27bf0f_3, local_t2p_l12554_0680136217_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._read_tag_37f69ecb266d05(value_6, _roots.operands[-1])
                value_8 = value_7 == 0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l12553_055e27bf0f_3.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    with _roots.heap.statement_context:
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l12553_055e27bf0f_3.value = _storage._store_37f69ecb266d05(local_t2p_l12553_055e27bf0f_3.value, value_13)
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l12553_055e27bf0f_3.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("title")
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l12554_0680136217_4.get()
                        if value_18:
                            value_19 = "Save"
                        else:
                            value_19 = "Open"
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_16, value_17, value_22)
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l12554_0680136217_4.get()
                        value_25 = _roots.keep(not (value_24))
                        if value_25:
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l12553_055e27bf0f_3.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell("properties")
                                _roots.operands[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_30 = _Cell("openFile")
                                        _roots.operands[-1].append(value_30)
                                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_30)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = _roots.keep(_Vector([value_32], 1))
                                        local_t2p_l12555_9f96360108_33 = _roots.bind(_Cell(value_33))
                                    value_35 = _roots.keep(local_t2p_l12555_9f96360108_33)
                                    value_36 = _roots.keep(value_35)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_28, value_29, value_39)
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("buttonLabel")
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("")
                _roots.operands[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_43, value_44, value_47)
                _roots.operands[-1].append(value_48)
                local_t2p_l12556_a8b16386ad_48 = _roots.bind(_Cell(value_48))
            with _roots.heap.statement_context:
                value_50 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_50)
                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell("defaultPath")
                _roots.operands[-1].append(value_53)
                value_54 = _Cell("")
                _roots.operands[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_54)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_52, value_53, value_56)
                _roots.operands[-1].append(value_57)
                local_t2p_l12557_9975e89850_57 = _roots.bind(_Cell(value_57))
            with _roots.heap.statement_context:
                value_59 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell("filters")
                _roots.operands[-1].append(value_62)
                with _roots.heap.scope_context:
                    try:
                        value_63 = _Vector([], 0)
                        local_t2p_l12558_d5db554d2a_63 = _roots.bind(_Cell(value_63))
                    finally:
                        _roots.heap.poll()
                    value_65 = _roots.keep(local_t2p_l12558_d5db554d2a_63)
                    value_66 = _roots.keep(value_65)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_61, value_62, value_69)
                _roots.operands[-1].append(value_70)
                local_t2p_l12559_71de8177a0_70 = _roots.bind(_Cell(value_70))
            with _roots.heap.statement_context:
                value_72 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_72)
                value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell("properties")
                _roots.operands[-1].append(value_75)
                value_76 = local_t2p_l12554_0680136217_4.get()
                if value_76:
                    with _roots.heap.scope_context:
                        try:
                            value_78 = _Vector([], 0)
                            local_t2p_l12560_4db683f298_78 = _roots.bind(_Cell(value_78))
                        finally:
                            _roots.heap.poll()
                        value_80 = _roots.keep(local_t2p_l12560_4db683f298_78)
                        value_81 = _roots.keep(value_80)
                    value_82 = _Cell(value_81)
                    _roots.operands[-1].append(value_82)
                    value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_82)
                    _roots.operands[-1].append(value_83)
                    value_77 = value_83
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_84 = _Cell("openFile")
                            _roots.operands[-1].append(value_84)
                            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_86], 1))
                            local_t2p_l12561_2eef486796_87 = _roots.bind(_Cell(value_87))
                        value_89 = _roots.keep(local_t2p_l12561_2eef486796_87)
                        value_90 = _roots.keep(value_89)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_91)
                    _roots.operands[-1].append(value_92)
                    value_77 = value_92
                value_93 = _Cell(value_77)
                _roots.operands[-1].append(value_93)
                value_94 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_74, value_75, value_93)
                _roots.operands[-1].append(value_94)
                local_t2p_l12562_c9224116c5_94 = _roots.bind(_Cell(value_94))
            with _roots.heap.statement_context:
                value_96 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_96)
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("title")
                _roots.operands[-1].append(value_99)
                value_100 = _Cell("")
                _roots.operands[-1].append(value_100)
                value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_100)
                _roots.operands[-1].append(value_101)
                value_102 = _Cell(value_101)
                _roots.operands[-1].append(value_102)
                value_103 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_98, value_99, value_102)
                _roots.operands[-1].append(value_103)
                local_t2p_l12563_4121e4cd25_103 = _roots.bind(_Cell(value_103))
            with _roots.heap.statement_context:
                value_105 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_105)
                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = _Cell("message")
                _roots.operands[-1].append(value_108)
                value_109 = _Cell("")
                _roots.operands[-1].append(value_109)
                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_109)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_107, value_108, value_111)
                _roots.operands[-1].append(value_112)
                local_t2p_l12564_539e83021f_112 = _roots.bind(_Cell(value_112))
            with _roots.heap.statement_context:
                value_114 = local_t2p_l12553_055e27bf0f_3.get()
                _roots.operands[-1].append(value_114)
                value_115 = _storage._copy_37f69ecb266d05(value_114, False)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(value_115)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell("securityScopedBookmarks")
                _roots.operands[-1].append(value_117)
                value_118 = _Cell(False)
                _roots.operands[-1].append(value_118)
                value_119 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_118)
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_116, value_117, value_120)
                _roots.operands[-1].append(value_121)
                local_t2p_l12565_a80190c113_121 = _roots.bind(_Cell(value_121))
            with _roots.heap.statement_context:
                value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_123)
                local_t2p_l12566_9356d21156_123 = _roots.bind(_Cell(value_123))
            with _roots.heap.statement_context:
                value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_125)
                local_t2p_l12567_f0d88f743c_125 = _roots.bind(_Cell(value_125))
            with _roots.heap.statement_context:
                value_127 = local_t2p_l12554_0680136217_4.get()
                if value_127:
                    with _roots.heap.statement_context:
                        value_128 = local_t2p_l12553_055e27bf0f_3.get()
                        _roots.operands[-1].append(value_128)
                        value_129 = _storage._copy_37f69ecb266d05(value_128, False)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        value_131 = _Cell("nameFieldLabel")
                        _roots.operands[-1].append(value_131)
                        value_132 = _Cell("")
                        _roots.operands[-1].append(value_132)
                        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_132)
                        _roots.operands[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _roots.operands[-1].append(value_134)
                        value_135 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_130, value_131, value_134)
                        _roots.operands[-1].append(value_135)
                        local_t2p_l12566_9356d21156_123.value = _storage._store_37f69ecb266d05(local_t2p_l12566_9356d21156_123.value, value_135)
                    with _roots.heap.statement_context:
                        value_136 = local_t2p_l12553_055e27bf0f_3.get()
                        _roots.operands[-1].append(value_136)
                        value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                        _roots.operands[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _roots.operands[-1].append(value_138)
                        value_139 = _Cell("showsTagField")
                        _roots.operands[-1].append(value_139)
                        value_140 = _Cell(True)
                        _roots.operands[-1].append(value_140)
                        value_141 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_140)
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _roots.operands[-1].append(value_142)
                        value_143 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_138, value_139, value_142)
                        _roots.operands[-1].append(value_143)
                        local_t2p_l12567_f0d88f743c_125.value = _storage._store_37f69ecb266d05(local_t2p_l12567_f0d88f743c_125.value, value_143)
                else:
                    with _roots.heap.statement_context:
                        value_144 = local_t2p_l12562_c9224116c5_94.get()
                        _roots.operands[-1].append(value_144)
                        value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                        _roots.operands[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _roots.operands[-1].append(value_146)
                        value_147 = fn_t2p_rt_electron_dialog_ts_array_1584____c0fd028f5f(state, value_146)
                        value_148 = _roots.keep(not (value_147))
                        if value_148:
                            with _roots.heap.statement_context:
                                value_149 = _Cell("Properties must be an array")
                                _roots.operands[-1].append(value_149)
                                value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_149)
                                _roots.operands[-1].append(value_150)
                                _roots.operands[0].append(value_150)
                                return value_150
                        else:
                            pass
            with _roots.heap.statement_context:
                value_151 = local_t2p_l12563_4121e4cd25_103.get()
                _roots.operands[-1].append(value_151)
                value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                _roots.operands[-1].append(value_152)
                value_153 = _Cell(value_152)
                _roots.operands[-1].append(value_153)
                value_154 = _Cell("Title must be a string")
                _roots.operands[-1].append(value_154)
                value_155 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_153, value_154)
            with _roots.heap.statement_context:
                value_156 = local_t2p_l12556_a8b16386ad_48.get()
                _roots.operands[-1].append(value_156)
                value_157 = _storage._copy_37f69ecb266d05(value_156, False)
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                value_159 = _Cell("Button label must be a string")
                _roots.operands[-1].append(value_159)
                value_160 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_158, value_159)
            with _roots.heap.statement_context:
                value_161 = local_t2p_l12557_9975e89850_57.get()
                _roots.operands[-1].append(value_161)
                value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell("Default path must be a string")
                _roots.operands[-1].append(value_164)
                value_165 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_163, value_164)
            with _roots.heap.statement_context:
                value_166 = local_t2p_l12564_539e83021f_112.get()
                _roots.operands[-1].append(value_166)
                value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell("Message must be a string")
                _roots.operands[-1].append(value_169)
                value_170 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_168, value_169)
            with _roots.heap.statement_context:
                value_171 = local_t2p_l12554_0680136217_4.get()
                if value_171:
                    with _roots.heap.statement_context:
                        value_172 = local_t2p_l12566_9356d21156_123.get()
                        _roots.operands[-1].append(value_172)
                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                        _roots.operands[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _roots.operands[-1].append(value_174)
                        value_175 = _Cell("Name field label must be a string")
                        _roots.operands[-1].append(value_175)
                        value_176 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_174, value_175)
                else:
                    pass
            with _roots.heap.statement_context:
                value_177 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_177)
                local_t2p_l12568_1ada2cc412_177 = _roots.bind(_Cell(value_177))
            with _roots.heap.statement_context:
                value_179 = local_t2p_l12554_0680136217_4.get()
                value_180 = _roots.keep(not (value_179))
                if value_180:
                    with _roots.heap.statement_context:
                        value_181 = local_t2p_l12568_1ada2cc412_177.get()
                        _roots.operands[-1].append(value_181)
                        value_182 = _storage._copy_37f69ecb266d05(value_181, False)
                        _roots.operands[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _roots.operands[-1].append(value_183)
                        value_184 = _Cell("title")
                        _roots.operands[-1].append(value_184)
                        value_185 = local_t2p_l12563_4121e4cd25_103.get()
                        _roots.operands[-1].append(value_185)
                        value_186 = _storage._copy_37f69ecb266d05(value_185, False)
                        _roots.operands[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _roots.operands[-1].append(value_187)
                        value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_183, value_184, value_187)
                else:
                    pass
            with _roots.heap.statement_context:
                value_189 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_189)
                value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                _roots.operands[-1].append(value_190)
                value_191 = _Cell(value_190)
                _roots.operands[-1].append(value_191)
                value_192 = _Cell("buttonLabel")
                _roots.operands[-1].append(value_192)
                value_193 = local_t2p_l12556_a8b16386ad_48.get()
                _roots.operands[-1].append(value_193)
                value_194 = _storage._copy_37f69ecb266d05(value_193, False)
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_191, value_192, value_195)
            with _roots.heap.statement_context:
                value_197 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_197)
                value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                _roots.operands[-1].append(value_198)
                value_199 = _Cell(value_198)
                _roots.operands[-1].append(value_199)
                value_200 = _Cell("defaultPath")
                _roots.operands[-1].append(value_200)
                value_201 = local_t2p_l12557_9975e89850_57.get()
                _roots.operands[-1].append(value_201)
                value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                _roots.operands[-1].append(value_202)
                value_203 = _Cell(value_202)
                _roots.operands[-1].append(value_203)
                value_204 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_199, value_200, value_203)
            with _roots.heap.statement_context:
                value_205 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_205)
                value_206 = _storage._copy_37f69ecb266d05(value_205, False)
                _roots.operands[-1].append(value_206)
                value_207 = _Cell(value_206)
                _roots.operands[-1].append(value_207)
                value_208 = _Cell("filters")
                _roots.operands[-1].append(value_208)
                value_209 = local_t2p_l12559_71de8177a0_70.get()
                _roots.operands[-1].append(value_209)
                value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                _roots.operands[-1].append(value_210)
                value_211 = _Cell(value_210)
                _roots.operands[-1].append(value_211)
                value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_207, value_208, value_211)
            with _roots.heap.statement_context:
                value_213 = local_t2p_l12554_0680136217_4.get()
                if value_213:
                    with _roots.heap.statement_context:
                        value_214 = local_t2p_l12568_1ada2cc412_177.get()
                        _roots.operands[-1].append(value_214)
                        value_215 = _storage._copy_37f69ecb266d05(value_214, False)
                        _roots.operands[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _roots.operands[-1].append(value_216)
                        value_217 = _Cell("title")
                        _roots.operands[-1].append(value_217)
                        value_218 = local_t2p_l12563_4121e4cd25_103.get()
                        _roots.operands[-1].append(value_218)
                        value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                        _roots.operands[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        value_221 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_216, value_217, value_220)
                else:
                    pass
            with _roots.heap.statement_context:
                value_222 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_222)
                value_223 = _storage._copy_37f69ecb266d05(value_222, False)
                _roots.operands[-1].append(value_223)
                value_224 = _Cell(value_223)
                _roots.operands[-1].append(value_224)
                value_225 = _Cell("message")
                _roots.operands[-1].append(value_225)
                value_226 = local_t2p_l12564_539e83021f_112.get()
                _roots.operands[-1].append(value_226)
                value_227 = _storage._copy_37f69ecb266d05(value_226, False)
                _roots.operands[-1].append(value_227)
                value_228 = _Cell(value_227)
                _roots.operands[-1].append(value_228)
                value_229 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_224, value_225, value_228)
            with _roots.heap.statement_context:
                value_230 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_230)
                value_231 = _storage._copy_37f69ecb266d05(value_230, False)
                _roots.operands[-1].append(value_231)
                value_232 = _Cell(value_231)
                _roots.operands[-1].append(value_232)
                value_233 = _Cell("securityScopedBookmarks")
                _roots.operands[-1].append(value_233)
                value_234 = local_t2p_l12565_a80190c113_121.get()
                _roots.operands[-1].append(value_234)
                value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                _roots.operands[-1].append(value_235)
                value_236 = _Cell(value_235)
                _roots.operands[-1].append(value_236)
                value_237 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_232, value_233, value_236)
            with _roots.heap.statement_context:
                value_238 = local_t2p_l12554_0680136217_4.get()
                if value_238:
                    with _roots.heap.statement_context:
                        value_239 = local_t2p_l12568_1ada2cc412_177.get()
                        _roots.operands[-1].append(value_239)
                        value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                        _roots.operands[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _roots.operands[-1].append(value_241)
                        value_242 = _Cell("nameFieldLabel")
                        _roots.operands[-1].append(value_242)
                        value_243 = local_t2p_l12566_9356d21156_123.get()
                        _roots.operands[-1].append(value_243)
                        value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                        _roots.operands[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_241, value_242, value_245)
                    with _roots.heap.statement_context:
                        value_247 = local_t2p_l12568_1ada2cc412_177.get()
                        _roots.operands[-1].append(value_247)
                        value_248 = _storage._copy_37f69ecb266d05(value_247, False)
                        _roots.operands[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _roots.operands[-1].append(value_249)
                        value_250 = _Cell("showsTagField")
                        _roots.operands[-1].append(value_250)
                        value_251 = local_t2p_l12567_f0d88f743c_125.get()
                        _roots.operands[-1].append(value_251)
                        value_252 = _storage._copy_37f69ecb266d05(value_251, False)
                        _roots.operands[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _roots.operands[-1].append(value_253)
                        value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_249, value_250, value_253)
                else:
                    pass
            with _roots.heap.statement_context:
                value_255 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_255)
                value_256 = _storage._copy_37f69ecb266d05(value_255, False)
                _roots.operands[-1].append(value_256)
                value_257 = _Cell(value_256)
                _roots.operands[-1].append(value_257)
                value_258 = _Cell("window")
                _roots.operands[-1].append(value_258)
                value_259 = local_t2p_l12552_94ef5ed55b_2.get()
                _roots.operands[-1].append(value_259)
                value_260 = _storage._copy_37f69ecb266d05(value_259, False)
                _roots.operands[-1].append(value_260)
                value_261 = _Cell(value_260)
                _roots.operands[-1].append(value_261)
                value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_257, value_258, value_261)
            with _roots.heap.statement_context:
                value_263 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_263)
                value_264 = _storage._copy_37f69ecb266d05(value_263, False)
                _roots.operands[-1].append(value_264)
                value_265 = _Cell(value_264)
                _roots.operands[-1].append(value_265)
                value_266 = _Cell("properties")
                _roots.operands[-1].append(value_266)
                value_267 = local_t2p_l12562_c9224116c5_94.get()
                _roots.operands[-1].append(value_267)
                value_268 = _storage._copy_37f69ecb266d05(value_267, False)
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                value_270 = local_t2p_l12554_0680136217_4.get()
                value_271 = _Cell(value_270)
                _roots.operands[-1].append(value_271)
                value_272 = fn_t2p_rt_electron_dialog_ts_flags_6247____18667b9cb3(state, value_269, value_271)
                _roots.operands[-1].append(value_272)
                value_273 = _Cell(value_272)
                _roots.operands[-1].append(value_273)
                value_274 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_265, value_266, value_273)
            with _roots.heap.statement_context:
                value_275 = local_t2p_l12550_ea62ea75c6_0.get()
                _roots.operands[-1].append(value_275)
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275.get()
                _roots.operands[-1].append(value_276)
                value_277 = (value_276._fields[1].get() if value_276._addressed & (1 << 1) else value_276._fields[1])
                _roots.operands[-1].append(value_277)
                if value_277 is None:
                    raise PortableFault(1, None)
                value_278 = value_277.get()
                _roots.operands[-1].append(value_278)
                value_279 = (value_278._fields[2].get() if value_278._addressed & (1 << 2) else value_278._fields[2])
                _roots.operands[-1].append(value_279)
                value_280 = local_t2p_l12551_3b64d4971a_1.get()
                value_281 = local_t2p_l12568_1ada2cc412_177.get()
                _roots.operands[-1].append(value_281)
                value_282 = _storage._copy_37f69ecb266d05(value_281, False)
                _roots.operands[-1].append(value_282)
                if value_279 is None:
                    raise PortableFault(1, None)
                value_283 = value_279.invoke(value_280, value_282)
                _roots.operands[-1].append(value_283)
                _roots.operands[0].append(value_283)
                return value_283
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = False
def fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, local_t2p_l12569_0cefbc382d_0, local_t2p_l12570_2e14c7253e_1, local_t2p_l12571_421f298a7d_2):
    "Generated function: fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718"
    global _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718 = True
    with state._heap.frame(state, (local_t2p_l12569_0cefbc382d_0, local_t2p_l12570_2e14c7253e_1, local_t2p_l12571_421f298a7d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12569_0cefbc382d_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = _roots.keep(not (value_6))
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: Electron dialog owner has retired")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l12570_2e14c7253e_1.get()
                value_11 = value_10 == "showErrorBox"
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l12569_0cefbc382d_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l12570_2e14c7253e_1.get()
                        value_18 = local_t2p_l12571_421f298a7d_2.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_19)
                        _roots.operands[-1].append(value_20)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_21 = value_16.invoke(value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l12571_421f298a7d_2.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l12572_4b05f53b77_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l12572_4b05f53b77_25.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_29)
                value_31 = _roots.keep(not (value_30))
                value_32 = value_31
                if not value_31:
                    value_33 = local_t2p_l12569_0cefbc382d_0.get()
                    _roots.operands[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                    _roots.operands[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    _roots.operands[-1].append(value_37)
                    value_38 = local_t2p_l12572_4b05f53b77_25.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                    _roots.operands[-1].append(value_39)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_40 = value_37.invoke(value_39)
                    value_32 = value_40
                local_t2p_l12573_1bc549b12f_40 = value_32
            with _roots.heap.statement_context:
                value_42 = local_t2p_l12573_1bc549b12f_40
                if value_42:
                    value_44 = local_t2p_l12572_4b05f53b77_25.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                    _roots.operands[-1].append(value_45)
                    value_43 = value_45
                else:
                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_46)
                    value_43 = value_46
                local_t2p_l12574_f3b78d845b_46 = _roots.bind(_Cell(value_43))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l12573_1bc549b12f_40
                if value_48:
                    value_50 = local_t2p_l12571_421f298a7d_2.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(1.0)
                    _roots.operands[-1].append(value_52)
                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_51, value_52)
                    _roots.operands[-1].append(value_53)
                    value_49 = value_53
                else:
                    value_54 = local_t2p_l12572_4b05f53b77_25.get()
                    _roots.operands[-1].append(value_54)
                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                    _roots.operands[-1].append(value_55)
                    value_49 = value_55
                local_t2p_l12575_b0a80238ab_55 = _roots.bind(_Cell(value_49))
            with _roots.heap.statement_context:
                value_57 = local_t2p_l12570_2e14c7253e_1.get()
                value_58 = value_57 == "showCertificateTrustDialog"
                if value_58:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l12575_b0a80238ab_55.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell("options must be an object")
                            _roots.operands[-1].append(value_62)
                            value_63 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_61, value_62)
                        with _roots.heap.statement_context:
                            value_64 = local_t2p_l12575_b0a80238ab_55.get()
                            _roots.operands[-1].append(value_64)
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell("certificate")
                            _roots.operands[-1].append(value_67)
                            value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                            _roots.operands[-1].append(value_68)
                            local_t2p_l12576_a04b84b28c_68 = _roots.bind(_Cell(value_68))
                        with _roots.heap.statement_context:
                            value_70 = local_t2p_l12575_b0a80238ab_55.get()
                            _roots.operands[-1].append(value_70)
                            value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                            _roots.operands[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _roots.operands[-1].append(value_72)
                            value_73 = _Cell("message")
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell("")
                            _roots.operands[-1].append(value_74)
                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_74)
                            _roots.operands[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _roots.operands[-1].append(value_76)
                            value_77 = fn_t2p_rt_electron_dialog_ts_get_1223____e1a5091bbe(state, value_72, value_73, value_76)
                            _roots.operands[-1].append(value_77)
                            local_t2p_l12577_820f22f11d_77 = _roots.bind(_Cell(value_77))
                        with _roots.heap.statement_context:
                            value_79 = local_t2p_l12576_a04b84b28c_68.get()
                            _roots.operands[-1].append(value_79)
                            value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell("certificate must be an object")
                            _roots.operands[-1].append(value_82)
                            value_83 = fn_t2p_rt_electron_dialog_ts_requireObject__a8b6f6541a(state, value_81, value_82)
                        with _roots.heap.statement_context:
                            value_84 = local_t2p_l12577_820f22f11d_77.get()
                            _roots.operands[-1].append(value_84)
                            value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _Cell("message must be a string")
                            _roots.operands[-1].append(value_87)
                            value_88 = fn_t2p_rt_electron_dialog_ts_requireString__849840766e(state, value_86, value_87)
                        with _roots.heap.statement_context:
                            value_89 = local_t2p_l12569_0cefbc382d_0.get()
                            _roots.operands[-1].append(value_89)
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                            _roots.operands[-1].append(value_91)
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _roots.operands[-1].append(value_92)
                            value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                            _roots.operands[-1].append(value_93)
                            value_94 = local_t2p_l12570_2e14c7253e_1.get()
                            with _roots.heap.scope_context:
                                try:
                                    value_95 = local_t2p_l12574_f3b78d845b_46.get()
                                    value_96 = _storage._copy_37f69ecb266d05(value_95, False)
                                    value_97 = _Cell(value_96)
                                    value_98 = local_t2p_l12576_a04b84b28c_68.get()
                                    value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                                    value_100 = _Cell(value_99)
                                    value_101 = local_t2p_l12577_820f22f11d_77.get()
                                    value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                    value_103 = _Cell(value_102)
                                    value_104 = _Vector([value_97, value_100, value_103], 3)
                                    local_t2p_l12578_8e10518033_104 = _roots.bind(_Cell(value_104))
                                finally:
                                    _roots.heap.poll()
                                value_106 = _roots.keep(local_t2p_l12578_8e10518033_104)
                                value_107 = _roots.keep(value_106)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_108)
                            _roots.operands[-1].append(value_109)
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_110 = value_93.invoke(value_94, value_109)
                            _roots.operands[-1].append(value_110)
                            _roots.operands[0].append(value_110)
                            return value_110
                else:
                    pass
            with _roots.heap.statement_context:
                value_111 = local_t2p_l12569_0cefbc382d_0.get()
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _roots.operands[-1].append(value_112)
                value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                _roots.operands[-1].append(value_113)
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _roots.operands[-1].append(value_114)
                value_115 = (value_114._fields[0].get() if value_114._addressed & (1 << 0) else value_114._fields[0])
                _roots.operands[-1].append(value_115)
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.invoke()
                value_117 = _roots.keep(not (value_116))
                if value_117:
                    with _roots.heap.statement_context:
                        value_118 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        value_120 = _Cell("dialog module can only be used after app is ready")
                        _roots.operands[-1].append(value_120)
                        value_121 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_119, value_120)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _roots.operands[-1].append(value_122)
                        value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_122)
                        _roots.operands[-1].append(value_123)
                        _roots.operands[0].append(value_123)
                        return value_123
                else:
                    pass
            with _roots.heap.statement_context:
                value_124 = local_t2p_l12570_2e14c7253e_1.get()
                value_125 = value_124 == "showMessageBox"
                value_126 = value_125
                if not value_125:
                    value_127 = local_t2p_l12570_2e14c7253e_1.get()
                    value_128 = value_127 == "showMessageBoxSync"
                    value_126 = value_128
                if value_126:
                    with _roots.heap.statement_context:
                        value_129 = local_t2p_l12569_0cefbc382d_0.get()
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        value_131 = local_t2p_l12570_2e14c7253e_1.get()
                        value_132 = _Cell(value_131)
                        _roots.operands[-1].append(value_132)
                        value_133 = local_t2p_l12574_f3b78d845b_46.get()
                        _roots.operands[-1].append(value_133)
                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                        _roots.operands[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        value_136 = local_t2p_l12575_b0a80238ab_55.get()
                        _roots.operands[-1].append(value_136)
                        value_137 = _storage._copy_37f69ecb266d05(value_136, False)
                        _roots.operands[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _roots.operands[-1].append(value_138)
                        value_139 = fn_t2p_rt_electron_dialog_ts_messageBox_303_29b898ceeb(state, value_130, value_132, value_135, value_138)
                        _roots.operands[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l12569_0cefbc382d_0.get()
                _roots.operands[-1].append(value_140)
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = local_t2p_l12570_2e14c7253e_1.get()
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = local_t2p_l12574_f3b78d845b_46.get()
                _roots.operands[-1].append(value_144)
                value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = local_t2p_l12575_b0a80238ab_55.get()
                _roots.operands[-1].append(value_147)
                value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                _roots.operands[-1].append(value_148)
                value_149 = _Cell(value_148)
                _roots.operands[-1].append(value_149)
                value_150 = local_t2p_l12570_2e14c7253e_1.get()
                value_151 = value_150 == "showSaveDialog"
                value_152 = value_151
                if not value_151:
                    value_153 = local_t2p_l12570_2e14c7253e_1.get()
                    value_154 = value_153 == "showSaveDialogSync"
                    value_152 = value_154
                value_155 = _Cell(value_152)
                _roots.operands[-1].append(value_155)
                value_156 = fn_t2p_rt_electron_dialog_ts_fileDialog_712_a00da71468(state, value_141, value_143, value_146, value_149, value_155)
                _roots.operands[-1].append(value_156)
                _roots.operands[0].append(value_156)
                return value_156
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = False
def fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc(state):
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc"
    global _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_c77450a116b1
    if not _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_dialog_metadata_71cb60024d as unit_c77450a116b1
        _linked_fn_t2p_rt_electron_dialog_ts_jsElectronDial_bb30d39ffc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_d9a3fdf536(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l12579_7e26c9c5ad_1 = _roots.bind(_Cell(value_1))
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12579_7e26c9c5ad_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12579_7e26c9c5ad_1.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l12579_7e26c9c5ad_1.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l12579_7e26c9c5ad_1.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_18, value_19, value_22)
                _roots.operands[-1].append(value_23)
                local_t2p_l12580_2aaa0d6e3d_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_25)
                local_t2p_l12581_92ca9be88d_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l12581_92ca9be88d_25.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l12580_2aaa0d6e3d_23.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(Type_t2p_rt_electron_dialog_ts_JsElectronDial_98bbf37ce4(value_28, value_29, 0.0, True, value_31))
                        local_t2p_l12582_74bfe05e3a_32 = _roots.bind(_Cell(value_32))
                    value_34 = _roots.keep(local_t2p_l12582_74bfe05e3a_32)
                    value_35 = _roots.keep(value_34)
                local_t2p_l12583_a4871484b6_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l12581_92ca9be88d_25.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 == 6
                if value_39:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l12581_92ca9be88d_25.get()
                        _roots.operands[-1].append(value_40)
                        if value_40.tag != 6:
                            raise PortableFault(1, None)
                        value_41 = value_40._read(0)
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell("__esModule")
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(True)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(False)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(False)
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_42, value_43, value_46, value_47, value_48, value_49)
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = unit_c77450a116b1.fn_t2p_rt_electron_dialog_metadata_ts_jsDia_f7f1cb0825(state)
                _roots.operands[-1].append(value_51)
                local_t2p_l12584_330c1c8166_51 = _roots.bind(_Cell(value_51))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12585_b79c410320_52 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_54 = local_t2p_l12585_b79c410320_52
                            value_55 = local_t2p_l12584_330c1c8166_51.get()
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            value_57 = len(value_56.cells)
                            value_58 = int(value_57) & ((1 << 64) - 1)
                            value_59 = float(value_58)
                            value_60 = value_54 < value_59
                            value_61 = value_60
                        finally:
                            _roots.heap.poll()
                        if not value_61:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_62 = local_t2p_l12584_330c1c8166_51.get()
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    value_64 = local_t2p_l12585_b79c410320_52
                                    value_65 = value_64
                                    if math.isnan(value_65):
                                        value_65 = 0
                                    elif math.isinf(value_65):
                                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                    else:
                                        value_65 = int(value_65)
                                    value_66 = int(value_65) & ((1 << 64) - 1)
                                    if value_66 < 0 or value_66 >= len(value_63.cells):
                                        raise PortableFault(1, None)
                                    value_67 = value_63.cells[value_66].get()
                                    local_t2p_l12586_7cbaf53639_67 = _roots.bind(_Cell(value_67))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_69 = local_t2p_l12581_92ca9be88d_25.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_72)
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    _roots.operands[-1].append(value_73)
                                    value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_76)
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _roots.operands[-1].append(value_77)
                                    value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_80)
                                    if value_80 is None:
                                        raise PortableFault(1, None)
                                    value_81 = value_80.get()
                                    _roots.operands[-1].append(value_81)
                                    value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_84)
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_88)
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _roots.operands[-1].append(value_89)
                                    value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                    value_91 = _Cell(value_90)
                                    _roots.operands[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _roots.operands[-1].append(value_92)
                                    value_93 = local_t2p_l12583_a4871484b6_35.get()
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = local_t2p_l12586_7cbaf53639_67.get()
                                    _roots.operands[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _roots.operands[-1].append(value_96)
                                    def value_97(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_98 = capture0.get()
                                            value_99 = _Cell(value_98)
                                            value_100 = capture1.get()
                                            value_101 = _Cell(value_100)
                                            return value_97(value_99, value_101)
                                        return _Function(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9, invoke, clone, state._function_code(fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9), (state, capture0, capture1,))
                                    value_102 = _roots.keep(value_97(value_94, value_96))
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_79, value_83, value_87, value_91, value_92, value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _roots.operands[-1].append(value_105)
                                    value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_71, value_75, value_105)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_107 = local_t2p_l12585_b79c410320_52
                                value_108 = value_107 + 1.0
                                local_t2p_l12585_b79c410320_52 = value_108
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_109 = local_t2p_l12583_a4871484b6_35.get()
                _roots.operands[0].append(value_109)
                return value_109
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e(state, local_t2p_l12587_cd0a7f67c4_0, local_t2p_l12588_cd25bb5a83_1) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_e3d00c9b6e"
    with state._heap.frame(state, (local_t2p_l12587_cd0a7f67c4_0, local_t2p_l12588_cd25bb5a83_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12587_cd0a7f67c4_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                        _roots.operands[-1].append(value_7)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l12587_cd0a7f67c4_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l12588_cd25bb5a83_1.get()
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = value_13
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b(state, local_t2p_l12589_1e38193f11_0) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_jsElectronDial_2bb13bbb8b"
    with state._heap.frame(state, (local_t2p_l12589_1e38193f11_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l12589_1e38193f11_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(3).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l12589_1e38193f11_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = fn_t2p_rt_electron_dialog_ts_absentHost_982_281004f1c5(state)
                _roots.operands[-1].append(value_12)
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_12
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3(state) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__3e55c18da3"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _roots.operands[-1].append(value_1)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949(state, local_t2p_l12590_72d454406b_0) -> bool:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__a957c8f949"
    with state._heap.frame(state, (local_t2p_l12590_72d454406b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _roots.operands[-1].append(value_2)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999(state, local_t2p_l12591_6db5b4d22b_0, local_t2p_l12592_54362c9a01_1):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__9ff1cda999"
    with state._heap.frame(state, (local_t2p_l12591_6db5b4d22b_0, local_t2p_l12592_54362c9a01_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a(state, local_t2p_l12593_add1819249_0) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__e39d67377a"
    with state._heap.frame(state, (local_t2p_l12593_add1819249_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_dialog_ts_missing_882____e8d4702f03(state)
                _roots.operands[-1].append(value_2)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1(state, local_t2p_l12594_5a1306a6b9_0, local_t2p_l12595_1feaa7c32b_1, local_t2p_l12596_297ae473bc_2, local_t2p_l12597_326abd9925_3, local_t2p_l12598_0d0a13af25_4, local_t2p_l12599_f3b6bb2878_5):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1"
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__8ba8faafc1 = True
    with state._heap.frame(state, (local_t2p_l12594_5a1306a6b9_0, local_t2p_l12595_1feaa7c32b_1, local_t2p_l12596_297ae473bc_2, local_t2p_l12597_326abd9925_3, local_t2p_l12598_0d0a13af25_4, local_t2p_l12599_f3b6bb2878_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12594_5a1306a6b9_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l12595_1feaa7c32b_1.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_13 = value_11.invoke(value_12)
            with _roots.heap.statement_context:
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = False
def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc(state, local_t2p_l12600_4789af59f5_0, local_t2p_l12601_2faf09463c_1, local_t2p_l12602_4de5c12274_2, local_t2p_l12603_017f1282fa_3):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc"
    global _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_dialog_ts_t2p_static_fn__2457b954cc = True
    with state._heap.frame(state, (local_t2p_l12600_4789af59f5_0, local_t2p_l12601_2faf09463c_1, local_t2p_l12602_4de5c12274_2, local_t2p_l12603_017f1282fa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12603_017f1282fa_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_dialog_ts_accessKey_1817_112008c792(state, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9(state, local_t2p_l12604_5d06d4b81f_0, local_t2p_l12605_976f5cfeba_1, local_t2p_l12606_19c632e91e_2, local_t2p_l12607_0fc4d01365_3, local_t2p_l12608_88f0efa49b_4, local_t2p_l12609_a3295a0a56_5):
    "Generated function: fn_t2p_rt_electron_dialog_ts_t2p_static_fn__50182c34f9"
    with state._heap.frame(state, (local_t2p_l12604_5d06d4b81f_0, local_t2p_l12605_976f5cfeba_1, local_t2p_l12606_19c632e91e_2, local_t2p_l12607_0fc4d01365_3, local_t2p_l12608_88f0efa49b_4, local_t2p_l12609_a3295a0a56_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12604_5d06d4b81f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l12605_976f5cfeba_1.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l12609_a3295a0a56_5.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_electron_dialog_ts_invoke_8891____7fa1949718(state, value_8, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value
