# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_media_preferences_ts_JsM_6082fdc2e2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436353634363936313566373037323635363636353732363536653633363537333566373437335f73346137333464363536343639363134313633363336353733373334383666373337343566333433353331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(0)

    @property
    def _slot_ask_2f2fc7f2e9(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_media_preferences_ts_JsM_d984558836(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566366436353634363936313566373037323635363636353732363536653633363537333566373437335f733461373334643635363436393631353037323635363636353732363536653633363537333566333533363338"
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

def fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        def value_1():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_media_preferences_ts_JsM_6082fdc2e2(value_2, value_4, value_6))
                        local_t2p_l12429_53ba36c049_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l12429_53ba36c049_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10 = False
def fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10(state, local_t2p_l12430_fd50bd423d_0, local_t2p_l12431_e83cb0cf06_1, local_t2p_l12432_b8973b5d58_2, local_t2p_l12433_a1bbe29c70_3):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10, unit_232313f05355, unit_314b80af8b0c, unit_6ec0dbd18efc, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10 = True
    with state._heap.frame(state, (local_t2p_l12430_fd50bd423d_0, local_t2p_l12431_e83cb0cf06_1, local_t2p_l12432_b8973b5d58_2, local_t2p_l12433_a1bbe29c70_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12431_e83cb0cf06_1.get()
                value_6 = value_5 != "getMediaAccessStatus"
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l12431_e83cb0cf06_1.get()
                    value_9 = value_8 != "askForMediaAccess"
                    value_7 = value_9
                if value_7:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l12431_e83cb0cf06_1.get()
                        value_11 = "t2p: systemPreferences." + value_10
                        value_12 = value_11 + " requires its native operation"
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l12433_a1bbe29c70_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(0.0)
                _roots.operands[-1].append(value_17)
                value_18 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(False)
                _roots.operands[-1].append(value_20)
                value_21 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_19, value_20)
                local_t2p_l12434_6ca6f93841_21 = value_21
            with _roots.heap.statement_context:
                value_23 = local_t2p_l12432_b8973b5d58_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l12430_fd50bd423d_0.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_30)
                value_32 = _roots.keep(not (value_31))
                if value_32:
                    with _roots.heap.statement_context:
                        value_33 = _Cell("Illegal invocation: Function must be called on an object of type SystemPreferences")
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_33)
                        _roots.operands[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = local_t2p_l12430_fd50bd423d_0.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                value_38 = _roots.keep(not (value_37))
                if value_38:
                    with _roots.heap.statement_context:
                        value_39 = _Cell("t2p: system preferences owner retired")
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_39)
                        _roots.operands[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l12431_e83cb0cf06_1.get()
                value_42 = value_41 == "askForMediaAccess"
                if value_42:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l12434_6ca6f93841_21
                        value_44 = value_43 == "microphone"
                        value_45 = value_44
                        if not value_44:
                            value_46 = local_t2p_l12434_6ca6f93841_21
                            value_47 = value_46 == "camera"
                            value_45 = value_47
                        if value_45:
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l12430_fd50bd423d_0.get()
                                _roots.operands[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                _roots.operands[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                _roots.operands[-1].append(value_52)
                                value_53 = local_t2p_l12434_6ca6f93841_21
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_52.invoke(value_53)
                                _roots.operands[-1].append(value_54)
                                _roots.operands[0].append(value_54)
                                return value_54
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell("Invalid media type")
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_56, value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_4201d4c04a(state, value_59)
                        _roots.operands[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                else:
                    pass
            with _roots.heap.statement_context:
                value_61 = local_t2p_l12434_6ca6f93841_21
                value_62 = value_61 != "microphone"
                value_63 = value_62
                if value_62:
                    value_64 = local_t2p_l12434_6ca6f93841_21
                    value_65 = value_64 != "camera"
                    value_63 = value_65
                value_66 = value_63
                if value_63:
                    value_67 = local_t2p_l12434_6ca6f93841_21
                    value_68 = value_67 != "screen"
                    value_66 = value_68
                if value_66:
                    with _roots.heap.statement_context:
                        value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell("Invalid media type")
                        _roots.operands[-1].append(value_71)
                        value_72 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_70, value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_73)
                        _roots.operands[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l12430_fd50bd423d_0.get()
                _roots.operands[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _roots.operands[-1].append(value_76)
                value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                _roots.operands[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _roots.operands[-1].append(value_78)
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l12434_6ca6f93841_21
                if value_79 is None:
                    raise PortableFault(1, None)
                value_81 = value_79.invoke(value_80)
                local_t2p_l12435_e9c0769f36_81 = value_81
            with _roots.heap.statement_context:
                value_83 = local_t2p_l12435_e9c0769f36_81
                value_84 = value_83 == "not-determined"
                value_85 = value_84
                if not value_84:
                    value_86 = local_t2p_l12435_e9c0769f36_81
                    value_87 = value_86 == "granted"
                    value_85 = value_87
                value_88 = value_85
                if not value_85:
                    value_89 = local_t2p_l12435_e9c0769f36_81
                    value_90 = value_89 == "denied"
                    value_88 = value_90
                value_91 = value_88
                if not value_88:
                    value_92 = local_t2p_l12435_e9c0769f36_81
                    value_93 = value_92 == "restricted"
                    value_91 = value_93
                value_94 = value_91
                if not value_91:
                    value_95 = local_t2p_l12435_e9c0769f36_81
                    value_96 = value_95 == "unknown"
                    value_94 = value_96
                if value_94:
                    with _roots.heap.statement_context:
                        value_97 = local_t2p_l12435_e9c0769f36_81
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_98)
                        _roots.operands[-1].append(value_99)
                        _roots.operands[0].append(value_99)
                        return value_99
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = _Cell("t2p: invalid native media authorization status")
                _roots.operands[-1].append(value_100)
                value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_100)
                _roots.operands[-1].append(value_101)
                _roots.operands[0].append(value_101)
                return value_101
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2 = False
def fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2(state, local_t2p_l12436_b9d79a5c19_0):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2, unit_14928ca5c28c, unit_232313f05355, unit_6ec0dbd18efc, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_c4bab096e2 = True
    with state._heap.frame(state, (local_t2p_l12436_b9d79a5c19_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12436_b9d79a5c19_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l12437_5a3f726520_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l12437_5a3f726520_9.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_13, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(Type_t2p_rt_electron_media_preferences_ts_JsM_d984558836(value_18, value_19, True))
                        local_t2p_l12438_393f4764df_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l12438_393f4764df_20)
                    value_23 = _roots.keep(value_22)
                local_t2p_l12439_9655582107_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                value_25 = local_t2p_l12439_9655582107_23.get()
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                _roots.operands[-1].append(value_27)
                value_28 = _storage._read_tag_37f69ecb266d05(value_27, _roots.operands[-1])
                value_29 = value_28 == 6
                if value_29:
                    try:
                        value_30 = None
                        try:
                            value_32 = local_t2p_l12439_9655582107_23.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                            if value_34.tag != 6:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_31 = value_36
                        except PortableFault as value_37:
                            value_30 = value_37
                            value_31 = None
                        if value_30 is not None:
                            raise value_30
                        value_31._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = _Cell("SystemPreferences.prototype.constructor")
                _roots.operands[-1].append(value_38)
                def value_39():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_39()
                    return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026), (state, ))
                value_40 = _roots.keep(value_39())
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_38, value_41)
                _roots.operands[-1].append(value_42)
                local_t2p_l12440_7f160c68da_42 = _roots.bind(_Cell(value_42))
            with _roots.heap.statement_context:
                value_44 = local_t2p_l12437_5a3f726520_9.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("constructor")
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l12440_7f160c68da_42.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(False)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(True)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(True)
                _roots.operands[-1].append(value_53)
                value_54 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_46, value_47, value_50, value_51, value_52, value_53)
            with _roots.heap.statement_context:
                value_55 = local_t2p_l12440_7f160c68da_42.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell("prototype")
                _roots.operands[-1].append(value_58)
                value_59 = local_t2p_l12437_5a3f726520_9.get()
                _roots.operands[-1].append(value_59)
                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(False)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(True)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(False)
                _roots.operands[-1].append(value_64)
                value_65 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_57, value_58, value_61, value_62, value_63, value_64)
            with _roots.heap.statement_context:
                value_66 = local_t2p_l12439_9655582107_23.get()
                _roots.operands[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _roots.operands[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _roots.operands[-1].append(value_68)
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("SystemPreferences.instance")
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l12439_9655582107_23.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                def value_74(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381(state, capture0, _Cell(argument1))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        return value_74(value_76)
                    return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381), (state, capture0,))
                value_77 = _roots.keep(value_74(value_73))
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_70, value_71, value_78)
            try:
                value_80 = local_t2p_l12439_9655582107_23.get()
                _roots.operands[0].append(value_80)
                return value_80
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52 = False
def fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52(state, local_t2p_l12441_7cd8a1a8d6_0, local_t2p_l12442_2173a4d045_1) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_media_preferences_ts_jsM_3f6f55ea52 = True
    with state._heap.frame(state, (local_t2p_l12441_7cd8a1a8d6_0, local_t2p_l12442_2173a4d045_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12441_7cd8a1a8d6_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: cannot bind retired media preferences")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l12441_7cd8a1a8d6_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l12442_2173a4d045_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(1).value = value_14
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca(state, local_t2p_l12443_3f6f5d82b0_0):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_jsM_8b5a0fc3ca"
    with state._heap.frame(state, (local_t2p_l12443_3f6f5d82b0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12443_3f6f5d82b0_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    with _roots.heap.statement_context:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541), (state, ))
                        value_7 = _roots.keep(value_6())
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l12443_3f6f5d82b0_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(2).value = False
            finally:
                _roots.heap.poll()
            try:
                value_13 = local_t2p_l12443_3f6f5d82b0_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                local_t2p_l12444_925e7fdf58_15 = _roots.bind(_Cell(value_15))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_17 = _roots.keep(None)
                try:
                    value_19 = local_t2p_l12443_3f6f5d82b0_0.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = fn_t2p_rt_electron_media_preferences_ts_abs_e4b6af5e20(state)
                _roots.operands[-1].append(value_22)
                if value_17 is not None:
                    raise value_17
                value_18._cell(1).value = value_22
            with _roots.heap.statement_context:
                value_23 = local_t2p_l12444_925e7fdf58_15.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                def value_25(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d(state, capture0)
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        return value_25(value_27)
                    return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d), (state, capture0,))
                value_28 = _roots.keep(value_25(value_24))
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50(state, local_t2p_l12445_cfc0cbe59e_0) -> str:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_eb32029a50 = True
    with state._heap.frame(state, (local_t2p_l12445_cfc0cbe59e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: media status requires its desktop provider")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563(state, local_t2p_l12446_202e5cef86_0):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_209d955563 = True
    with state._heap.frame(state, (local_t2p_l12446_202e5cef86_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: media authorization requires its desktop provider")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641(state) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_261ea52641"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026(state, local_t2p_l12447_ca7dc6d30a_0, local_t2p_l12448_8e60ccfc2d_1, local_t2p_l12449_10abb15668_2, local_t2p_l12450_64a7577c1c_3):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_1451753026 = True
    with state._heap.frame(state, (local_t2p_l12447_ca7dc6d30a_0, local_t2p_l12448_8e60ccfc2d_1, local_t2p_l12449_10abb15668_2, local_t2p_l12450_64a7577c1c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p: SystemPreferences construction needs its native template")
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f(state, local_t2p_l12451_acd2783ec8_0, local_t2p_l12452_e3d8452cc6_1, local_t2p_l12453_d23b288a76_2, local_t2p_l12454_d2e4b90061_3, local_t2p_l12455_61dfa71413_4, local_t2p_l12456_150aacebd2_5):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f"
    with state._heap.frame(state, (local_t2p_l12451_acd2783ec8_0, local_t2p_l12452_e3d8452cc6_1, local_t2p_l12453_d23b288a76_2, local_t2p_l12454_d2e4b90061_3, local_t2p_l12455_61dfa71413_4, local_t2p_l12456_150aacebd2_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l12451_acd2783ec8_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l12452_e3d8452cc6_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l12455_61dfa71413_4.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l12456_150aacebd2_5.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_media_preferences_ts_inv_d0e1d23b10(state, value_8, value_10, value_13, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381 = False
def fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381(state, local_t2p_l12457_8825370a68_0, local_t2p_l12458_0f606adec2_1):
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381"
    global _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_media_preferences_ts_t2p_3f0d97b381 = True
    with state._heap.frame(state, (local_t2p_l12457_8825370a68_0, local_t2p_l12458_0f606adec2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12458_0f606adec2_1.get()
                value_4 = "SystemPreferences.instance." + value_3
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l12457_8825370a68_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l12458_0f606adec2_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f, invoke, clone, state._function_code(fn_t2p_rt_electron_media_preferences_ts_t2p_bda3cb924f), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_5, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541(state) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_862abba541"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d(state, local_t2p_l12459_a3c9a4f697_0) -> None:
    "Generated function: fn_t2p_rt_electron_media_preferences_ts_t2p_aa122cff4d"
    with state._heap.frame(state, (local_t2p_l12459_a3c9a4f697_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12459_a3c9a4f697_0.get()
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
