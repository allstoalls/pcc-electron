# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_permissions_ts_JsPermiss_9d645b669b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373036353732366436393733373336393666366537333566373437335f7334613733353036353732366436393733373336393666366535333639366536623566333333353332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373036353732366436393733373336393666366537333566373437335f73353036353665363436393665363735303635373236643639373337333639366636653566333433333333"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373036353732366436393733373336393666366537333566373437335f73346137333533363537333733363936663665353036353732366436393733373336393666366537333566333533303338"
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
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke():
                                return fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f), (state, ))
                        value_4 = _roots.keep(value_3())
                        value_5 = _roots.keep(Type_t2p_rt_electron_permissions_ts_JsPermiss_9d645b669b(value_2, value_4))
                        local_t2p_l12045_5d6d7d4b90_5 = _roots.bind(_Cell(value_5))
                    value_7 = _roots.keep(local_t2p_l12045_5d6d7d4b90_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569 = False
def fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569(state, local_t2p_l12046_4626c331cb_0):
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569"
    global _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569 = True
    with state._heap.frame(state, (local_t2p_l12046_4626c331cb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l12046_4626c331cb_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l12047_cced10e564_5 = _roots.bind(_Cell(value_5))
                            finally:
                                _roots.heap.poll()
                            value_7 = _roots.keep(local_t2p_l12047_cced10e564_5)
                            value_8 = _roots.keep(value_7)
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _roots.keep(Type_t2p_rt_electron_permissions_ts_JsSession_50bc25aefd(value_2, value_3, value_4, value_10, value_8, True))
                        local_t2p_l12048_843e991ac1_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l12048_843e991ac1_11)
                    value_14 = _roots.keep(value_13)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, local_t2p_l12049_4b83d7b952_0, local_t2p_l12050_3090db4f92_1, local_t2p_l12051_c955d3da56_2) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac"
    with state._heap.frame(state, (local_t2p_l12049_4b83d7b952_0, local_t2p_l12050_3090db4f92_1, local_t2p_l12051_c955d3da56_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12050_3090db4f92_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                value_7 = _roots.keep(not (value_6))
                if value_7:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l12050_3090db4f92_1.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = False
            finally:
                _roots.heap.poll()
            try:
                value_13 = local_t2p_l12050_3090db4f92_1.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                local_t2p_l12052_57ddcf2d6e_15 = _roots.bind(_Cell(value_15))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    value_19 = local_t2p_l12050_3090db4f92_1.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace(state)
                _roots.operands[-1].append(value_22)
                if value_17 is not None:
                    raise value_17
                value_18._cell(0).value = value_22
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l12053_e71c763411_23 = _roots.bind(_Cell(value_23))
                    finally:
                        _roots.heap.poll()
                    value_25 = _roots.keep(local_t2p_l12053_e71c763411_23)
                    value_26 = _roots.keep(value_25)
                local_t2p_l12054_b54704374f_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12055_5201d7ef01_27 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l12055_5201d7ef01_27
                            value_30 = local_t2p_l12049_4b83d7b952_0.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_29 < value_36
                            value_38 = value_37
                        finally:
                            _roots.heap.poll()
                        if not value_38:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l12049_4b83d7b952_0.get()
                                _roots.operands[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                                _roots.operands[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = local_t2p_l12055_5201d7ef01_27
                                value_44 = _roots.keep(value_43)
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l12050_3090db4f92_1.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = _reference_identity(value_46) != _reference_identity(value_47)
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l12054_b54704374f_26.get()
                                        _roots.operands[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = local_t2p_l12049_4b83d7b952_0.get()
                                        _roots.operands[-1].append(value_51)
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _roots.operands[-1].append(value_52)
                                        value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
                                        _roots.operands[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _roots.operands[-1].append(value_54)
                                        value_55 = local_t2p_l12055_5201d7ef01_27
                                        value_56 = _roots.keep(value_55)
                                        if math.isnan(value_56):
                                            value_56 = 0
                                        elif math.isinf(value_56):
                                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                        else:
                                            value_56 = int(value_56)
                                        value_57 = int(value_56) & ((1 << 64) - 1)
                                        if value_57 < 0 or value_57 >= len(value_54.cells):
                                            raise PortableFault(1, None)
                                        value_58 = value_54.cells[value_57].get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _roots.keep(value_50.capacity)
                                        try:
                                            value_50.cells.append(_Cell(value_58))
                                            value_60 = _roots.keep(len(value_50.cells))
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
                            try:
                                value_61 = local_t2p_l12055_5201d7ef01_27
                                value_62 = value_61 + 1.0
                                local_t2p_l12055_5201d7ef01_27 = value_62
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_63 = None
                try:
                    value_65 = local_t2p_l12049_4b83d7b952_0.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_64 = value_66
                except PortableFault as value_67:
                    value_63 = value_67
                    value_64 = None
                value_68 = local_t2p_l12054_b54704374f_26.get()
                if value_63 is not None:
                    raise value_63
                value_64._cell(4).value = value_68
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_69 = local_t2p_l12049_4b83d7b952_0.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                value_72 = _roots.keep(not (value_71))
                if value_72:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_73 = local_t2p_l12052_57ddcf2d6e_15.get()
                _roots.operands[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _roots.operands[-1].append(value_74)
                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.invoke()
                local_t2p_l12056_ed41ff20ae_76 = value_76
            with _roots.heap.statement_context:
                value_78 = local_t2p_l12049_4b83d7b952_0.get()
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _roots.operands[-1].append(value_79)
                value_80 = (value_79._fields[5].get() if value_79._addressed & (1 << 5) else value_79._fields[5])
                value_81 = value_80
                if value_80:
                    value_82 = local_t2p_l12056_ed41ff20ae_76
                    value_81 = value_82
                if value_81:
                    with _roots.heap.statement_context:
                        value_83 = local_t2p_l12052_57ddcf2d6e_15.get()
                        _roots.operands[-1].append(value_83)
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                        _roots.operands[-1].append(value_85)
                        value_86 = local_t2p_l12051_c955d3da56_2.get()
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_87 = value_85.invoke(value_86)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5 = False
def fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5(state, local_t2p_l12057_17dacbb60e_0, local_t2p_l12058_96b61e2571_1, local_t2p_l12059_0e251a421b_2):
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5"
    global _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5 = True
    with state._heap.frame(state, (local_t2p_l12057_17dacbb60e_0, local_t2p_l12058_96b61e2571_1, local_t2p_l12059_0e251a421b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12059_0e251a421b_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 1
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l12059_0e251a421b_2.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                    _roots.operands[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _roots.operands[-1].append(value_10)
                    value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_10)
                    value_12 = _roots.keep(not (value_11))
                    value_7 = value_12
                if value_7:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("Must pass null or function")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l12057_17dacbb60e_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                value_18 = _roots.keep(not (value_17))
                if value_18:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: session permission owner retired")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l12058_96b61e2571_1.get()
                if value_21:
                    try:
                        value_22 = None
                        try:
                            value_24 = local_t2p_l12057_17dacbb60e_0.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_23 = value_25
                        except PortableFault as value_26:
                            value_22 = value_26
                            value_23 = None
                        value_27 = local_t2p_l12059_0e251a421b_2.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(1).value = _storage._store_37f69ecb266d05(value_23._cell(1).value, value_28)
                    finally:
                        _roots.heap.poll()
                else:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l12059_0e251a421b_2.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._read_tag_37f69ecb266d05(value_29, _roots.operands[-1])
                        value_31 = value_30 == 1
                        if value_31:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_32 = local_t2p_l12057_17dacbb60e_0.get()
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        value_36 = len(value_35.cells)
                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                        value_38 = float(value_37)
                                        value_39 = value_38 > 0.0
                                        value_40 = value_39
                                    finally:
                                        _roots.heap.poll()
                                    if not value_40:
                                        break
                                    try:
                                        def value_41():
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l12057_17dacbb60e_0.get()
                                                _roots.operands[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _roots.operands[-1].append(value_43)
                                                value_44 = local_t2p_l12057_17dacbb60e_0.get()
                                                _roots.operands[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _roots.operands[-1].append(value_45)
                                                value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                                                _roots.operands[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _roots.keep(0.0)
                                                if math.isnan(value_48):
                                                    value_48 = 0
                                                elif math.isinf(value_48):
                                                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                                else:
                                                    value_48 = int(value_48)
                                                value_49 = int(value_48) & ((1 << 64) - 1)
                                                if value_49 < 0 or value_49 >= len(value_47.cells):
                                                    raise PortableFault(1, None)
                                                value_50 = value_47.cells[value_49].get()
                                                _roots.operands[-1].append(value_50)
                                                value_51 = _Cell(value_50)
                                                _roots.operands[-1].append(value_51)
                                                value_52 = _Cell(False)
                                                _roots.operands[-1].append(value_52)
                                                value_53 = fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, value_43, value_51, value_52)
                                        value_41()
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
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l12057_17dacbb60e_0.get()
                        _roots.operands[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _roots.operands[-1].append(value_55)
                        value_56 = (value_55._fields[5].get() if value_55._addressed & (1 << 5) else value_55._fields[5])
                        if value_56:
                            try:
                                value_57 = None
                                try:
                                    value_59 = local_t2p_l12057_17dacbb60e_0.get()
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_58 = value_60
                                except PortableFault as value_61:
                                    value_57 = value_61
                                    value_58 = None
                                value_62 = local_t2p_l12059_0e251a421b_2.get()
                                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                if value_57 is not None:
                                    raise value_57
                                value_58._cell(2).value = _storage._store_37f69ecb266d05(value_58._cell(2).value, value_63)
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
            with _roots.heap.statement_context:
                value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131 = False
def fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131(state, local_t2p_l12060_c456310f2c_0, local_t2p_l12061_fe590eebe9_1, local_t2p_l12062_4732a7b3ff_2, local_t2p_l12063_d18b665a0a_3, local_t2p_l12064_58793878c5_4, local_t2p_l12065_8216728361_5) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131"
    global _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_permissions_ts_jsCheckSe_a8f8eca131 = True
    with state._heap.frame(state, (local_t2p_l12060_c456310f2c_0, local_t2p_l12061_fe590eebe9_1, local_t2p_l12062_4732a7b3ff_2, local_t2p_l12063_d18b665a0a_3, local_t2p_l12064_58793878c5_4, local_t2p_l12065_8216728361_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12060_c456310f2c_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: session permission owner retired")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                value_13 = local_t2p_l12060_c456310f2c_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                local_t2p_l12066_a8269a01b2_16 = _roots.bind(_Cell(value_16))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l12066_a8269a01b2_16.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._read_tag_37f69ecb266d05(value_18, _roots.operands[-1])
                value_20 = value_19 == 1
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l12065_8216728361_5.get()
                        _roots.operands[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.invoke()
                        local_t2p_l12067_c4cfd50233_22 = value_22
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l12060_c456310f2c_0.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                        value_27 = value_26
                        if value_26:
                            value_28 = local_t2p_l12067_c4cfd50233_22
                            value_27 = value_28
                        raise _Return(value_27)
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l12060_c456310f2c_0.get()
                                _roots.operands[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l12061_fe590eebe9_1.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l12062_4732a7b3ff_2.get()
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l12063_d18b665a0a_3.get()
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = local_t2p_l12064_58793878c5_4.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l12066_a8269a01b2_16.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                def value_49(capture0, capture1, capture2, capture3, capture4):
                                    def invoke():
                                        return fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb(state, capture0, capture1, capture2, capture3, capture4)
                                    def clone():
                                        value_50 = capture0.get()
                                        value_51 = _storage._copy_37f69ecb266d05(value_50, True)
                                        value_52 = _Cell(value_51)
                                        value_53 = capture1.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = capture2.get()
                                        value_56 = _Cell(value_55)
                                        value_57 = capture3.get()
                                        value_58 = _storage._copy_37f69ecb266d05(value_57, True)
                                        value_59 = _Cell(value_58)
                                        value_60 = capture4.get()
                                        value_61 = _storage._copy_37f69ecb266d05(value_60, True)
                                        value_62 = _Cell(value_61)
                                        return value_49(value_52, value_54, value_56, value_59, value_62)
                                    return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_63 = _roots.keep(value_49(value_38, value_40, value_42, value_45, value_48))
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_35.invoke(value_63)
                                _roots.operands[-1].append(value_64)
                                local_t2p_l12068_967f04668c_64 = _roots.bind(_Cell(value_64))
                            with _roots.heap.statement_context:
                                value_66 = local_t2p_l12060_c456310f2c_0.get()
                                _roots.operands[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _roots.operands[-1].append(value_67)
                                value_68 = (value_67._fields[5].get() if value_67._addressed & (1 << 5) else value_67._fields[5])
                                value_69 = value_68
                                if value_68:
                                    value_70 = local_t2p_l12068_967f04668c_64.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_72)
                                    value_69 = value_73
                                raise _Return(value_69)
                    except _Thrown as value_30:
                        if value_30.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12069_753ca3d9f2_73 = _roots.bind(_Cell(value_30.value))
                                with _roots.heap.statement_context:
                                    value_75 = local_t2p_l12060_c456310f2c_0.get()
                                    _roots.operands[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _roots.operands[-1].append(value_76)
                                    value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                                    _roots.operands[-1].append(value_77)
                                    value_78 = local_t2p_l12069_753ca3d9f2_73.get()
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                    _roots.operands[-1].append(value_79)
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_77.invoke(value_79)
                                with _roots.heap.statement_context:
                                    raise _Return(False)
                        else:
                            raise
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            pass
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5 = False
def fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5(state, local_t2p_l12070_adfced98d4_0, local_t2p_l12071_b754a89d42_1, local_t2p_l12072_18355d10cf_2, local_t2p_l12073_f4b200093e_3, local_t2p_l12074_255db018b3_4) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5"
    global _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5, unit_14928ca5c28c, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_permissions_ts_jsRequest_4c38224ec5 = True
    with state._heap.frame(state, (local_t2p_l12070_adfced98d4_0, local_t2p_l12071_b754a89d42_1, local_t2p_l12072_18355d10cf_2, local_t2p_l12073_f4b200093e_3, local_t2p_l12074_255db018b3_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12070_adfced98d4_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: session permission owner retired")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            try:
                value_12 = local_t2p_l12070_adfced98d4_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                local_t2p_l12075_f522f62f65_15 = _roots.bind(_Cell(value_15))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = local_t2p_l12075_f522f62f65_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                value_19 = value_18 == 1
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l12074_255db018b3_4.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    _roots.operands[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.invoke()
                    value_25 = _roots.keep(not (value_24))
                    value_20 = value_25
                value_26 = value_20
                if not value_20:
                    value_27 = local_t2p_l12070_adfced98d4_0.get()
                    _roots.operands[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                    value_30 = _roots.keep(not (value_29))
                    value_26 = value_30
                if value_26:
                    with _roots.heap.statement_context:
                        raise _Return(False)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_31 = local_t2p_l12074_255db018b3_4.get()
                        value_32 = Type_t2p_rt_electron_permissions_ts_PendingPe_acb0a28d99(value_31, True)
                        local_t2p_l12076_79125056ec_32 = _roots.bind(_Cell(value_32))
                    finally:
                        _roots.heap.poll()
                    value_34 = _roots.keep(local_t2p_l12076_79125056ec_32)
                    value_35 = _roots.keep(value_34)
                local_t2p_l12077_a5a8acc068_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l12070_adfced98d4_0.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l12077_a5a8acc068_35.get()
                _roots.operands[-1].append(value_41)
                value_42 = _roots.keep(value_40.capacity)
                try:
                    value_40.cells.append(_Cell(value_41))
                    value_43 = _roots.keep(len(value_40.cells))
                    value_40.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                    if value_40.capacity != value_42:
                        value_40.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l12070_adfced98d4_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l12077_a5a8acc068_35.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                def value_48(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        return value_48(value_50, value_52)
                    return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221), (state, capture0, capture1,))
                value_53 = _roots.keep(value_48(value_45, value_47))
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14(state, value_54)
                _roots.operands[-1].append(value_55)
                local_t2p_l12078_7bc6080b5c_55 = _roots.bind(_Cell(value_55))
            with _roots.heap.statement_context:
                value_57 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l12070_adfced98d4_0.get()
                            _roots.operands[-1].append(value_59)
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _roots.operands[-1].append(value_60)
                            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                            _roots.operands[-1].append(value_61)
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                            _roots.operands[-1].append(value_63)
                            value_64 = local_t2p_l12071_b754a89d42_1.get()
                            _roots.operands[-1].append(value_64)
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = local_t2p_l12072_18355d10cf_2.get()
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = local_t2p_l12073_f4b200093e_3.get()
                            _roots.operands[-1].append(value_69)
                            value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = local_t2p_l12075_f522f62f65_15.get()
                            _roots.operands[-1].append(value_72)
                            value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _roots.operands[-1].append(value_74)
                            value_75 = local_t2p_l12078_7bc6080b5c_55.get()
                            _roots.operands[-1].append(value_75)
                            value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            def value_78(capture0, capture1, capture2, capture3, capture4):
                                def invoke():
                                    return fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31(state, capture0, capture1, capture2, capture3, capture4)
                                def clone():
                                    value_79 = capture0.get()
                                    value_80 = _storage._copy_37f69ecb266d05(value_79, True)
                                    value_81 = _Cell(value_80)
                                    value_82 = capture1.get()
                                    value_83 = _Cell(value_82)
                                    value_84 = capture2.get()
                                    value_85 = _storage._copy_37f69ecb266d05(value_84, True)
                                    value_86 = _Cell(value_85)
                                    value_87 = capture3.get()
                                    value_88 = _storage._copy_37f69ecb266d05(value_87, True)
                                    value_89 = _Cell(value_88)
                                    value_90 = capture4.get()
                                    value_91 = _storage._copy_37f69ecb266d05(value_90, True)
                                    value_92 = _Cell(value_91)
                                    return value_78(value_81, value_83, value_86, value_89, value_92)
                                return _Function(fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31, invoke, clone, state._function_code(fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_93 = _roots.keep(value_78(value_66, value_68, value_71, value_74, value_77))
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_94 = value_63.invoke(value_93)
                            _roots.operands[-1].append(value_94)
                    except _Thrown as value_58:
                        if value_58.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l12079_9665034257_94 = _roots.bind(_Cell(value_58.value))
                                with _roots.heap.statement_context:
                                    value_96 = local_t2p_l12070_adfced98d4_0.get()
                                    _roots.operands[-1].append(value_96)
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    _roots.operands[-1].append(value_97)
                                    value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                                    _roots.operands[-1].append(value_98)
                                    value_99 = local_t2p_l12079_9665034257_94.get()
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                    _roots.operands[-1].append(value_100)
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_98.invoke(value_100)
                        else:
                            raise
                except BaseException as value_58:
                    value_57 = value_58
                if not isinstance(value_57, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_57):
                            pass
                    except BaseException as value_58:
                        value_57 = value_58
                if value_57 is not None:
                    raise value_57
            with _roots.heap.statement_context:
                raise _Return(True)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92 = False
def fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92(state, local_t2p_l12080_5c18f082a7_0) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92"
    global _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92 = True
    with state._heap.frame(state, (local_t2p_l12080_5c18f082a7_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l12080_5c18f082a7_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(5).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l12080_5c18f082a7_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_12)
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = _storage._store_37f69ecb266d05(value_8._cell(1).value, value_12)
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l12080_5c18f082a7_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_18)
                if value_13 is not None:
                    raise value_13
                value_14._cell(2).value = _storage._store_37f69ecb266d05(value_14._cell(2).value, value_18)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12081_556e7bc4ac_18 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l12081_556e7bc4ac_18
                            value_21 = local_t2p_l12080_5c18f082a7_0.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_20 < value_27
                            value_29 = value_28
                        finally:
                            _roots.heap.poll()
                        if not value_29:
                            break
                        try:
                            try:
                                value_30 = None
                                try:
                                    value_32 = local_t2p_l12080_5c18f082a7_0.get()
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_36 = local_t2p_l12081_556e7bc4ac_18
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
                                    value_39 = value_35.cells[value_38].get()
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_31 = value_40
                                except PortableFault as value_41:
                                    value_30 = value_41
                                    value_31 = None
                                if value_30 is not None:
                                    raise value_30
                                value_31._cell(1).value = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_42 = _roots.keep(None)
                                try:
                                    value_44 = local_t2p_l12080_5c18f082a7_0.get()
                                    _roots.operands[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l12081_556e7bc4ac_18
                                    value_49 = _roots.keep(value_48)
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_47.cells[value_50].get()
                                    _roots.operands[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _roots.operands[-1].append(value_52)
                                    value_43 = value_52
                                except PortableFault as value_53:
                                    value_42 = value_53
                                    value_43 = None
                                value_54 = fn_t2p_rt_electron_permissions_ts_inactive__297b4c2ace(state)
                                _roots.operands[-1].append(value_54)
                                if value_42 is not None:
                                    raise value_42
                                value_43._cell(0).value = value_54
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_55 = local_t2p_l12081_556e7bc4ac_18
                                value_56 = value_55 + 1.0
                                local_t2p_l12081_556e7bc4ac_18 = value_56
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_57 = _roots.keep(None)
                try:
                    value_59 = local_t2p_l12080_5c18f082a7_0.get()
                    _roots.operands[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _roots.operands[-1].append(value_60)
                    value_58 = value_60
                except PortableFault as value_61:
                    value_57 = value_61
                    value_58 = None
                with _roots.heap.scope_context:
                    try:
                        value_62 = _Vector([], 0)
                        local_t2p_l12082_0d8a8b1902_62 = _roots.bind(_Cell(value_62))
                    finally:
                        _roots.heap.poll()
                    value_64 = _roots.keep(local_t2p_l12082_0d8a8b1902_62)
                    value_65 = _roots.keep(value_64)
                if value_57 is not None:
                    raise value_57
                value_58._cell(4).value = value_65
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533(state) -> bool:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_afadf38533"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f(state, local_t2p_l12083_e8ff3cc9ef_0) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_f9216d1e2f"
    with state._heap.frame(state, (local_t2p_l12083_e8ff3cc9ef_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a(state, local_t2p_l12084_ae0044f993_0) -> None:
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a"
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c8882ce3a = True
    with state._heap.frame(state, (local_t2p_l12084_ae0044f993_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: permission exceptions require the main process error reporter")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb(state, local_t2p_l12085_ccbb85bdf7_0, local_t2p_l12086_252429e072_1, local_t2p_l12087_c230c98132_2, local_t2p_l12088_28285f84dd_3, local_t2p_l12089_63b5f699b7_4):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb"
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_8c4d1de2bb = True
    with state._heap.frame(state, (local_t2p_l12085_ccbb85bdf7_0, local_t2p_l12086_252429e072_1, local_t2p_l12087_c230c98132_2, local_t2p_l12088_28285f84dd_3, local_t2p_l12089_63b5f699b7_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12089_63b5f699b7_4.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l12089_63b5f699b7_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l12085_ccbb85bdf7_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l12086_252429e072_1.get()
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l12087_c230c98132_2.get()
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l12088_28285f84dd_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _roots.keep(_Vector([value_14, value_18, value_22, value_25], 4))
                        local_t2p_l12090_11c9138326_26 = _roots.bind(_Cell(value_26))
                    value_28 = _roots.keep(local_t2p_l12090_11c9138326_26)
                    value_29 = _roots.keep(value_28)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_8, value_11, value_30)
                _roots.operands[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221 = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221(state, local_t2p_l12091_d1162f8e3a_0, local_t2p_l12092_37a853302f_1, local_t2p_l12093_c3421cfa0b_2):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221"
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_34cbfac221 = True
    with state._heap.frame(state, (local_t2p_l12091_d1162f8e3a_0, local_t2p_l12092_37a853302f_1, local_t2p_l12093_c3421cfa0b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12093_c3421cfa0b_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(0.0)
                _roots.operands[-1].append(value_6)
                value_7 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                local_t2p_l12094_5b90b1b929_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l12091_d1162f8e3a_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l12092_37a853302f_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l12094_5b90b1b929_9
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_permissions_ts_finish_10_2db62a57ac(state, value_12, value_14, value_16)
            with _roots.heap.statement_context:
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31 = False
def fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31(state, local_t2p_l12095_ce504094f3_0, local_t2p_l12096_da9b035a14_1, local_t2p_l12097_2c7038192e_2, local_t2p_l12098_d50b0d711d_3, local_t2p_l12099_c77b70bf96_4):
    "Generated function: fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31"
    global _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_permissions_ts_t2p_stati_2709eb4a31 = True
    with state._heap.frame(state, (local_t2p_l12095_ce504094f3_0, local_t2p_l12096_da9b035a14_1, local_t2p_l12097_2c7038192e_2, local_t2p_l12098_d50b0d711d_3, local_t2p_l12099_c77b70bf96_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l12098_d50b0d711d_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l12098_d50b0d711d_3.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l12095_ce504094f3_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l12096_da9b035a14_1.get()
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l12099_c77b70bf96_4.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l12097_2c7038192e_2.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_14, value_18, value_21, value_24], 4))
                        local_t2p_l12100_836f150e5f_25 = _roots.bind(_Cell(value_25))
                    value_27 = _roots.keep(local_t2p_l12100_836f150e5f_25)
                    value_28 = _roots.keep(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_8, value_11, value_29)
                _roots.operands[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            return None
        except _Return as returned:
            return returned.value
