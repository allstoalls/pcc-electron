# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663639373036333566373437335f733461373334393730363335323635373137353635373337343566333633333330"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663639373036333566373437335f7335303635366536343639366536373566333733303338"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663639373036333566373437335f73346336393733373436353665363537323566333733393331"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663639373036333566373437335f7334613733343937303633353236353665363436353732363537323566333833353331"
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
def fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, local_t2p_l21600_8a4fc4155b_0) -> str:
    "Generated function: fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7"
    global _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7 = True
    with state._heap.frame(state, (local_t2p_l21600_8a4fc4155b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l21600_8a4fc4155b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l21601_15aeeeaa4b_5 = value_5
                _roots.scopes[-1].append(local_t2p_l21601_15aeeeaa4b_5)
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
                value_7 = local_t2p_l21601_15aeeeaa4b_5
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 4
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: ipcRenderer channel conversion needs original native argument evidence")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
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
                value_12 = local_t2p_l21601_15aeeeaa4b_5
                if value_12.tag != 4:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                return value_13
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = False
def fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c(state, local_t2p_l21602_1a01e00ea7_0, local_t2p_l21603_13cadbc3f3_1):
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcRenderer_122_d98bf9e33c = True
    with state._heap.frame(state, (local_t2p_l21602_1a01e00ea7_0, local_t2p_l21603_13cadbc3f3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Electron ipcRenderer")
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Cell("invoke")
                        value_9 = _Cell("on")
                        value_10 = _Cell("removeListener")
                        value_11 = _Vector([value_8, value_9, value_10], 3)
                        local_t2p_l21604_bbf55967aa_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l21604_bbf55967aa_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_6, value_7, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l21605_22b2ef92d6_17 = value_17
                _roots.scopes[-1].append(local_t2p_l21605_22b2ef92d6_17)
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
                        value_19 = local_t2p_l21605_22b2ef92d6_17
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l21602_1a01e00ea7_0.get()
                        _stmt_stack[-1].append(value_21)
                        with _roots.heap.scope_context:
                            try:
                                value_22 = _Vector([], 0)
                                local_t2p_l21606_0dbc3b905b_22 = _roots.bind(_Cell(value_22))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l21606_0dbc3b905b_22)
                            value_25 = value_24
                        with _roots.heap.scope_context:
                            try:
                                value_26 = _Vector([], 0)
                                local_t2p_l21607_8682af8502_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l21607_8682af8502_26)
                            value_29 = value_28
                        value_30 = local_t2p_l21603_13cadbc3f3_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _roots.keep(Type_t2p_rt_electron_ipc_ts_JsIpcRenderer_851_ad7eaee5f1(value_20, value_21, 0.0, value_25, value_29, value_30, True))
                        local_t2p_l21608_67cbbccb17_31 = _roots.bind(_Cell(value_31))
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
                    value_33 = _roots.keep(local_t2p_l21608_67cbbccb17_31)
                    value_34 = value_33
                local_t2p_l21609_19f9a57ebf_34 = value_34
                _roots.scopes[-1].append(local_t2p_l21609_19f9a57ebf_34)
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
                value_36 = local_t2p_l21605_22b2ef92d6_17
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("invoke")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("invoke")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(1.0)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l21609_19f9a57ebf_34
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        return value_44(value_46)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99), (state, capture0,))
                value_47 = _roots.keep(value_44(value_43))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_40, value_41, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, value_39, value_50)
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
                value_52 = local_t2p_l21605_22b2ef92d6_17
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("on")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("addListener")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(2.0)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l21609_19f9a57ebf_34
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        return value_60(value_62)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706), (state, capture0,))
                value_63 = _roots.keep(value_60(value_59))
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_56, value_57, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, value_55, value_66)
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
                value_68 = local_t2p_l21605_22b2ef92d6_17
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("removeListener")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("removeListener")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(2.0)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l21609_19f9a57ebf_34
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        return value_76(value_78)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c), (state, capture0,))
                value_79 = _roots.keep(value_76(value_75))
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_72, value_73, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, value_71, value_82)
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
                value_84 = local_t2p_l21609_19f9a57ebf_34
                _roots.operands[0].append(value_84)
                return value_84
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = False
def fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4(state, local_t2p_l21610_0eb929bb14_0, local_t2p_l21611_645fa4de1d_1, local_t2p_l21612_208555bdf8_2, local_t2p_l21613_3dfe35df15_3) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcComplete_334_a04c2d93a4 = True
    with state._heap.frame(state, (local_t2p_l21610_0eb929bb14_0, local_t2p_l21611_645fa4de1d_1, local_t2p_l21612_208555bdf8_2, local_t2p_l21613_3dfe35df15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21610_0eb929bb14_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: ipcRenderer completion after owner retirement")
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
                    try:
                        return None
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l21614_819adf36d1_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l21614_819adf36d1_10
                            value_13 = local_t2p_l21610_0eb929bb14_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_12 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l21610_0eb929bb14_0.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l21614_819adf36d1_10
                                    value_27 = value_26
                                    if math.isnan(value_27):
                                        value_27 = 0
                                    elif math.isinf(value_27):
                                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                    else:
                                        value_27 = int(value_27)
                                    value_28 = int(value_27) & ((1 << 64) - 1)
                                    if value_28 < 0 or value_28 >= len(value_25.cells):
                                        raise PortableFault(1, None)
                                    value_29 = value_25.cells[value_28].get()
                                    local_t2p_l21615_c0abdbfd07_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l21615_c0abdbfd07_29.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                    value_36 = local_t2p_l21611_645fa4de1d_1.get()
                                    value_37 = value_35 == value_36
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l21615_c0abdbfd07_29.get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_38 = value_41
                                    if value_38:
                                        def value_42():
                                            nonlocal local_t2p_l21614_819adf36d1_10
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_43 = None
                                                    try:
                                                        value_45 = local_t2p_l21615_c0abdbfd07_29.get()
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_46 = value_45.get()
                                                        value_44 = value_46
                                                    except PortableFault as value_47:
                                                        value_43 = value_47
                                                        value_44 = None
                                                    if value_43 is not None:
                                                        raise value_43
                                                    value_44._cell(2).value = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_48 = _Vector([], 0)
                                                            local_t2p_l21616_55cac2d786_48 = _roots.bind(_Cell(value_48))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_50 = _roots.keep(local_t2p_l21616_55cac2d786_48)
                                                        value_51 = value_50
                                                    local_t2p_l21617_1e2ebce910_51 = value_51
                                                    _roots.scopes[-1].append(local_t2p_l21617_1e2ebce910_51)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l21618_1af4c02f7c_52 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_54 = local_t2p_l21618_1af4c02f7c_52
                                                                value_55 = local_t2p_l21610_0eb929bb14_0.get()
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
                                                                if value_57 is None:
                                                                    raise PortableFault(1, None)
                                                                value_58 = value_57.get()
                                                                value_59 = len(value_58.cells)
                                                                value_60 = int(value_59) & ((1 << 64) - 1)
                                                                value_61 = float(value_60)
                                                                value_62 = value_54 < value_61
                                                                value_63 = value_62
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_63:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_64 = local_t2p_l21610_0eb929bb14_0.get()
                                                                    _stmt_stack[-1].append(value_64)
                                                                    if value_64 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_65 = value_64.get()
                                                                    _stmt_stack[-1].append(value_65)
                                                                    value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                                                                    _stmt_stack[-1].append(value_66)
                                                                    if value_66 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_67 = value_66.get()
                                                                    _stmt_stack[-1].append(value_67)
                                                                    value_68 = local_t2p_l21618_1af4c02f7c_52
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
                                                                    value_71 = value_67.cells[value_70].get()
                                                                    _stmt_stack[-1].append(value_71)
                                                                    if value_71 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_72 = value_71.get()
                                                                    _stmt_stack[-1].append(value_72)
                                                                    value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                                                                    if value_73:
                                                                        with _roots.heap.statement_context:
                                                                            value_74 = local_t2p_l21617_1e2ebce910_51
                                                                            if value_74 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_75 = value_74.get()
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = local_t2p_l21610_0eb929bb14_0.get()
                                                                            _stmt_stack[-1].append(value_76)
                                                                            if value_76 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_77 = value_76.get()
                                                                            _stmt_stack[-1].append(value_77)
                                                                            value_78 = (value_77._fields[3].get() if value_77._addressed & (1 << 3) else value_77._fields[3])
                                                                            _stmt_stack[-1].append(value_78)
                                                                            if value_78 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_79 = value_78.get()
                                                                            _stmt_stack[-1].append(value_79)
                                                                            value_80 = local_t2p_l21618_1af4c02f7c_52
                                                                            value_81 = value_80
                                                                            if math.isnan(value_81):
                                                                                value_81 = 0
                                                                            elif math.isinf(value_81):
                                                                                value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                                            else:
                                                                                value_81 = int(value_81)
                                                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                                                            if value_82 < 0 or value_82 >= len(value_79.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_83 = value_79.cells[value_82].get()
                                                                            _stmt_stack[-1].append(value_83)
                                                                            value_84 = value_75.capacity
                                                                            try:
                                                                                value_75.cells.append(_Cell(value_83))
                                                                                value_85 = len(value_75.cells)
                                                                                value_75.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                                                                if value_75.capacity != value_84:
                                                                                    value_75.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_86 = local_t2p_l21618_1af4c02f7c_52
                                                                    value_87 = value_86 + 1.0
                                                                    local_t2p_l21618_1af4c02f7c_52 = value_87
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                try:
                                                    value_88 = None
                                                    try:
                                                        value_90 = local_t2p_l21610_0eb929bb14_0.get()
                                                        if value_90 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_90.get()
                                                        value_89 = value_91
                                                    except PortableFault as value_92:
                                                        value_88 = value_92
                                                        value_89 = None
                                                    value_93 = local_t2p_l21617_1e2ebce910_51
                                                    if value_88 is not None:
                                                        raise value_88
                                                    value_89._cell(3).value = value_93
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_94 = local_t2p_l21610_0eb929bb14_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                                                    _stmt_stack[-1].append(value_96)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = local_t2p_l21612_208555bdf8_2.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = local_t2p_l21613_3dfe35df15_3.get()
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = local_t2p_l21615_c0abdbfd07_29.get()
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    def value_105(capture0, capture1, capture2):
                                                        def invoke():
                                                            return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, capture0, capture1, capture2)
                                                        def clone():
                                                            value_106 = capture0.get()
                                                            value_107 = _Cell(value_106)
                                                            value_108 = capture1.get()
                                                            value_109 = _Cell(value_108)
                                                            value_110 = capture2.get()
                                                            value_111 = _Cell(value_110)
                                                            return value_105(value_107, value_109, value_111)
                                                        return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05), (state, capture0, capture1, capture2,))
                                                    value_112 = _roots.keep(value_105(value_100, value_102, value_104))
                                                    if value_98 is None:
                                                        raise PortableFault(1, None)
                                                    value_113 = value_98.invoke(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Return(None)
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
                                        value_42()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_114 = local_t2p_l21614_819adf36d1_10
                                value_115 = value_114 + 1.0
                                local_t2p_l21614_819adf36d1_10 = value_115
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
                value_116 = _Cell("t2p: ipcRenderer completion has no live request")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_116)
                _stmt_stack[-1].append(value_117)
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

_linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = False
def fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a(state, local_t2p_l21619_bc24c4981a_0, local_t2p_l21620_a517617bd1_1, local_t2p_l21621_0906708c79_2) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a"
    global _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_ipc_ts_jsIpcDeliver_4195_11f51bb54a = True
    with state._heap.frame(state, (local_t2p_l21619_bc24c4981a_0, local_t2p_l21620_a517617bd1_1, local_t2p_l21621_0906708c79_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21619_bc24c4981a_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer event after owner retirement")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
                        _stmt_stack[-1].append(value_9)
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
                        return None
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
                value_10 = local_t2p_l21619_bc24c4981a_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l21619_bc24c4981a_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l21620_a517617bd1_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l21621_0906708c79_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, capture0, capture1, capture2)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94, invoke, clone, state._function_code(fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                if value_14 is None:
                    raise PortableFault(1, None)
                value_29 = value_14.invoke(value_28)
                _stmt_stack[-1].append(value_29)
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

def fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785(state, local_t2p_l21622_3cdf7c0f57_0) -> None:
    "Generated function: fn_t2p_rt_electron_ipc_ts_jsIpcRetire_5144__7f69aaa785"
    with state._heap.frame(state, (local_t2p_l21622_3cdf7c0f57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l21622_3cdf7c0f57_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(6).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l21622_3cdf7c0f57_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l21623_68f5ae80a2_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l21623_68f5ae80a2_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(4).value = value_15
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
                value_16 = None
                try:
                    value_18 = local_t2p_l21622_3cdf7c0f57_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l21624_7330ad4fb0_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l21624_7330ad4fb0_21)
                    value_24 = value_23
                if value_16 is not None:
                    raise value_16
                value_17._cell(3).value = value_24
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99(state, local_t2p_l21625_81298ab01f_0, local_t2p_l21626_c441a347cb_1, local_t2p_l21627_619e427620_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_157_8a01683b99"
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
    with state._heap.frame(state, (local_t2p_l21625_81298ab01f_0, local_t2p_l21626_c441a347cb_1, local_t2p_l21627_619e427620_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21625_81298ab01f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer owner is retired")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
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
                value_10 = local_t2p_l21627_619e427620_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_11)
                local_t2p_l21628_ce969640f7_12 = value_12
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
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l21629_d3f34ef1e1_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l21629_d3f34ef1e1_14)
                    value_17 = value_16
                local_t2p_l21630_d7b7d5ef3f_17 = value_17
                _roots.scopes[-1].append(local_t2p_l21630_d7b7d5ef3f_17)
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
                    local_t2p_l21631_46a7c255bf_18 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l21631_46a7c255bf_18
                            value_21 = local_t2p_l21627_619e427620_2.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l21630_d7b7d5ef3f_17
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l21627_619e427620_2.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l21631_46a7c255bf_18
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _storage._copy_722c8d56560652(value_35, False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = value_29.capacity
                                try:
                                    value_29.cells.append(_Cell(value_36))
                                    value_38 = len(value_29.cells)
                                    value_29.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_29.capacity != value_37:
                                        value_29.owner = object()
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
                                value_39 = local_t2p_l21631_46a7c255bf_18
                                value_40 = value_39 + 1.0
                                local_t2p_l21631_46a7c255bf_18 = value_40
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
                value_41 = local_t2p_l21630_d7b7d5ef3f_17
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_ef7bdcafe0(state, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l21632_12d21b6ab0_45 = value_45
                _roots.scopes[-1].append(local_t2p_l21632_12d21b6ab0_45)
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
                value_47 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_47)
                local_t2p_l21633_287ec48e56_47 = value_47
                _roots.scopes[-1].append(local_t2p_l21633_287ec48e56_47)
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
                value_49 = local_t2p_l21632_12d21b6ab0_45
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                value_52 = not (value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l21633_287ec48e56_47
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                        _stmt_stack[-1].append(value_55)
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("An object could not be cloned.")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_61, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _roots.keep(_Vector([value_64], 1))
                                local_t2p_l21634_72cd2baabc_65 = _roots.bind(_Cell(value_65))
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
                            value_67 = _roots.keep(local_t2p_l21634_72cd2baabc_65)
                            value_68 = value_67
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_57, value_59, value_69)
                        _stmt_stack[-1].append(value_70)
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
                        value_71 = local_t2p_l21633_287ec48e56_47
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71.get()
                        value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        _roots.operands[0].append(value_74)
                        return value_74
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
                value_75 = local_t2p_l21625_81298ab01f_0.get()
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                value_78 = value_77 >= 9007199254740991.0
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = _Cell("t2p: ipcRenderer request identity exhausted")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        _roots.operands[0].append(value_80)
                        return value_80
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
                value_81 = None
                try:
                    value_83 = local_t2p_l21625_81298ab01f_0.get()
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83.get()
                    value_82 = value_84
                except PortableFault as value_85:
                    value_81 = value_85
                    value_82 = None
                value_86 = local_t2p_l21625_81298ab01f_0.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                value_88 = (value_87._fields[2].get() if value_87._addressed & (1 << 2) else value_87._fields[2])
                value_89 = value_88 + 1.0
                if value_81 is not None:
                    raise value_81
                value_82._cell(2).value = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_90 = local_t2p_l21625_81298ab01f_0.get()
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90.get()
                        value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                        value_93 = local_t2p_l21628_ce969640f7_12
                        value_94 = local_t2p_l21632_12d21b6ab0_45
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        value_96 = (value_95._fields[1].get() if value_95._addressed & (1 << 1) else value_95._fields[1])
                        value_97 = Type_t2p_rt_electron_ipc_ts_JsIpcRequest_630__9387973189(value_92, value_93, value_96)
                        local_t2p_l21635_4c158952d2_97 = _roots.bind(_Cell(value_97))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = _roots.keep(local_t2p_l21635_4c158952d2_97)
                    value_100 = value_99
                local_t2p_l21636_6c711f1e20_100 = value_100
                _roots.scopes[-1].append(local_t2p_l21636_6c711f1e20_100)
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
                value_102 = local_t2p_l21625_81298ab01f_0.get()
                _stmt_stack[-1].append(value_102)
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102.get()
                _stmt_stack[-1].append(value_103)
                value_104 = (value_103._fields[3].get() if value_103._addressed & (1 << 3) else value_103._fields[3])
                _stmt_stack[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                with _roots.heap.scope_context:
                    try:
                        value_106 = local_t2p_l21636_6c711f1e20_100
                        value_107 = local_t2p_l21633_287ec48e56_47
                        value_108 = Type_t2p_rt_electron_ipc_ts_Pending_708____7682936b1e(value_106, value_107, True)
                        local_t2p_l21637_569272953b_108 = _roots.bind(_Cell(value_108))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l21637_569272953b_108)
                    value_111 = value_110
                value_112 = value_105.capacity
                try:
                    value_105.cells.append(_Cell(value_111))
                    value_113 = len(value_105.cells)
                    value_105.capacity = value_112 if value_113 <= value_112 else max(value_113, max(1, value_112 * 2))
                    if value_105.capacity != value_112:
                        value_105.owner = object()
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
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l21625_81298ab01f_0.get()
                _stmt_stack[-1].append(value_114)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _stmt_stack[-1].append(value_115)
                value_116 = (value_115._fields[5].get() if value_115._addressed & (1 << 5) else value_115._fields[5])
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l21636_6c711f1e20_100
                if value_116 is None:
                    raise PortableFault(1, None)
                value_118 = value_116.invoke(value_117)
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
                value_119 = local_t2p_l21633_287ec48e56_47
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                value_122 = _storage._copy_722c8d56560652(value_121, False)
                _roots.operands[0].append(value_122)
                return value_122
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706(state, local_t2p_l21638_cc9caceb25_0, local_t2p_l21639_ef873fad1d_1, local_t2p_l21640_ee588eb7c0_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_239_a818ba0706 = True
    with state._heap.frame(state, (local_t2p_l21638_cc9caceb25_0, local_t2p_l21639_ef873fad1d_1, local_t2p_l21640_ee588eb7c0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21638_cc9caceb25_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: ipcRenderer owner is retired")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        _roots.operands[0].append(value_9)
                        return value_9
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
                value_10 = local_t2p_l21640_ee588eb7c0_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_11)
                local_t2p_l21641_cd21143bf4_12 = value_12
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
                value_14 = local_t2p_l21640_ee588eb7c0_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l21642_ce1eba4c58_17 = value_17
                _roots.scopes[-1].append(local_t2p_l21642_ce1eba4c58_17)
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
                value_19 = local_t2p_l21642_ce1eba4c58_17
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_21)
                value_23 = not (value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("ipcRenderer listener must be a function")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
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
                value_26 = local_t2p_l21638_cc9caceb25_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l21641_cd21143bf4_12
                        value_31 = local_t2p_l21642_ce1eba4c58_17
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        value_33 = Type_t2p_rt_electron_ipc_ts_Listener_791____135e198b35(value_30, value_32)
                        local_t2p_l21643_a8dd92f70f_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l21643_a8dd92f70f_33)
                    value_36 = value_35
                value_37 = value_29.capacity
                try:
                    value_29.cells.append(_Cell(value_36))
                    value_38 = len(value_29.cells)
                    value_29.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_29.capacity != value_37:
                        value_29.owner = object()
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
            try:
                value_39 = local_t2p_l21639_ef873fad1d_1.get()
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _roots.operands[0].append(value_40)
                return value_40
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c(state, local_t2p_l21644_10142a0e64_0, local_t2p_l21645_9843cb2573_1, local_t2p_l21646_6ae1779aac_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_278_86bf50748c = True
    with state._heap.frame(state, (local_t2p_l21644_10142a0e64_0, local_t2p_l21645_9843cb2573_1, local_t2p_l21646_6ae1779aac_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21646_6ae1779aac_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_ipc_ts_channel_1010____21bad198f7(state, value_5)
                local_t2p_l21647_6fafbcf171_6 = value_6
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
                value_8 = local_t2p_l21646_6ae1779aac_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l21648_25c2b41219_11 = value_11
                _roots.scopes[-1].append(local_t2p_l21648_25c2b41219_11)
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
                value_13 = local_t2p_l21648_25c2b41219_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_15)
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("ipcRenderer listener must be a function")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = -(1.0)
                local_t2p_l21649_00954caa71_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l21650_dd0999b618_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l21650_dd0999b618_21
                            value_24 = local_t2p_l21644_10142a0e64_0.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_23 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l21644_10142a0e64_0.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l21650_dd0999b618_21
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
                                value_40 = value_36.cells[value_39].get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                value_43 = local_t2p_l21647_6fafbcf171_6
                                value_44 = value_42 == value_43
                                value_45 = value_44
                                if value_44:
                                    value_46 = local_t2p_l21644_10142a0e64_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
                                    _stmt_stack[-1].append(value_48)
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l21650_dd0999b618_21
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
                                    _stmt_stack[-1].append(value_53)
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l21648_25c2b41219_11
                                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_57, value_60)
                                    value_45 = value_61
                                if value_45:
                                    try:
                                        value_62 = local_t2p_l21650_dd0999b618_21
                                        local_t2p_l21649_00954caa71_20 = value_62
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_63 = local_t2p_l21650_dd0999b618_21
                                value_64 = value_63 + 1.0
                                local_t2p_l21650_dd0999b618_21 = value_64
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
            with _roots.heap.statement_context:
                value_65 = local_t2p_l21649_00954caa71_20
                value_66 = value_65 >= 0.0
                if value_66:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_67 = _Vector([], 0)
                                    local_t2p_l21651_74c041aaff_67 = _roots.bind(_Cell(value_67))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_69 = _roots.keep(local_t2p_l21651_74c041aaff_67)
                                value_70 = value_69
                            local_t2p_l21652_889ba405a6_70 = _roots.bind(_Cell(value_70))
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
                                local_t2p_l21653_c86ef41f4c_71 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_73 = local_t2p_l21653_c86ef41f4c_71
                                        value_74 = local_t2p_l21644_10142a0e64_0.get()
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        value_76 = (value_75._fields[4].get() if value_75._addressed & (1 << 4) else value_75._fields[4])
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        value_78 = len(value_77.cells)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        value_80 = float(value_79)
                                        value_81 = value_73 < value_80
                                        value_82 = value_81
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_82:
                                        break
                                    try:
                                        def value_83():
                                            nonlocal local_t2p_l21647_6fafbcf171_6, local_t2p_l21649_00954caa71_20, local_t2p_l21653_c86ef41f4c_71
                                            with _roots.heap.statement_context:
                                                value_84 = local_t2p_l21653_c86ef41f4c_71
                                                value_85 = local_t2p_l21649_00954caa71_20
                                                value_86 = value_84 != value_85
                                                if value_86:
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l21652_889ba405a6_70.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = local_t2p_l21644_10142a0e64_0.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                                                        _stmt_stack[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = local_t2p_l21653_c86ef41f4c_71
                                                        value_94 = value_93
                                                        if math.isnan(value_94):
                                                            value_94 = 0
                                                        elif math.isinf(value_94):
                                                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                        else:
                                                            value_94 = int(value_94)
                                                        value_95 = int(value_94) & ((1 << 64) - 1)
                                                        if value_95 < 0 or value_95 >= len(value_92.cells):
                                                            raise PortableFault(1, None)
                                                        value_96 = value_92.cells[value_95].get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = value_88.capacity
                                                        try:
                                                            value_88.cells.append(_Cell(value_96))
                                                            value_98 = len(value_88.cells)
                                                            value_88.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                                                            if value_88.capacity != value_97:
                                                                value_88.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_83()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_99():
                                            nonlocal local_t2p_l21647_6fafbcf171_6, local_t2p_l21649_00954caa71_20, local_t2p_l21653_c86ef41f4c_71
                                            try:
                                                value_100 = local_t2p_l21653_c86ef41f4c_71
                                                value_101 = value_100 + 1.0
                                                local_t2p_l21653_c86ef41f4c_71 = value_101
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_99()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_102 = None
                            try:
                                value_104 = local_t2p_l21644_10142a0e64_0.get()
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                value_103 = value_105
                            except PortableFault as value_106:
                                value_102 = value_106
                                value_103 = None
                            value_107 = local_t2p_l21652_889ba405a6_70.get()
                            if value_102 is not None:
                                raise value_102
                            value_103._cell(4).value = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_108 = local_t2p_l21645_9843cb2573_1.get()
                value_109 = _storage._copy_722c8d56560652(value_108, False)
                _roots.operands[0].append(value_109)
                return value_109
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05(state, local_t2p_l21654_e149df24fe_0, local_t2p_l21655_8eb6926f8d_1, local_t2p_l21656_b6dfc77d16_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05"
    global _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05, unit_15889def3e77, unit_4d89f1d7a209, unit_8bbb157562b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_383_8ac88f4e05 = True
    with state._heap.frame(state, (local_t2p_l21654_e149df24fe_0, local_t2p_l21655_8eb6926f8d_1, local_t2p_l21656_b6dfc77d16_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21655_8eb6926f8d_1.get()
                value_5 = value_4 != ""
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l21656_b6dfc77d16_2.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l21656_b6dfc77d16_2.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                                value_22 = "Error invoking remote method '" + value_21
                                value_23 = value_22 + "': "
                                value_24 = local_t2p_l21655_8eb6926f8d_1.get()
                                value_25 = value_23 + value_24
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_16, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _roots.keep(_Vector([value_28], 1))
                                local_t2p_l21657_2c547f51e9_29 = _roots.bind(_Cell(value_29))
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
                            value_31 = _roots.keep(local_t2p_l21657_2c547f51e9_29)
                            value_32 = value_31
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_12, value_14, value_33)
                        _stmt_stack[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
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
                value_35 = local_t2p_l21656_b6dfc77d16_2.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l21654_e149df24fe_0.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _roots.keep(_Vector([value_47], 1))
                        local_t2p_l21658_36aa293b70_48 = _roots.bind(_Cell(value_48))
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
                    value_50 = _roots.keep(local_t2p_l21658_36aa293b70_48)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_41, value_43, value_52)
                _stmt_stack[-1].append(value_53)
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94 = False
def fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94(state, local_t2p_l21659_9b5218a4b2_0, local_t2p_l21660_9b4c6ca277_1, local_t2p_l21661_afdf44579b_2):
    "Generated function: fn_t2p_rt_electron_ipc_ts_t2p_static_fn_437_2a31010e94"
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
    with state._heap.frame(state, (local_t2p_l21659_9b5218a4b2_0, local_t2p_l21660_9b4c6ca277_1, local_t2p_l21661_afdf44579b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21661_afdf44579b_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_be3fa982e6(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l21662_9ec082afec_6 = value_6
                _roots.scopes[-1].append(local_t2p_l21662_9ec082afec_6)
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
                        value_8 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("Electron IpcRendererEvent")
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = _Vector([], 0)
                                local_t2p_l21663_a8bf55c232_13 = _roots.bind(_Cell(value_13))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_15 = _roots.keep(local_t2p_l21663_a8bf55c232_13)
                            value_16 = value_15
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_11, value_12, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_20], 1))
                        local_t2p_l21664_4bd5e24d24_21 = _roots.bind(_Cell(value_21))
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
                    value_23 = _roots.keep(local_t2p_l21664_4bd5e24d24_21)
                    value_24 = value_23
                local_t2p_l21665_1f02c1b7a6_24 = value_24
                _roots.scopes[-1].append(local_t2p_l21665_1f02c1b7a6_24)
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
                value_26 = local_t2p_l21662_9ec082afec_6
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 != 7
                value_29 = value_28
                if not value_28:
                    value_30 = local_t2p_l21662_9ec082afec_6
                    if value_30.tag != 7:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._read_tag_bd2038ed2e069f(value_33, _roots.operands[-1])
                    value_35 = value_34 != 3
                    value_29 = value_35
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("t2p: ipcRenderer event needs an argument-array snapshot")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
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
                value_38 = local_t2p_l21662_9ec082afec_6
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("length")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l21666_26d5beaaf2_42 = value_42
                _roots.scopes[-1].append(local_t2p_l21666_26d5beaaf2_42)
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
                value_44 = local_t2p_l21666_26d5beaaf2_42
                value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                value_46 = value_45 != 3
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell("t2p: ipcRenderer event argument length is not numeric")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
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
                try:
                    local_t2p_l21667_f0d3c4c977_48 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_50 = local_t2p_l21667_f0d3c4c977_48
                            value_51 = local_t2p_l21666_26d5beaaf2_42
                            if value_51.tag != 3:
                                raise PortableFault(1, None)
                            value_52 = value_51._read(0)
                            value_53 = value_50 < value_52
                            value_54 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l21665_1f02c1b7a6_24
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l21662_9ec082afec_6
                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = local_t2p_l21667_f0d3c4c977_48
                                        local_t2p_l21668_d358dae0c3_60 = value_60
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_62 = local_t2p_l21668_d358dae0c3_60
                                    value_63 = value_62 == 0.0
                                    if value_63:
                                        value_64 = "0"
                                    else:
                                        value_65 = local_t2p_l21668_d358dae0c3_60
                                        value_66 = _roots.keep(_t2p_float_text(value_65, 64, "Decimal"))
                                        value_64 = value_66
                                    value_67 = _roots.keep(value_64)
                                value_68 = "" + value_67
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = value_56.capacity
                                try:
                                    value_56.cells.append(_Cell(value_70))
                                    value_72 = len(value_56.cells)
                                    value_56.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                                    if value_56.capacity != value_71:
                                        value_56.owner = object()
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
                                value_73 = local_t2p_l21667_f0d3c4c977_48
                                value_74 = value_73 + 1.0
                                local_t2p_l21667_f0d3c4c977_48 = value_74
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
                with _roots.heap.scope_context:
                    try:
                        value_75 = _Vector([], 0)
                        local_t2p_l21669_9881411695_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l21669_9881411695_75)
                    value_78 = value_77
                local_t2p_l21670_21fa7251f3_78 = value_78
                _roots.scopes[-1].append(local_t2p_l21670_21fa7251f3_78)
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
                    local_t2p_l21671_bba418c3c3_79 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_81 = local_t2p_l21671_bba418c3c3_79
                            value_82 = local_t2p_l21659_9b5218a4b2_0.get()
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = len(value_85.cells)
                            value_87 = int(value_86) & ((1 << 64) - 1)
                            value_88 = float(value_87)
                            value_89 = value_81 < value_88
                            value_90 = value_89
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_90:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l21659_9b5218a4b2_0.get()
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = (value_92._fields[4].get() if value_92._addressed & (1 << 4) else value_92._fields[4])
                                _stmt_stack[-1].append(value_93)
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l21671_bba418c3c3_79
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
                                value_98 = value_94.cells[value_97].get()
                                _stmt_stack[-1].append(value_98)
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                                value_101 = local_t2p_l21660_9b4c6ca277_1.get()
                                value_102 = value_100 == value_101
                                if value_102:
                                    with _roots.heap.statement_context:
                                        value_103 = local_t2p_l21670_21fa7251f3_78
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l21659_9b5218a4b2_0.get()
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l21671_bba418c3c3_79
                                        value_110 = value_109
                                        if math.isnan(value_110):
                                            value_110 = 0
                                        elif math.isinf(value_110):
                                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                        else:
                                            value_110 = int(value_110)
                                        value_111 = int(value_110) & ((1 << 64) - 1)
                                        if value_111 < 0 or value_111 >= len(value_108.cells):
                                            raise PortableFault(1, None)
                                        value_112 = value_108.cells[value_111].get()
                                        _stmt_stack[-1].append(value_112)
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = value_104.capacity
                                        try:
                                            value_104.cells.append(_Cell(value_115))
                                            value_117 = len(value_104.cells)
                                            value_104.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                            if value_104.capacity != value_116:
                                                value_104.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_118 = local_t2p_l21671_bba418c3c3_79
                                value_119 = value_118 + 1.0
                                local_t2p_l21671_bba418c3c3_79 = value_119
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
                try:
                    local_t2p_l21672_3a2ed13325_119 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_121 = local_t2p_l21672_3a2ed13325_119
                            value_122 = local_t2p_l21670_21fa7251f3_78
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122.get()
                            value_124 = len(value_123.cells)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            value_126 = float(value_125)
                            value_127 = value_121 < value_126
                            value_128 = value_127
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_128:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l21670_21fa7251f3_78
                                if value_129 is None:
                                    raise PortableFault(1, None)
                                value_130 = value_129.get()
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l21672_3a2ed13325_119
                                value_132 = value_131
                                if math.isnan(value_132):
                                    value_132 = 0
                                elif math.isinf(value_132):
                                    value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                else:
                                    value_132 = int(value_132)
                                value_133 = int(value_132) & ((1 << 64) - 1)
                                if value_133 < 0 or value_133 >= len(value_130.cells):
                                    raise PortableFault(1, None)
                                value_134 = value_130.cells[value_133].get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = _storage._copy_722c8d56560652(value_134, False)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l21659_9b5218a4b2_0.get()
                                _stmt_stack[-1].append(value_137)
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                _stmt_stack[-1].append(value_138)
                                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                _stmt_stack[-1].append(value_139)
                                value_140 = _storage._copy_722c8d56560652(value_139, False)
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l21665_1f02c1b7a6_24
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_136, value_141, value_143)
                                _stmt_stack[-1].append(value_144)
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
                                value_145 = local_t2p_l21672_3a2ed13325_119
                                value_146 = value_145 + 1.0
                                local_t2p_l21672_3a2ed13325_119 = value_146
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
                value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_147)
                _roots.operands[0].append(value_147)
                return value_147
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
