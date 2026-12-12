# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566363636353734363336383566373437335f7334613733353037323666373436663633366636633532363537303663373935303663363136653566333533313335"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_mode_e642b12901(self):
        return self._cell(0)

    @property
    def _slot_head_9f2e6d33a3(self):
        return self._cell(1)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_fetch_ts_JsProt_7d78f2247f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566363636353734363336383566373437335f73346137333530373236663734366636333666366334383734373437303566333533393334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_request_1f58b9145b(self):
        return self._cell(0)

    @property
    def _slot_response_a9f4b3d22a(self):
        return self._cell(1)

    @property
    def _slot_relay_682fbae20f(self):
        return self._cell(2)

    @property
    def _slot_finish_42af43e361(self):
        return self._cell(3)

    @property
    def _slot_report_845e918313(self):
        return self._cell(4)

_linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8 = False
def fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, local_t2p_l11591_79298681d6_0, local_t2p_l11592_f0100946c0_1):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8, unit_232313f05355, unit_8216e04c66d9, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8 = True
    with state._heap.frame(state, (local_t2p_l11591_79298681d6_0, local_t2p_l11592_f0100946c0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11592_f0100946c0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 4
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l11591_79298681d6_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("String")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        with _roots.heap.scope_context:
                            try:
                                value_14 = local_t2p_l11592_f0100946c0_1.get()
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                value_16 = _Cell(value_15)
                                value_17 = _Vector([value_16], 1)
                                local_t2p_l11593_fd3017cd41_17 = _roots.bind(_Cell(value_17))
                            finally:
                                _roots.heap.poll()
                            value_19 = _roots.keep(local_t2p_l11593_fd3017cd41_17)
                            value_20 = _roots.keep(value_19)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_11, value_13, value_21)
                        _roots.operands[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11594_4bcd150dbe_22 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l11594_4bcd150dbe_22
                            value_25 = local_t2p_l11592_f0100946c0_1.get()
                            if value_25.tag != 4:
                                raise PortableFault(1, None)
                            value_26 = value_25._read(0)
                            value_27 = len(value_26.encode('utf-16-le')) // 2
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            _roots.heap.poll()
                        if not value_31:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l11592_f0100946c0_1.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell("charCodeAt")
                                _roots.operands[-1].append(value_35)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_36 = local_t2p_l11594_4bcd150dbe_22
                                        value_37 = _Cell(value_36)
                                        _roots.operands[-1].append(value_37)
                                        value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_37)
                                        _roots.operands[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _roots.operands[-1].append(value_39)
                                        value_40 = _roots.keep(_Vector([value_39], 1))
                                        local_t2p_l11595_6d5ae59638_40 = _roots.bind(_Cell(value_40))
                                    value_42 = _roots.keep(local_t2p_l11595_6d5ae59638_40)
                                    value_43 = _roots.keep(value_42)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_34, value_35, value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_46)
                                value_48 = value_47 > 255.0
                                if value_48:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l11592_f0100946c0_1.get()
                                            _roots.operands[-1].append(value_49)
                                            if value_49.tag != 4:
                                                raise PortableFault(1, None)
                                            value_50 = value_49._read(0)
                                            value_51 = _Cell(value_50)
                                            _roots.operands[-1].append(value_51)
                                            value_52 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_51)
                                            _roots.operands[-1].append(value_52)
                                            local_t2p_l11596_3dcda3a6a6_52 = _roots.bind(_Cell(value_52))
                                        with _roots.heap.statement_context:
                                            value_54 = local_t2p_l11596_3dcda3a6a6_52.get()
                                            _roots.operands[-1].append(value_54)
                                            if value_54 is None:
                                                raise PortableFault(1, None)
                                            value_55 = value_54.get()
                                            _roots.operands[-1].append(value_55)
                                            value_56 = _roots.keep(0.0)
                                            if math.isnan(value_56):
                                                value_56 = 0
                                            elif math.isinf(value_56):
                                                value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                            else:
                                                value_56 = int(value_56)
                                            value_57 = int(value_56) & ((1 << 64) - 1)
                                            value_58 = local_t2p_l11596_3dcda3a6a6_52.get()
                                            _roots.operands[-1].append(value_58)
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            _roots.operands[-1].append(value_59)
                                            value_60 = _roots.keep(len(value_59.cells))
                                            value_61 = int(value_60) & ((1 << 64) - 1)
                                            value_62 = float(value_61)
                                            value_63 = _roots.keep(value_62)
                                            if math.isnan(value_63):
                                                value_63 = 0
                                            elif math.isinf(value_63):
                                                value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                            else:
                                                value_63 = int(value_63)
                                            value_64 = int(value_63) & ((1 << 64) - 1)
                                            if value_57 < 0 or value_64 < value_57 or value_64 > len(value_55.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_65 = _roots.keep(bytearray())
                                            for value_66 in range(value_57, value_64):
                                                value_67 = _roots.keep(value_55.cells[value_66].get())
                                                if not (0 <= value_67 <= 65535) or int(value_67) != value_67:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_68 = _roots.keep(int(value_67))
                                                value_65.append(value_68 & 255)
                                                value_65.append(value_68 >> 8)
                                            try:
                                                value_69 = value_65.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_70 = _Cell(value_69)
                                            _roots.operands[-1].append(value_70)
                                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_70)
                                            _roots.operands[-1].append(value_71)
                                            _roots.operands[0].append(value_71)
                                            return value_71
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_72 = local_t2p_l11594_4bcd150dbe_22
                                value_73 = value_72 + 1.0
                                local_t2p_l11594_4bcd150dbe_22 = value_73
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_74 = local_t2p_l11592_f0100946c0_1.get()
                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1 = False
def fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, local_t2p_l11597_4b6afee4b5_0, local_t2p_l11598_df3ece8490_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1 = True
    with state._heap.frame(state, (local_t2p_l11597_4b6afee4b5_0, local_t2p_l11598_df3ece8490_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11597_4b6afee4b5_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l11599_f7aee8739b_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l11599_f7aee8739b_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_10, value_11)
                local_t2p_l11600_e9f8bfd370_12 = value_12
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_14 = local_t2p_l11600_e9f8bfd370_12
                        value_15 = value_14 >= 0.0
                        value_16 = value_15
                    finally:
                        _roots.heap.poll()
                    if not value_16:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_17 = local_t2p_l11599_f7aee8739b_6.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l11600_e9f8bfd370_12
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_19, value_21)
                                _roots.operands[-1].append(value_22)
                                local_t2p_l11601_25d35540ed_22 = _roots.bind(_Cell(value_22))
                            with _roots.heap.statement_context:
                                value_24 = _roots.keep(None)
                                try:
                                    try:
                                        def value_26():
                                            nonlocal local_t2p_l11600_e9f8bfd370_12
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l11598_df3ece8490_1.get()
                                                _roots.operands[-1].append(value_27)
                                                value_28 = local_t2p_l11601_25d35540ed_22.get()
                                                _roots.operands[-1].append(value_28)
                                                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                                _roots.operands[-1].append(value_29)
                                                if value_27 is None:
                                                    raise PortableFault(1, None)
                                                value_30 = value_27.invoke(value_29)
                                        value_26()
                                    except _Thrown as value_25:
                                        if value_25.type_key == "_exception_37f69ecb266d05":
                                            with _roots.heap.scope_context:
                                                local_t2p_l11602_8155efdee5_30 = _roots.bind(_Cell(value_25.value))
                                                with _roots.heap.statement_context:
                                                    value_32 = _roots.keep(None)
                                                    try:
                                                        try:
                                                            def value_34():
                                                                nonlocal local_t2p_l11600_e9f8bfd370_12
                                                                with _roots.heap.statement_context:
                                                                    value_35 = local_t2p_l11599_f7aee8739b_6.get()
                                                                    _roots.operands[-1].append(value_35)
                                                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                                                    _roots.operands[-1].append(value_36)
                                                                    value_37 = _Cell(value_36)
                                                                    _roots.operands[-1].append(value_37)
                                                                    value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_37)
                                                            value_34()
                                                        except _Thrown as value_33:
                                                            if value_33.type_key == "_exception_37f69ecb266d05":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l11603_3d341bdf7e_38 = _roots.bind(_Cell(value_33.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_33:
                                                        value_32 = value_33
                                                    if not isinstance(value_32, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_32):
                                                                pass
                                                        except BaseException as value_33:
                                                            value_32 = value_33
                                                    if value_32 is not None:
                                                        raise value_32
                                                with _roots.heap.statement_context:
                                                    value_40 = local_t2p_l11602_8155efdee5_30.get()
                                                    _roots.operands[-1].append(value_40)
                                                    value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                                    _roots.operands[-1].append(value_41)
                                                    value_42 = _Cell(value_41)
                                                    _roots.operands[-1].append(value_42)
                                                    value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_42)
                                                    _roots.operands[-1].append(value_43)
                                        else:
                                            raise
                                except BaseException as value_25:
                                    value_24 = value_25
                                if not isinstance(value_24, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_24):
                                            pass
                                    except BaseException as value_25:
                                        value_24 = value_25
                                if value_24 is not None:
                                    raise value_24
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l11599_f7aee8739b_6.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l11600_e9f8bfd370_12
                                value_48 = value_47 + 1.0
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_46, value_49)
                                local_t2p_l11600_e9f8bfd370_12 = value_50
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, local_t2p_l11604_51a86e159b_0, local_t2p_l11605_ce16c134dc_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24"
    with state._heap.frame(state, (local_t2p_l11604_51a86e159b_0, local_t2p_l11605_ce16c134dc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11604_51a86e159b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11605_ce16c134dc_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a(state, capture0, _Cell(argument1))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, value_5, value_13)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a = False
def fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a(state, local_t2p_l11606_35883c52c4_0, local_t2p_l11607_abcddd1431_1):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a = True
    with state._heap.frame(state, (local_t2p_l11606_35883c52c4_0, local_t2p_l11607_abcddd1431_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("uploadData")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l11608_9a09ee9ac1_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l11608_9a09ee9ac1_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: Electron protocol uploads need original byte/stream ownership")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l11606_35883c52c4_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("Headers")
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l11609_4123ec8c58_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l11609_4123ec8c58_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_20, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l11610_966cbca17d_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell("headers")
                _roots.operands[-1].append(value_31)
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_33)
                if value_34:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l11606_35883c52c4_0.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("Object")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            local_t2p_l11611_2fc12cbc69_39 = _roots.bind(_Cell(value_39))
                        with _roots.heap.statement_context:
                            value_41 = local_t2p_l11611_2fc12cbc69_39.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell("entries")
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                            _roots.operands[-1].append(value_45)
                            local_t2p_l11612_8d3c84848f_45 = _roots.bind(_Cell(value_45))
                        with _roots.heap.statement_context:
                            value_47 = local_t2p_l11612_8d3c84848f_45.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = local_t2p_l11611_2fc12cbc69_39.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_53 = local_t2p_l11607_abcddd1431_1.get()
                                    _roots.operands[-1].append(value_53)
                                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell("headers")
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_55, value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _roots.keep(_Vector([value_58], 1))
                                    local_t2p_l11613_abc1bf6526_59 = _roots.bind(_Cell(value_59))
                                value_61 = _roots.keep(local_t2p_l11613_abc1bf6526_59)
                                value_62 = _roots.keep(value_61)
                            value_63 = _Cell(value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_49, value_52, value_63)
                            _roots.operands[-1].append(value_64)
                            local_t2p_l11614_862d73f522_64 = _roots.bind(_Cell(value_64))
                        with _roots.heap.statement_context:
                            value_66 = local_t2p_l11614_862d73f522_64.get()
                            _roots.operands[-1].append(value_66)
                            value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = local_t2p_l11606_35883c52c4_0.get()
                            _roots.operands[-1].append(value_69)
                            value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _roots.operands[-1].append(value_71)
                            value_72 = local_t2p_l11610_966cbca17d_26.get()
                            _roots.operands[-1].append(value_72)
                            value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                            _roots.operands[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _roots.operands[-1].append(value_74)
                            def value_75(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_76 = capture0.get()
                                    value_77 = _storage._copy_37f69ecb266d05(value_76, True)
                                    value_78 = _Cell(value_77)
                                    value_79 = capture1.get()
                                    value_80 = _storage._copy_37f69ecb266d05(value_79, True)
                                    value_81 = _Cell(value_80)
                                    return value_75(value_78, value_81)
                                return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342), (state, capture0, capture1,))
                            value_82 = _roots.keep(value_75(value_71, value_74))
                            value_83 = _Cell(value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, value_68, value_83)
                else:
                    pass
            with _roots.heap.statement_context:
                value_85 = local_t2p_l11610_966cbca17d_26.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell("get")
                _roots.operands[-1].append(value_88)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_89 = _Cell("origin")
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = _roots.keep(_Vector([value_91], 1))
                        local_t2p_l11615_47da82c92a_92 = _roots.bind(_Cell(value_92))
                    value_94 = _roots.keep(local_t2p_l11615_47da82c92a_92)
                    value_95 = _roots.keep(value_94)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_87, value_88, value_96)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("null")
                _roots.operands[-1].append(value_99)
                value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_98, value_101)
                if value_102:
                    with _roots.heap.statement_context:
                        value_103 = local_t2p_l11610_966cbca17d_26.get()
                        _roots.operands[-1].append(value_103)
                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                        _roots.operands[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        value_106 = _Cell("delete")
                        _roots.operands[-1].append(value_106)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_107 = _Cell("origin")
                                _roots.operands[-1].append(value_107)
                                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = _roots.keep(_Vector([value_109], 1))
                                local_t2p_l11616_b650da4f33_110 = _roots.bind(_Cell(value_110))
                            value_112 = _roots.keep(local_t2p_l11616_b650da4f33_110)
                            value_113 = _roots.keep(value_112)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_105, value_106, value_114)
                        _roots.operands[-1].append(value_115)
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l11606_35883c52c4_0.get()
                _roots.operands[-1].append(value_116)
                value_117 = _storage._copy_37f69ecb266d05(value_116, False)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell(value_117)
                _roots.operands[-1].append(value_118)
                value_119 = _Cell("Request")
                _roots.operands[-1].append(value_119)
                value_120 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_118, value_119)
                _roots.operands[-1].append(value_120)
                local_t2p_l11617_eed13ca290_120 = _roots.bind(_Cell(value_120))
            with _roots.heap.statement_context:
                value_122 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_122)
                value_123 = _storage._copy_37f69ecb266d05(value_122, False)
                _roots.operands[-1].append(value_123)
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell("url")
                _roots.operands[-1].append(value_125)
                value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_124, value_125)
                _roots.operands[-1].append(value_126)
                local_t2p_l11618_cac44b75ff_126 = _roots.bind(_Cell(value_126))
            with _roots.heap.statement_context:
                value_128 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_128)
                local_t2p_l11619_9d6db32317_128 = _roots.bind(_Cell(value_128))
            with _roots.heap.statement_context:
                value_130 = local_t2p_l11619_9d6db32317_128.get()
                _roots.operands[-1].append(value_130)
                value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = _Cell("headers")
                _roots.operands[-1].append(value_133)
                value_134 = local_t2p_l11610_966cbca17d_26.get()
                _roots.operands[-1].append(value_134)
                value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_132, value_133, value_136)
            with _roots.heap.statement_context:
                value_138 = local_t2p_l11619_9d6db32317_128.get()
                _roots.operands[-1].append(value_138)
                value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                value_141 = _Cell("method")
                _roots.operands[-1].append(value_141)
                value_142 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_142)
                value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(value_143)
                _roots.operands[-1].append(value_144)
                value_145 = _Cell("method")
                _roots.operands[-1].append(value_145)
                value_146 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_144, value_145)
                _roots.operands[-1].append(value_146)
                value_147 = _Cell(value_146)
                _roots.operands[-1].append(value_147)
                value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_140, value_141, value_147)
            with _roots.heap.statement_context:
                value_149 = local_t2p_l11619_9d6db32317_128.get()
                _roots.operands[-1].append(value_149)
                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell("referrer")
                _roots.operands[-1].append(value_152)
                value_153 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_153)
                value_154 = _storage._copy_37f69ecb266d05(value_153, False)
                _roots.operands[-1].append(value_154)
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = _Cell("referrer")
                _roots.operands[-1].append(value_156)
                value_157 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_155, value_156)
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_151, value_152, value_158)
            with _roots.heap.statement_context:
                value_160 = local_t2p_l11619_9d6db32317_128.get()
                _roots.operands[-1].append(value_160)
                value_161 = _storage._copy_37f69ecb266d05(value_160, False)
                _roots.operands[-1].append(value_161)
                value_162 = _Cell(value_161)
                _roots.operands[-1].append(value_162)
                value_163 = _Cell("body")
                _roots.operands[-1].append(value_163)
                value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_164)
                value_165 = _Cell(value_164)
                _roots.operands[-1].append(value_165)
                value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_162, value_163, value_165)
            with _roots.heap.statement_context:
                value_167 = local_t2p_l11619_9d6db32317_128.get()
                _roots.operands[-1].append(value_167)
                value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = _Cell("duplex")
                _roots.operands[-1].append(value_170)
                value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_171)
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_169, value_170, value_172)
            with _roots.heap.statement_context:
                value_174 = local_t2p_l11617_eed13ca290_120.get()
                _roots.operands[-1].append(value_174)
                value_175 = _storage._copy_37f69ecb266d05(value_174, False)
                _roots.operands[-1].append(value_175)
                value_176 = _Cell(value_175)
                _roots.operands[-1].append(value_176)
                with _roots.heap.scope_context:
                    try:
                        value_177 = local_t2p_l11618_cac44b75ff_126.get()
                        value_178 = _storage._copy_37f69ecb266d05(value_177, False)
                        value_179 = _Cell(value_178)
                        value_180 = local_t2p_l11619_9d6db32317_128.get()
                        value_181 = _storage._copy_37f69ecb266d05(value_180, False)
                        value_182 = _Cell(value_181)
                        value_183 = _Vector([value_179, value_182], 2)
                        local_t2p_l11620_2c62319afb_183 = _roots.bind(_Cell(value_183))
                    finally:
                        _roots.heap.poll()
                    value_185 = _roots.keep(local_t2p_l11620_2c62319afb_183)
                    value_186 = _roots.keep(value_185)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_176, value_187)
                _roots.operands[-1].append(value_188)
                local_t2p_l11621_255afd0dfd_188 = _roots.bind(_Cell(value_188))
            with _roots.heap.statement_context:
                value_190 = local_t2p_l11607_abcddd1431_1.get()
                _roots.operands[-1].append(value_190)
                value_191 = _storage._copy_37f69ecb266d05(value_190, False)
                _roots.operands[-1].append(value_191)
                value_192 = _Cell(value_191)
                _roots.operands[-1].append(value_192)
                value_193 = _Cell("initiatorOrigin")
                _roots.operands[-1].append(value_193)
                value_194 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_192, value_193)
                _roots.operands[-1].append(value_194)
                value_195 = value_194.tag
                value_196 = value_195 != 0
                if value_196:
                    with _roots.heap.statement_context:
                        value_197 = local_t2p_l11621_255afd0dfd_188.get()
                        _roots.operands[-1].append(value_197)
                        value_198 = _storage._copy_37f69ecb266d05(value_197, False)
                        _roots.operands[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _roots.operands[-1].append(value_199)
                        value_200 = _Cell("initiatorOrigin")
                        _roots.operands[-1].append(value_200)
                        value_201 = local_t2p_l11607_abcddd1431_1.get()
                        _roots.operands[-1].append(value_201)
                        value_202 = _storage._copy_37f69ecb266d05(value_201, False)
                        _roots.operands[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _roots.operands[-1].append(value_203)
                        value_204 = _Cell("initiatorOrigin")
                        _roots.operands[-1].append(value_204)
                        value_205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_203, value_204)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _roots.operands[-1].append(value_206)
                        value_207 = _Cell(True)
                        _roots.operands[-1].append(value_207)
                        value_208 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetMode_38981____5adff4e9d6(state, value_199, value_200, value_206, value_207)
                else:
                    pass
            try:
                value_209 = local_t2p_l11621_255afd0dfd_188.get()
                value_210 = _storage._copy_37f69ecb266d05(value_209, False)
                _roots.operands[0].append(value_210)
                return value_210
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b = False
def fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, local_t2p_l11622_71d6578873_0, local_t2p_l11623_4c3d37a5a0_1, local_t2p_l11624_dbbdb3ae38_2) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b = True
    with state._heap.frame(state, (local_t2p_l11622_71d6578873_0, local_t2p_l11623_4c3d37a5a0_1, local_t2p_l11624_dbbdb3ae38_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11622_71d6578873_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("Object")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("hasOwn")
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l11623_4c3d37a5a0_1.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l11624_dbbdb3ae38_2.get()
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_13, value_17], 2))
                        local_t2p_l11625_b292673f2b_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l11625_b292673f2b_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_9, value_10, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_24)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b = False
def fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b(state, local_t2p_l11626_a4c23d1fd5_0, local_t2p_l11627_351dfeed9e_1) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b = True
    with state._heap.frame(state, (local_t2p_l11626_a4c23d1fd5_0, local_t2p_l11627_351dfeed9e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_5)
                value_7 = _roots.keep(not (value_6))
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l11627_351dfeed9e_1.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_11)
                    value_13 = value_12 != "object"
                    value_8 = value_13
                if value_8:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("type")
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("error")
                _roots.operands[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_19, value_22)
                if value_23:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l11626_a4c23d1fd5_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("status")
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_26, value_29, value_30)
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l11627_351dfeed9e_1.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell("status")
                    _roots.operands[-1].append(value_36)
                    value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_35, value_36)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_38)
                    value_40 = value_39 != "number"
                    value_32 = value_40
                if value_32:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l11626_a4c23d1fd5_0.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_44)
                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell("statusText")
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_43, value_46, value_47)
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l11627_351dfeed9e_1.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = _Cell("statusText")
                    _roots.operands[-1].append(value_53)
                    value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_52, value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_55)
                    value_57 = value_56 != "string"
                    value_49 = value_57
                if value_49:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l11626_a4c23d1fd5_0.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_61)
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell("headers")
                _roots.operands[-1].append(value_64)
                value_65 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_60, value_63, value_64)
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l11627_351dfeed9e_1.get()
                    _roots.operands[-1].append(value_67)
                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                    _roots.operands[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell("headers")
                    _roots.operands[-1].append(value_70)
                    value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_69, value_70)
                    _roots.operands[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _roots.operands[-1].append(value_72)
                    value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_72)
                    value_74 = value_73 != "object"
                    value_66 = value_74
                if value_66:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l11626_a4c23d1fd5_0.get()
                _roots.operands[-1].append(value_75)
                value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l11627_351dfeed9e_1.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("body")
                _roots.operands[-1].append(value_81)
                value_82 = fn_t2p_rt_electron_protocol_fetch_ts_owns_3_507226369b(state, value_77, value_80, value_81)
                if value_82:
                    with _roots.heap.statement_context:
                        value_83 = local_t2p_l11627_351dfeed9e_1.get()
                        _roots.operands[-1].append(value_83)
                        value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell("body")
                        _roots.operands[-1].append(value_86)
                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_85, value_86)
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_88)
                        value_90 = value_89 != "object"
                        if value_90:
                            try:
                                return False
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_91 = local_t2p_l11627_351dfeed9e_1.get()
                        _roots.operands[-1].append(value_91)
                        value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell("body")
                        _roots.operands[-1].append(value_94)
                        value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_93, value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = value_95.tag
                        value_97 = value_96 != 1
                        if value_97:
                            with _roots.heap.statement_context:
                                value_98 = _Cell("t2p: Electron protocol response body needs its source ReadableStream brand")
                                _roots.operands[-1].append(value_98)
                                value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_98)
                                _roots.operands[-1].append(value_99)
                            try:
                                return False
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed = False
def fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, local_t2p_l11628_aa6dbc2aac_0):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed = True
    with state._heap.frame(state, (local_t2p_l11628_aa6dbc2aac_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l11629_abd0e8b6e9_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11629_abd0e8b6e9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("error")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l11628_aa6dbc2aac_0.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_6, value_7, value_11)
            try:
                value_13 = local_t2p_l11629_abd0e8b6e9_2.get()
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9 = False
def fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9(state, local_t2p_l11630_804a68f0b8_0, local_t2p_l11631_ba05795557_1):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9 = True
    with state._heap.frame(state, (local_t2p_l11630_804a68f0b8_0, local_t2p_l11631_ba05795557_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11630_804a68f0b8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_protocol_fetch_ts_valid__5e8469985b(state, value_5, value_8)
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = _roots.keep(-(9.0))
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l11631_ba05795557_1.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _roots.keep(Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(0.0, value_13, value_15))
                                local_t2p_l11632_304c837cfb_16 = _roots.bind(_Cell(value_16))
                            value_18 = _roots.keep(local_t2p_l11632_304c837cfb_16)
                            value_19 = _roots.keep(value_18)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("type")
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("error")
                _roots.operands[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_25, value_28)
                if value_29:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_30 = _roots.keep(-(2.0))
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = fn_t2p_rt_electron_protocol_fetch_ts_error__13d60cc5ed(state, value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l11631_ba05795557_1.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _roots.keep(Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(1.0, value_32, value_34))
                                local_t2p_l11633_6462232d71_35 = _roots.bind(_Cell(value_35))
                            value_37 = _roots.keep(local_t2p_l11633_6462232d71_35)
                            value_38 = _roots.keep(value_37)
                        _roots.operands[0].append(value_38)
                        return value_38
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_39)
                local_t2p_l11634_206c650709_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell("headers")
                _roots.operands[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_43, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_46)
                if value_47:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l11631_ba05795557_1.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell("headers")
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_50, value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = local_t2p_l11634_206c650709_39.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        def value_57(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_58 = capture0.get()
                                value_59 = _storage._copy_37f69ecb266d05(value_58, True)
                                value_60 = _Cell(value_59)
                                return value_57(value_60)
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b), (state, capture0,))
                        value_61 = _roots.keep(value_57(value_56))
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = fn_t2p_rt_electron_protocol_fetch_ts_pairs__a9c541cc24(state, value_53, value_62)
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_64)
                local_t2p_l11635_dfb0edf86f_64 = _roots.bind(_Cell(value_64))
            with _roots.heap.statement_context:
                value_66 = local_t2p_l11635_dfb0edf86f_64.get()
                _roots.operands[-1].append(value_66)
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell("headers")
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l11634_206c650709_39.get()
                _roots.operands[-1].append(value_70)
                value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_68, value_69, value_72)
            with _roots.heap.statement_context:
                value_74 = local_t2p_l11635_dfb0edf86f_64.get()
                _roots.operands[-1].append(value_74)
                value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = _Cell("statusCode")
                _roots.operands[-1].append(value_77)
                value_78 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("status")
                _roots.operands[-1].append(value_81)
                value_82 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_80, value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_76, value_77, value_83)
            with _roots.heap.statement_context:
                value_85 = local_t2p_l11635_dfb0edf86f_64.get()
                _roots.operands[-1].append(value_85)
                value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = _Cell("statusText")
                _roots.operands[-1].append(value_88)
                value_89 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_89)
                value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell("statusText")
                _roots.operands[-1].append(value_92)
                value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_91, value_92)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_87, value_88, value_94)
            with _roots.heap.statement_context:
                value_96 = local_t2p_l11631_ba05795557_1.get()
                _roots.operands[-1].append(value_96)
                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = _Cell("__original_resp")
                _roots.operands[-1].append(value_99)
                value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_98, value_99)
                _roots.operands[-1].append(value_100)
                local_t2p_l11636_b3458686d7_100 = _roots.bind(_Cell(value_100))
            with _roots.heap.statement_context:
                value_102 = local_t2p_l11636_b3458686d7_100.get()
                _roots.operands[-1].append(value_102)
                value_103 = _storage._read_tag_37f69ecb266d05(value_102, _roots.operands[-1])
                value_104 = value_103 == 0
                value_105 = value_104
                if not value_104:
                    value_106 = local_t2p_l11636_b3458686d7_100.get()
                    _roots.operands[-1].append(value_106)
                    value_107 = _storage._read_tag_37f69ecb266d05(value_106, _roots.operands[-1])
                    value_108 = value_107 == 1
                    value_105 = value_108
                if value_105:
                    value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_110)
                    value_109 = value_110
                else:
                    value_111 = local_t2p_l11636_b3458686d7_100.get()
                    _roots.operands[-1].append(value_111)
                    value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                    _roots.operands[-1].append(value_112)
                    value_113 = _Cell(value_112)
                    _roots.operands[-1].append(value_113)
                    value_114 = _Cell("_responseHead")
                    _roots.operands[-1].append(value_114)
                    value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_113, value_114)
                    _roots.operands[-1].append(value_115)
                    value_109 = value_115
                local_t2p_l11637_7bc588b758_115 = _roots.bind(_Cell(value_109))
            with _roots.heap.statement_context:
                value_117 = local_t2p_l11635_dfb0edf86f_64.get()
                _roots.operands[-1].append(value_117)
                value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                _roots.operands[-1].append(value_118)
                value_119 = _Cell(value_118)
                _roots.operands[-1].append(value_119)
                value_120 = _Cell("mimeType")
                _roots.operands[-1].append(value_120)
                value_121 = local_t2p_l11637_7bc588b758_115.get()
                _roots.operands[-1].append(value_121)
                value_122 = _storage._read_tag_37f69ecb266d05(value_121, _roots.operands[-1])
                value_123 = value_122 == 0
                value_124 = value_123
                if not value_123:
                    value_125 = local_t2p_l11637_7bc588b758_115.get()
                    _roots.operands[-1].append(value_125)
                    value_126 = _storage._read_tag_37f69ecb266d05(value_125, _roots.operands[-1])
                    value_127 = value_126 == 1
                    value_124 = value_127
                if value_124:
                    value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_129)
                    value_128 = value_129
                else:
                    value_130 = local_t2p_l11637_7bc588b758_115.get()
                    _roots.operands[-1].append(value_130)
                    value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                    _roots.operands[-1].append(value_131)
                    value_132 = _Cell(value_131)
                    _roots.operands[-1].append(value_132)
                    value_133 = _Cell("mimeType")
                    _roots.operands[-1].append(value_133)
                    value_134 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_132, value_133)
                    _roots.operands[-1].append(value_134)
                    value_128 = value_134
                value_135 = _Cell(value_128)
                _roots.operands[-1].append(value_135)
                value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_119, value_120, value_135)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_137 = local_t2p_l11635_dfb0edf86f_64.get()
                        value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                        value_139 = local_t2p_l11631_ba05795557_1.get()
                        value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                        value_141 = Type_t2p_rt_electron_protocol_fetch_ts_JsProt_d1851d22ab(2.0, value_138, value_140)
                        local_t2p_l11638_5994f0d689_141 = _roots.bind(_Cell(value_141))
                    finally:
                        _roots.heap.poll()
                    value_143 = _roots.keep(local_t2p_l11638_5994f0d689_141)
                    value_144 = _roots.keep(value_143)
                _roots.operands[0].append(value_144)
                return value_144
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, local_t2p_l11639_66602fb582_0):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9"
    with state._heap.frame(state, (local_t2p_l11639_66602fb582_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l11639_66602fb582_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        def value_5(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00(state, capture0, _Cell(argument1))
                            def clone():
                                value_6 = capture0.get()
                                value_7 = _storage._copy_37f69ecb266d05(value_6, True)
                                value_8 = _Cell(value_7)
                                return value_5(value_8)
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00), (state, capture0,))
                        value_9 = _roots.keep(value_5(value_4))
                        value_10 = local_t2p_l11639_66602fb582_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        def value_13(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab(state, capture0, _Cell(argument1))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _storage._copy_37f69ecb266d05(value_14, True)
                                value_16 = _Cell(value_15)
                                return value_13(value_16)
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab), (state, capture0,))
                        value_17 = _roots.keep(value_13(value_12))
                        def value_18():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e(state, _Cell(argument0))
                            def clone():
                                return value_18()
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e), (state, ))
                        value_19 = _roots.keep(value_18())
                        def value_20():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b(state, _Cell(argument0))
                            def clone():
                                return value_20()
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b), (state, ))
                        value_21 = _roots.keep(value_20())
                        value_22 = local_t2p_l11639_66602fb582_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        def value_25(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198(state, capture0, _Cell(argument1))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                                value_28 = _Cell(value_27)
                                return value_25(value_28)
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198), (state, capture0,))
                        value_29 = _roots.keep(value_25(value_24))
                        value_30 = _roots.keep(Type_t2p_rt_electron_protocol_fetch_ts_JsProt_7d78f2247f(value_9, value_17, value_19, value_21, value_29))
                        local_t2p_l11640_85adfd9c0c_30 = _roots.bind(_Cell(value_30))
                    value_32 = _roots.keep(local_t2p_l11640_85adfd9c0c_30)
                    value_33 = _roots.keep(value_32)
                _roots.operands[0].append(value_33)
                return value_33
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a(state, local_t2p_l11641_f9647ba7bc_0, local_t2p_l11642_91436f38b5_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_293543d62a = True
    with state._heap.frame(state, (local_t2p_l11641_f9647ba7bc_0, local_t2p_l11642_91436f38b5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11642_91436f38b5_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_195911____b4333b2a7c(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l11643_075a57004c_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                local_t2p_l11644_1917bc1c8b_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_10)
                local_t2p_l11645_ee8c143193_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l11643_075a57004c_6.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_14, value_15)
                local_t2p_l11646_8c4d11ca39_16 = value_16
            with _roots.heap.statement_context:
                value_18 = local_t2p_l11646_8c4d11ca39_16
                value_19 = value_18 >= 0.0
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l11643_075a57004c_6.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l11646_8c4d11ca39_16
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_22, value_24)
                        _roots.operands[-1].append(value_25)
                        local_t2p_l11644_1917bc1c8b_8.value = _storage._store_37f69ecb266d05(local_t2p_l11644_1917bc1c8b_8.value, value_25)
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l11643_075a57004c_6.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l11646_8c4d11ca39_16
                        value_30 = value_29 + 1.0
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_28, value_31)
                        local_t2p_l11647_4009841871_32 = value_32
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l11647_4009841871_32
                        value_35 = value_34 >= 0.0
                        if value_35:
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l11643_075a57004c_6.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l11647_4009841871_32
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_38, value_40)
                                _roots.operands[-1].append(value_41)
                                local_t2p_l11645_ee8c143193_10.value = _storage._store_37f69ecb266d05(local_t2p_l11645_ee8c143193_10.value, value_41)
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l11643_075a57004c_6.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                                _roots.operands[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _roots.operands[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_44)
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l11641_f9647ba7bc_0.get()
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l11644_1917bc1c8b_8.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l11645_ee8c143193_10.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[-1].append(value_50)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_51 = value_46.invoke(value_48, value_50)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111(state, local_t2p_l11648_a693c855d8_0, local_t2p_l11649_cf51a7bf44_1, local_t2p_l11650_65086253f8_2, local_t2p_l11651_96affc3718_3) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111 = True
    with state._heap.frame(state, (local_t2p_l11648_a693c855d8_0, local_t2p_l11649_cf51a7bf44_1, local_t2p_l11650_65086253f8_2, local_t2p_l11651_96affc3718_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11649_cf51a7bf44_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("append")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l11649_cf51a7bf44_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l11650_65086253f8_2.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l11648_a693c855d8_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l11651_96affc3718_3.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_16, value_24], 2))
                        local_t2p_l11652_e4abfa2dcc_25 = _roots.bind(_Cell(value_25))
                    value_27 = _roots.keep(local_t2p_l11652_e4abfa2dcc_25)
                    value_28 = _roots.keep(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_10, value_13, value_29)
                _roots.operands[-1].append(value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342(state, local_t2p_l11653_77046b753d_0, local_t2p_l11654_28d05c33f6_1, local_t2p_l11655_40bc67873e_2, local_t2p_l11656_f762a27577_3) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_a6e7df6342 = True
    with state._heap.frame(state, (local_t2p_l11653_77046b753d_0, local_t2p_l11654_28d05c33f6_1, local_t2p_l11655_40bc67873e_2, local_t2p_l11656_f762a27577_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11653_77046b753d_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("Array")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("isArray")
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l11656_f762a27577_3.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l11657_0894eaa519_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l11657_0894eaa519_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_10, value_11, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l11656_f762a27577_3.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = local_t2p_l11653_77046b753d_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l11654_28d05c33f6_1.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l11655_40bc67873e_2.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        def value_35(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_36 = capture0.get()
                                value_37 = _storage._copy_37f69ecb266d05(value_36, True)
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _storage._copy_37f69ecb266d05(value_39, True)
                                value_41 = _Cell(value_40)
                                value_42 = capture2.get()
                                value_43 = _storage._copy_37f69ecb266d05(value_42, True)
                                value_44 = _Cell(value_43)
                                return value_35(value_38, value_41, value_44)
                            return _Function(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_b149f28111), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_35(value_28, value_31, value_34))
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = fn_t2p_rt_electron_protocol_fetch_ts_each_1_a5ed54c7e1(state, value_25, value_46)
                else:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l11656_f762a27577_3.get()
                        _roots.operands[-1].append(value_48)
                        value_49 = _storage._read_tag_37f69ecb266d05(value_48, _roots.operands[-1])
                        value_50 = value_49 == 4
                        if value_50:
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l11654_28d05c33f6_1.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell("set")
                                _roots.operands[-1].append(value_54)
                                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_53, value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l11654_28d05c33f6_1.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_60 = local_t2p_l11655_40bc67873e_2.get()
                                        _roots.operands[-1].append(value_60)
                                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                        _roots.operands[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = local_t2p_l11653_77046b753d_0.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                        _roots.operands[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _roots.operands[-1].append(value_65)
                                        value_66 = local_t2p_l11656_f762a27577_3.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                        _roots.operands[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _roots.operands[-1].append(value_68)
                                        value_69 = fn_t2p_rt_electron_protocol_fetch_ts_byteSt_b1ed247db8(state, value_65, value_68)
                                        _roots.operands[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _roots.operands[-1].append(value_70)
                                        value_71 = _roots.keep(_Vector([value_62, value_70], 2))
                                        local_t2p_l11658_d8d03b72e2_71 = _roots.bind(_Cell(value_71))
                                    value_73 = _roots.keep(local_t2p_l11658_d8d03b72e2_71)
                                    value_74 = _roots.keep(value_73)
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_56, value_59, value_75)
                                _roots.operands[-1].append(value_76)
                        else:
                            pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b(state, local_t2p_l11659_dd1bead2de_0, local_t2p_l11660_62cba2c2f9_1, local_t2p_l11661_6268d295bd_2) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_d42601097b = True
    with state._heap.frame(state, (local_t2p_l11659_dd1bead2de_0, local_t2p_l11660_62cba2c2f9_1, local_t2p_l11661_6268d295bd_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11660_62cba2c2f9_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("set-cookie")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_6, value_9)
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l11659_dd1bead2de_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l11660_62cba2c2f9_1.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_13, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_18)
                        value_20 = _roots.keep(not (value_19))
                        if value_20:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l11659_dd1bead2de_0.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l11660_62cba2c2f9_1.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = _Vector([], 0)
                                        local_t2p_l11662_cd76885d86_27 = _roots.bind(_Cell(value_27))
                                    finally:
                                        _roots.heap.poll()
                                    value_29 = _roots.keep(local_t2p_l11662_cd76885d86_27)
                                    value_30 = _roots.keep(value_29)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(True)
                                _roots.operands[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_23, value_26, value_33, value_34)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l11659_dd1bead2de_0.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l11660_62cba2c2f9_1.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_38, value_41)
                        _roots.operands[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell("push")
                        _roots.operands[-1].append(value_44)
                        with _roots.heap.scope_context:
                            try:
                                value_45 = local_t2p_l11661_6268d295bd_2.get()
                                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                value_47 = _Cell(value_46)
                                value_48 = _Vector([value_47], 1)
                                local_t2p_l11663_2bbb5c4e9a_48 = _roots.bind(_Cell(value_48))
                            finally:
                                _roots.heap.poll()
                            value_50 = _roots.keep(local_t2p_l11663_2bbb5c4e9a_48)
                            value_51 = _roots.keep(value_50)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_43, value_44, value_52)
                        _roots.operands[-1].append(value_53)
                else:
                    with _roots.heap.statement_context:
                        value_54 = local_t2p_l11659_dd1bead2de_0.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                        _roots.operands[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _roots.operands[-1].append(value_56)
                        value_57 = local_t2p_l11660_62cba2c2f9_1.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l11661_6268d295bd_2.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(True)
                        _roots.operands[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_56, value_59, value_62, value_63)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00(state, local_t2p_l11664_648783ac06_0, local_t2p_l11665_e1ab64f747_1):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_74dc8f0e00"
    with state._heap.frame(state, (local_t2p_l11664_648783ac06_0, local_t2p_l11665_e1ab64f747_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11664_648783ac06_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11665_e1ab64f747_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_protocol_fetch_ts_reques_6dd8a2845a(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab(state, local_t2p_l11666_c145cac4b9_0, local_t2p_l11667_41458bb826_1):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_79919ff7ab"
    with state._heap.frame(state, (local_t2p_l11666_c145cac4b9_0, local_t2p_l11667_41458bb826_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11666_c145cac4b9_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l11667_41458bb826_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_protocol_fetch_ts_respon_7eb35ab2f9(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e(state, local_t2p_l11668_71d3fb8b2b_0):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_82f378be8e = True
    with state._heap.frame(state, (local_t2p_l11668_71d3fb8b2b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11668_71d3fb8b2b_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("__fetch")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_9)
                if value_10:
                    value_12 = _Cell("t2p: Electron protocol untouched Fetch relay needs its native URL-loader/stream ownership")
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                    _roots.operands[-1].append(value_13)
                    value_11 = value_13
                else:
                    value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_14)
                    value_11 = value_14
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b(state, local_t2p_l11669_a73e1dbb9d_0):
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_13c6640f2b = True
    with state._heap.frame(state, (local_t2p_l11669_a73e1dbb9d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l11670_bb552fd2e1_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11669_a73e1dbb9d_0.get()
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
                value_9 = _Cell("body")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: Electron protocol reply data needs its source ReadableStream conversion")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l11670_bb552fd2e1_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("data")
                _roots.operands[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_18, value_20)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_22 = [_Cell(item) for item in ("headers", "statusCode", "statusText", "mimeType",)]
                        value_23 = _Vector(value_22, 4)
                        local_t2p_l11671_78b9370918_23 = _roots.bind(_Cell(value_23))
                    finally:
                        _roots.heap.poll()
                    value_25 = _roots.keep(local_t2p_l11671_78b9370918_23)
                    value_26 = _roots.keep(value_25)
                local_t2p_l11672_f339cfdc2c_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11673_74783aead4_27 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l11673_74783aead4_27
                            value_30 = local_t2p_l11672_f339cfdc2c_26.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_29 < value_34
                            value_36 = value_35
                        finally:
                            _roots.heap.poll()
                        if not value_36:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l11672_f339cfdc2c_26.get()
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_39 = local_t2p_l11673_74783aead4_27
                                value_40 = value_39
                                if math.isnan(value_40):
                                    value_40 = 0
                                elif math.isinf(value_40):
                                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                else:
                                    value_40 = int(value_40)
                                value_41 = int(value_40) & ((1 << 64) - 1)
                                if value_41 < 0 or value_41 >= len(value_38.cells):
                                    raise PortableFault(1, None)
                                value_42 = value_38.cells[value_41].get()
                                local_t2p_l11674_dc37814d5f_42 = value_42
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l11670_bb552fd2e1_2.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l11674_dc37814d5f_42
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = local_t2p_l11669_a73e1dbb9d_0.get()
                                _roots.operands[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _roots.operands[-1].append(value_50)
                                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l11674_dc37814d5f_42
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_53, value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_46, value_48, value_57)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_59 = local_t2p_l11673_74783aead4_27
                                value_60 = value_59 + 1.0
                                local_t2p_l11673_74783aead4_27 = value_60
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_61 = local_t2p_l11670_bb552fd2e1_2.get()
                value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198 = False
def fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198(state, local_t2p_l11675_2d3452ae99_0, local_t2p_l11676_0c4a4bf05f_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198"
    global _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_fetch_ts_t2p_st_fc5ef2e198 = True
    with state._heap.frame(state, (local_t2p_l11675_2d3452ae99_0, local_t2p_l11676_0c4a4bf05f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11675_2d3452ae99_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("console")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("error")
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l11676_0c4a4bf05f_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l11677_67f6f98a4f_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l11677_67f6f98a4f_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_8, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value
