# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637353732366335663631373537343638366637323639373437393566373437335f73346137333431373537343638366637323639373437393566333633313335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(0)

    @property
    def _slot_hostname_7063dece7c(self):
        return self._cell(1)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(2)

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(3)

class Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637353732366335663631373537343638366637323639373437393566373437335f733461373334643631363936653535373236633532363536333666373236343566333733303334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_href_fea45fa70a(self):
        return self._cell(0)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(1)

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(2)

    @property
    def _slot_authority_8f76fd501b(self):
        return self._cell(3)

class Type_t2p_rt_electron_url_authority_ts_JsMainU_6015435428(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637353732366335663631373537343638366637323639373437393566373437335f73346137333464363136393665353537323663353436313632366336353566333733393338"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(0)

def fn_t2p_rt_electron_url_authority_ts_jsMainU_4e441c5848(state):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_4e441c5848"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _roots.keep(_WeakMap(state._heap))
                        value_2 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsMainU_6015435428(value_1))
                        local_t2p_l11136_0f8fab7478_2 = _roots.bind(_Cell(value_2))
                    value_4 = _roots.keep(local_t2p_l11136_0f8fab7478_2)
                    value_5 = _roots.keep(value_4)
                _roots.operands[0].append(value_5)
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, local_t2p_l11137_7f5bdd8a6b_0, local_t2p_l11138_6242ee867f_1, local_t2p_l11139_84766e5a58_2) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = True
    with state._heap.frame(state, (local_t2p_l11137_7f5bdd8a6b_0, local_t2p_l11138_6242ee867f_1, local_t2p_l11139_84766e5a58_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11138_6242ee867f_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 != 6
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: URL wrapper requires an object")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l11137_7f5bdd8a6b_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l11138_6242ee867f_1.get()
                _roots.operands[-1].append(value_12)
                if value_12.tag != 6:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l11139_84766e5a58_2.get()
                _roots.operands[-1].append(value_14)
                if not isinstance(value_11, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
                value_11.set_entry(value_13, value_14)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba(state, local_t2p_l11140_c77a1e552e_0, local_t2p_l11141_3f1f179f97_1) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba"
    with state._heap.frame(state, (local_t2p_l11140_c77a1e552e_0, local_t2p_l11141_3f1f179f97_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11141_3f1f179f97_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l11140_c77a1e552e_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _roots.operands[-1].append(value_9)
                    value_10 = local_t2p_l11141_3f1f179f97_1.get()
                    _roots.operands[-1].append(value_10)
                    if value_10.tag != 6:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _roots.operands[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, local_t2p_l11142_168b1bd864_0, local_t2p_l11143_292cfa50c6_1):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = True
    with state._heap.frame(state, (local_t2p_l11142_168b1bd864_0, local_t2p_l11143_292cfa50c6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_3 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                                local_t2p_l11144_553219f0e6_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l11144_553219f0e6_3)
                            value_6 = _roots.keep(value_5)
                        value_7 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1("", "", False, value_6))
                        local_t2p_l11145_c52b5895ce_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l11145_c52b5895ce_7)
                    value_10 = _roots.keep(value_9)
                local_t2p_l11146_7867b28867_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l11143_292cfa50c6_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 6
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l11142_168b1bd864_0.get()
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _roots.operands[-1].append(value_18)
                    value_19 = local_t2p_l11143_292cfa50c6_1.get()
                    _roots.operands[-1].append(value_19)
                    if value_19.tag != 6:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    _roots.operands[-1].append(value_20)
                    if not isinstance(value_18, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                    value_21 = id(value_20) in value_18.entries
                    value_15 = value_21
                if value_15:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l11142_168b1bd864_0.get()
                        _roots.operands[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l11143_292cfa50c6_1.get()
                        _roots.operands[-1].append(value_25)
                        if value_25.tag != 6:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l11146_7867b28867_10.get()
                        _roots.operands[-1].append(value_27)
                        if not isinstance(value_24, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_24.check(state._heap, value_26, 1, "t2p: invalid weak-table handle")
                        value_28 = _roots.keep(value_24.entries.get(id(value_26)))
                        if value_28 is None:
                            value_29 = value_27
                        else:
                            value_29 = value_28[1]
                        value_30 = _roots.keep(value_29)
                        _roots.operands[0].append(value_30)
                        return value_30
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l11143_292cfa50c6_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 == 1
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = _Cell("Cannot read properties of null (reading '#context')")
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_34)
                        _roots.operands[-1].append(value_35)
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l11143_292cfa50c6_1.get()
                _roots.operands[-1].append(value_36)
                value_37 = _storage._read_tag_37f69ecb266d05(value_36, _roots.operands[-1])
                value_38 = value_37 == 0
                if value_38:
                    with _roots.heap.statement_context:
                        value_39 = _Cell("Cannot read properties of undefined (reading '#context')")
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_39)
                        _roots.operands[-1].append(value_40)
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = _Cell("Cannot read private member #context from an object whose class did not declare it")
                _roots.operands[-1].append(value_41)
                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_41)
                _roots.operands[-1].append(value_42)
            try:
                value_43 = local_t2p_l11146_7867b28867_10.get()
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, local_t2p_l11147_7f557a0b4c_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l11147_7f557a0b4c_0.get()
            value_3 = value_2 >= 65.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l11147_7f557a0b4c_0.get()
                value_6 = value_5 <= 90.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l11147_7f557a0b4c_0.get()
                value_9 = value_8 >= 97.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l11147_7f557a0b4c_0.get()
                    value_12 = value_11 <= 122.0
                    value_10 = value_12
                value_7 = value_10
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11147_7f557a0b4c_0, _leaf_result))

def fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, local_t2p_l11148_0d68e20c6f_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l11148_0d68e20c6f_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l11148_0d68e20c6f_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11148_0d68e20c6f_0, _leaf_result))

_linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = False
def fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111"
    global _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: URL authority requires its wider WHATWG parsing profile")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                        local_t2p_l11149_c3b1c120fb_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l11149_c3b1c120fb_3)
                    value_6 = _roots.keep(value_5)
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = False
def fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, local_t2p_l11150_093e4ca731_0):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da"
    global _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = True
    with state._heap.frame(state, (local_t2p_l11150_093e4ca731_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Invalid URL")
                _roots.operands[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l11151_b03cbc0786_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11151_b03cbc0786_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("code")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("ERR_INVALID_URL")
                _roots.operands[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_9, value_10, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l11151_b03cbc0786_5.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("input")
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l11150_093e4ca731_0.get()
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_17, value_18, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l11151_b03cbc0786_5.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_26)
                _roots.operands[-1].append(value_27)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_28 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                        local_t2p_l11152_9849b20e33_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l11152_9849b20e33_28)
                    value_31 = _roots.keep(value_30)
                _roots.operands[0].append(value_31)
                return value_31
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, local_t2p_l11153_cb395af037_0, local_t2p_l11154_03066d0717_1, local_t2p_l11155_ff7a8747a4_2) -> str:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7"
    with state._heap.frame(state, (local_t2p_l11153_cb395af037_0, local_t2p_l11154_03066d0717_1, local_t2p_l11155_ff7a8747a4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l11156_6f5f7f49b5_4 = _roots.bind(_Cell(value_4))
                    finally:
                        _roots.heap.poll()
                    value_6 = _roots.keep(local_t2p_l11156_6f5f7f49b5_4)
                    value_7 = _roots.keep(value_6)
                local_t2p_l11157_9e37c01a33_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                try:
                    value_9 = local_t2p_l11154_03066d0717_1.get()
                    local_t2p_l11158_b4358cb85f_9 = value_9
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l11158_b4358cb85f_9
                            value_12 = local_t2p_l11155_ff7a8747a4_2.get()
                            value_13 = value_11 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            try:
                                value_15 = local_t2p_l11153_cb395af037_0.get()
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_17 = local_t2p_l11158_b4358cb85f_9
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                local_t2p_l11159_d1912e5a84_20 = value_20
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l11157_9e37c01a33_7.get()
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = local_t2p_l11159_d1912e5a84_20
                                value_25 = value_24 >= 65.0
                                value_26 = value_25
                                if value_25:
                                    value_27 = local_t2p_l11159_d1912e5a84_20
                                    value_28 = value_27 <= 90.0
                                    value_26 = value_28
                                if value_26:
                                    value_30 = local_t2p_l11159_d1912e5a84_20
                                    value_31 = value_30 + 32.0
                                    value_29 = value_31
                                else:
                                    value_32 = local_t2p_l11159_d1912e5a84_20
                                    value_29 = value_32
                                value_33 = _roots.keep(value_23.capacity)
                                try:
                                    value_23.cells.append(_Cell(value_29))
                                    value_34 = _roots.keep(len(value_23.cells))
                                    value_23.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_23.capacity != value_33:
                                        value_23.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_35 = local_t2p_l11158_b4358cb85f_9
                                value_36 = value_35 + 1.0
                                local_t2p_l11158_b4358cb85f_9 = value_36
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_37 = local_t2p_l11157_9e37c01a33_7.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = _roots.keep(0.0)
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = local_t2p_l11157_9e37c01a33_7.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = _roots.keep(len(value_42.cells))
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = _roots.keep(value_45)
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_40 < 0 or value_47 < value_40 or value_47 > len(value_38.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_48 = _roots.keep(bytearray())
                for value_49 in range(value_40, value_47):
                    value_50 = _roots.keep(value_38.cells[value_49].get())
                    if not (0 <= value_50 <= 65535) or int(value_50) != value_50:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_51 = _roots.keep(int(value_50))
                    value_48.append(value_51 & 255)
                    value_48.append(value_51 >> 8)
                try:
                    value_52 = value_48.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_52
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, local_t2p_l11160_50e2ed06c5_0, local_t2p_l11161_45cbe2dde4_1, local_t2p_l11162_9e938e3968_2) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634"
    with state._heap.frame(state, (local_t2p_l11160_50e2ed06c5_0, local_t2p_l11161_45cbe2dde4_1, local_t2p_l11162_9e938e3968_2,)) as _roots:
        try:
            try:
                local_t2p_l11163_0386469a1e_3 = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_5 = local_t2p_l11161_45cbe2dde4_1.get()
                local_t2p_l11164_08915b6953_5 = value_5
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_7 = local_t2p_l11164_08915b6953_5
                        value_8 = local_t2p_l11162_9e938e3968_2.get()
                        value_9 = value_7 < value_8
                        value_10 = value_9
                    finally:
                        _roots.heap.poll()
                    if not value_10:
                        break
                    try:
                        try:
                            value_11 = local_t2p_l11164_08915b6953_5
                            local_t2p_l11165_0a622a03ba_11 = value_11
                        finally:
                            _roots.heap.poll()
                        try:
                            local_t2p_l11166_312b9a55ed_12 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l11164_08915b6953_5
                                    value_15 = local_t2p_l11162_9e938e3968_2.get()
                                    value_16 = value_14 < value_15
                                    value_17 = value_16
                                    if value_16:
                                        value_18 = local_t2p_l11160_50e2ed06c5_0.get()
                                        _roots.operands[-1].append(value_18)
                                        if value_18 is None:
                                            raise PortableFault(1, None)
                                        value_19 = value_18.get()
                                        _roots.operands[-1].append(value_19)
                                        value_20 = local_t2p_l11164_08915b6953_5
                                        value_21 = _roots.keep(value_20)
                                        if math.isnan(value_21):
                                            value_21 = 0
                                        elif math.isinf(value_21):
                                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                        else:
                                            value_21 = int(value_21)
                                        value_22 = int(value_21) & ((1 << 64) - 1)
                                        if value_22 < 0 or value_22 >= len(value_19.cells):
                                            raise PortableFault(1, None)
                                        value_23 = value_19.cells[value_22].get()
                                        value_24 = _Cell(value_23)
                                        _roots.operands[-1].append(value_24)
                                        value_25 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_24)
                                        value_17 = value_25
                                    value_26 = value_17
                                if not value_26:
                                    break
                                try:
                                    try:
                                        value_27 = local_t2p_l11166_312b9a55ed_12
                                        value_28 = value_27 * 10.0
                                        value_29 = local_t2p_l11160_50e2ed06c5_0.get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = local_t2p_l11164_08915b6953_5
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
                                        value_34 = value_30.cells[value_33].get()
                                        value_35 = value_28 + value_34
                                        value_36 = value_35 - 48.0
                                        local_t2p_l11166_312b9a55ed_12 = value_36
                                    finally:
                                        _roots.heap.poll()
                                    try:
                                        value_37 = local_t2p_l11164_08915b6953_5
                                        value_38 = value_37 + 1.0
                                        local_t2p_l11164_08915b6953_5 = value_38
                                    finally:
                                        _roots.heap.poll()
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
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l11164_08915b6953_5
                            value_40 = local_t2p_l11165_0a622a03ba_11
                            value_41 = value_39 == value_40
                            value_42 = value_41
                            if not value_41:
                                value_43 = local_t2p_l11166_312b9a55ed_12
                                value_44 = value_43 > 255.0
                                value_42 = value_44
                            value_45 = value_42
                            if not value_42:
                                value_46 = local_t2p_l11164_08915b6953_5
                                value_47 = local_t2p_l11165_0a622a03ba_11
                                value_48 = value_46 - value_47
                                value_49 = value_48 > 1.0
                                value_50 = value_49
                                if value_49:
                                    value_51 = local_t2p_l11160_50e2ed06c5_0.get()
                                    _roots.operands[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _roots.operands[-1].append(value_52)
                                    value_53 = local_t2p_l11165_0a622a03ba_11
                                    value_54 = _roots.keep(value_53)
                                    if math.isnan(value_54):
                                        value_54 = 0
                                    elif math.isinf(value_54):
                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                    else:
                                        value_54 = int(value_54)
                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_56 = value_52.cells[value_55].get()
                                    value_57 = value_56 == 48.0
                                    value_50 = value_57
                                value_45 = value_50
                            if value_45:
                                try:
                                    return False
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        try:
                            value_58 = local_t2p_l11163_0386469a1e_3
                            value_59 = value_58 + 1.0
                            local_t2p_l11163_0386469a1e_3 = value_59
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_60 = local_t2p_l11164_08915b6953_5
                            value_61 = local_t2p_l11162_9e938e3968_2.get()
                            value_62 = value_60 == value_61
                            if value_62:
                                with _roots.heap.statement_context:
                                    raise _Break()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_63 = local_t2p_l11160_50e2ed06c5_0.get()
                            _roots.operands[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _roots.operands[-1].append(value_64)
                            value_65 = local_t2p_l11164_08915b6953_5
                            value_66 = _roots.keep(value_65)
                            if math.isnan(value_66):
                                value_66 = 0
                            elif math.isinf(value_66):
                                value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                            else:
                                value_66 = int(value_66)
                            value_67 = int(value_66) & ((1 << 64) - 1)
                            if value_67 < 0 or value_67 >= len(value_64.cells):
                                raise PortableFault(1, None)
                            value_68 = value_64.cells[value_67].get()
                            value_69 = value_68 != 46.0
                            value_70 = value_69
                            if not value_69:
                                value_71 = local_t2p_l11164_08915b6953_5
                                value_72 = value_71 + 1.0
                                value_73 = local_t2p_l11162_9e938e3968_2.get()
                                value_74 = value_72 == value_73
                                value_70 = value_74
                            if value_70:
                                try:
                                    return False
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                        try:
                            value_75 = local_t2p_l11164_08915b6953_5
                            value_76 = value_75 + 1.0
                            local_t2p_l11164_08915b6953_5 = value_76
                        finally:
                            _roots.heap.poll()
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
            try:
                value_77 = local_t2p_l11163_0386469a1e_3
                value_78 = value_77 == 4.0
                return value_78
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, local_t2p_l11167_f5ba9d1677_0):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3"
    with state._heap.frame(state, (local_t2p_l11167_f5ba9d1677_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11167_f5ba9d1677_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l11168_e431374844_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l11168_e431374844_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l11169_3675d3cdb6_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11170_c62edaf11f_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l11170_c62edaf11f_9
                            value_12 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l11169_3675d3cdb6_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l11170_c62edaf11f_9
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                value_25 = value_24 < 32.0
                                value_26 = value_25
                                if not value_25:
                                    value_27 = local_t2p_l11169_3675d3cdb6_8.get()
                                    _roots.operands[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l11170_c62edaf11f_9
                                    value_30 = _roots.keep(value_29)
                                    if math.isnan(value_30):
                                        value_30 = 0
                                    elif math.isinf(value_30):
                                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                    else:
                                        value_30 = int(value_30)
                                    value_31 = int(value_30) & ((1 << 64) - 1)
                                    if value_31 < 0 or value_31 >= len(value_28.cells):
                                        raise PortableFault(1, None)
                                    value_32 = value_28.cells[value_31].get()
                                    value_33 = value_32 > 126.0
                                    value_26 = value_33
                                value_34 = value_26
                                if not value_26:
                                    value_35 = local_t2p_l11169_3675d3cdb6_8.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = local_t2p_l11170_c62edaf11f_9
                                    value_38 = _roots.keep(value_37)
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
                                    value_41 = value_40 == 92.0
                                    value_34 = value_41
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_42 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                        _roots.operands[-1].append(value_42)
                                        _roots.operands[0].append(value_42)
                                        return value_42
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l11170_c62edaf11f_9
                                value_44 = value_43 + 1.0
                                local_t2p_l11170_c62edaf11f_9 = value_44
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_45 = local_t2p_l11169_3675d3cdb6_8.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = _roots.keep(len(value_46.cells))
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = float(value_48)
                value_50 = value_49 == 0.0
                if value_50:
                    with _roots.heap.statement_context:
                        value_51 = local_t2p_l11167_f5ba9d1677_0.get()
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_52)
                        _roots.operands[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l11169_3675d3cdb6_8.get()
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
                if value_57 < 0 or value_57 >= len(value_55.cells):
                    raise PortableFault(1, None)
                value_58 = value_55.cells[value_57].get()
                value_59 = value_58 == 32.0
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _roots.operands[-1].append(value_62)
                    value_63 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_63)
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    _roots.operands[-1].append(value_64)
                    value_65 = _roots.keep(len(value_64.cells))
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    value_67 = float(value_66)
                    value_68 = value_67 - 1.0
                    value_69 = _roots.keep(value_68)
                    if math.isnan(value_69):
                        value_69 = 0
                    elif math.isinf(value_69):
                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                    else:
                        value_69 = int(value_69)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    if value_70 < 0 or value_70 >= len(value_62.cells):
                        raise PortableFault(1, None)
                    value_71 = value_62.cells[value_70].get()
                    value_72 = value_71 == 32.0
                    value_60 = value_72
                if value_60:
                    with _roots.heap.statement_context:
                        value_73 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _roots.operands[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l11169_3675d3cdb6_8.get()
                _roots.operands[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _roots.operands[-1].append(value_75)
                value_76 = _roots.keep(0.0)
                if math.isnan(value_76):
                    value_76 = 0
                elif math.isinf(value_76):
                    value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                else:
                    value_76 = int(value_76)
                value_77 = int(value_76) & ((1 << 64) - 1)
                if value_77 < 0 or value_77 >= len(value_75.cells):
                    raise PortableFault(1, None)
                value_78 = value_75.cells[value_77].get()
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_79)
                value_81 = _roots.keep(not (value_80))
                if value_81:
                    with _roots.heap.statement_context:
                        value_82 = local_t2p_l11167_f5ba9d1677_0.get()
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_83)
                        _roots.operands[-1].append(value_84)
                        _roots.operands[0].append(value_84)
                        return value_84
                else:
                    pass
            try:
                local_t2p_l11171_03c57a678b_84 = 1.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_86 = local_t2p_l11171_03c57a678b_84
                        value_87 = local_t2p_l11169_3675d3cdb6_8.get()
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        value_89 = len(value_88.cells)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = float(value_90)
                        value_92 = value_86 < value_91
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = local_t2p_l11171_03c57a678b_84
                            value_97 = value_96
                            if math.isnan(value_97):
                                value_97 = 0
                            elif math.isinf(value_97):
                                value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                            else:
                                value_97 = int(value_97)
                            value_98 = int(value_97) & ((1 << 64) - 1)
                            if value_98 < 0 or value_98 >= len(value_95.cells):
                                raise PortableFault(1, None)
                            value_99 = value_95.cells[value_98].get()
                            value_100 = value_99 != 58.0
                            value_93 = value_100
                        value_101 = value_93
                    finally:
                        _roots.heap.poll()
                    if not value_101:
                        break
                    try:
                        try:
                            value_102 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            value_104 = local_t2p_l11171_03c57a678b_84
                            value_105 = value_104
                            if math.isnan(value_105):
                                value_105 = 0
                            elif math.isinf(value_105):
                                value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                            else:
                                value_105 = int(value_105)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            if value_106 < 0 or value_106 >= len(value_103.cells):
                                raise PortableFault(1, None)
                            value_107 = value_103.cells[value_106].get()
                            local_t2p_l11172_16a4b43384_107 = value_107
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_109 = local_t2p_l11172_16a4b43384_107
                            value_110 = _Cell(value_109)
                            _roots.operands[-1].append(value_110)
                            value_111 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_110)
                            value_112 = _roots.keep(not (value_111))
                            value_113 = value_112
                            if value_112:
                                value_114 = local_t2p_l11172_16a4b43384_107
                                value_115 = _Cell(value_114)
                                _roots.operands[-1].append(value_115)
                                value_116 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_115)
                                value_117 = _roots.keep(not (value_116))
                                value_113 = value_117
                            value_118 = value_113
                            if value_113:
                                value_119 = local_t2p_l11172_16a4b43384_107
                                value_120 = value_119 != 43.0
                                value_118 = value_120
                            value_121 = value_118
                            if value_118:
                                value_122 = local_t2p_l11172_16a4b43384_107
                                value_123 = value_122 != 45.0
                                value_121 = value_123
                            value_124 = value_121
                            if value_121:
                                value_125 = local_t2p_l11172_16a4b43384_107
                                value_126 = value_125 != 46.0
                                value_124 = value_126
                            if value_124:
                                with _roots.heap.statement_context:
                                    value_127 = local_t2p_l11167_f5ba9d1677_0.get()
                                    value_128 = _Cell(value_127)
                                    _roots.operands[-1].append(value_128)
                                    value_129 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_128)
                                    _roots.operands[-1].append(value_129)
                                    _roots.operands[0].append(value_129)
                                    return value_129
                            else:
                                pass
                        try:
                            value_130 = local_t2p_l11171_03c57a678b_84
                            value_131 = value_130 + 1.0
                            local_t2p_l11171_03c57a678b_84 = value_131
                        finally:
                            _roots.heap.poll()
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
            with _roots.heap.statement_context:
                value_132 = local_t2p_l11171_03c57a678b_84
                value_133 = local_t2p_l11169_3675d3cdb6_8.get()
                _roots.operands[-1].append(value_133)
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133.get()
                _roots.operands[-1].append(value_134)
                value_135 = _roots.keep(len(value_134.cells))
                value_136 = int(value_135) & ((1 << 64) - 1)
                value_137 = float(value_136)
                value_138 = value_132 == value_137
                if value_138:
                    with _roots.heap.statement_context:
                        value_139 = local_t2p_l11167_f5ba9d1677_0.get()
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        value_141 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_140)
                        _roots.operands[-1].append(value_141)
                        _roots.operands[0].append(value_141)
                        return value_141
                else:
                    pass
            with _roots.heap.statement_context:
                value_142 = local_t2p_l11169_3675d3cdb6_8.get()
                _roots.operands[-1].append(value_142)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(0.0)
                _roots.operands[-1].append(value_144)
                value_145 = local_t2p_l11171_03c57a678b_84
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_143, value_144, value_146)
                local_t2p_l11173_5d3c11fe67_147 = value_147
            try:
                value_149 = local_t2p_l11173_5d3c11fe67_147
                value_150 = value_149 == "http"
                value_151 = value_150
                if not value_150:
                    value_152 = local_t2p_l11173_5d3c11fe67_147
                    value_153 = value_152 == "https"
                    value_151 = value_153
                value_154 = value_151
                if not value_151:
                    value_155 = local_t2p_l11173_5d3c11fe67_147
                    value_156 = value_155 == "ws"
                    value_154 = value_156
                value_157 = value_154
                if not value_154:
                    value_158 = local_t2p_l11173_5d3c11fe67_147
                    value_159 = value_158 == "wss"
                    value_157 = value_159
                local_t2p_l11174_d1656c43ee_159 = value_157
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_161 = local_t2p_l11174_d1656c43ee_159
                value_162 = _roots.keep(not (value_161))
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l11173_5d3c11fe67_147
                    value_165 = value_164 != "dsh-app"
                    value_163 = value_165
                if value_163:
                    with _roots.heap.statement_context:
                        value_166 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _roots.operands[-1].append(value_166)
                        _roots.operands[0].append(value_166)
                        return value_166
                else:
                    pass
            with _roots.heap.statement_context:
                value_167 = local_t2p_l11171_03c57a678b_84
                value_168 = value_167 + 2.0
                value_169 = local_t2p_l11169_3675d3cdb6_8.get()
                _roots.operands[-1].append(value_169)
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _roots.operands[-1].append(value_170)
                value_171 = _roots.keep(len(value_170.cells))
                value_172 = int(value_171) & ((1 << 64) - 1)
                value_173 = float(value_172)
                value_174 = value_168 >= value_173
                value_175 = value_174
                if not value_174:
                    value_176 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_176)
                    if value_176 is None:
                        raise PortableFault(1, None)
                    value_177 = value_176.get()
                    _roots.operands[-1].append(value_177)
                    value_178 = local_t2p_l11171_03c57a678b_84
                    value_179 = value_178 + 1.0
                    value_180 = _roots.keep(value_179)
                    if math.isnan(value_180):
                        value_180 = 0
                    elif math.isinf(value_180):
                        value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                    else:
                        value_180 = int(value_180)
                    value_181 = int(value_180) & ((1 << 64) - 1)
                    if value_181 < 0 or value_181 >= len(value_177.cells):
                        raise PortableFault(1, None)
                    value_182 = value_177.cells[value_181].get()
                    value_183 = value_182 != 47.0
                    value_175 = value_183
                value_184 = value_175
                if not value_175:
                    value_185 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_185)
                    if value_185 is None:
                        raise PortableFault(1, None)
                    value_186 = value_185.get()
                    _roots.operands[-1].append(value_186)
                    value_187 = local_t2p_l11171_03c57a678b_84
                    value_188 = value_187 + 2.0
                    value_189 = _roots.keep(value_188)
                    if math.isnan(value_189):
                        value_189 = 0
                    elif math.isinf(value_189):
                        value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                    else:
                        value_189 = int(value_189)
                    value_190 = int(value_189) & ((1 << 64) - 1)
                    if value_190 < 0 or value_190 >= len(value_186.cells):
                        raise PortableFault(1, None)
                    value_191 = value_186.cells[value_190].get()
                    value_192 = value_191 != 47.0
                    value_184 = value_192
                if value_184:
                    with _roots.heap.statement_context:
                        value_193 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _roots.operands[-1].append(value_193)
                        _roots.operands[0].append(value_193)
                        return value_193
                else:
                    pass
            try:
                value_194 = local_t2p_l11171_03c57a678b_84
                value_195 = value_194 + 3.0
                local_t2p_l11175_8d69a409d8_195 = value_195
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_197 = local_t2p_l11174_d1656c43ee_159
                if value_197:
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_198 = local_t2p_l11175_8d69a409d8_195
                                value_199 = local_t2p_l11169_3675d3cdb6_8.get()
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                value_201 = len(value_200.cells)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                value_203 = float(value_202)
                                value_204 = value_198 < value_203
                                value_205 = value_204
                                if value_204:
                                    value_206 = local_t2p_l11169_3675d3cdb6_8.get()
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    value_208 = local_t2p_l11175_8d69a409d8_195
                                    value_209 = value_208
                                    if math.isnan(value_209):
                                        value_209 = 0
                                    elif math.isinf(value_209):
                                        value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                    else:
                                        value_209 = int(value_209)
                                    value_210 = int(value_209) & ((1 << 64) - 1)
                                    if value_210 < 0 or value_210 >= len(value_207.cells):
                                        raise PortableFault(1, None)
                                    value_211 = value_207.cells[value_210].get()
                                    value_212 = value_211 == 47.0
                                    value_205 = value_212
                                value_213 = value_205
                            finally:
                                _roots.heap.poll()
                            if not value_213:
                                break
                            try:
                                try:
                                    value_214 = local_t2p_l11175_8d69a409d8_195
                                    value_215 = value_214 + 1.0
                                    local_t2p_l11175_8d69a409d8_195 = value_215
                                finally:
                                    _roots.heap.poll()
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
            try:
                value_216 = local_t2p_l11175_8d69a409d8_195
                local_t2p_l11176_b7273e441c_216 = value_216
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_218 = local_t2p_l11176_b7273e441c_216
                        value_219 = local_t2p_l11169_3675d3cdb6_8.get()
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219.get()
                        value_221 = len(value_220.cells)
                        value_222 = int(value_221) & ((1 << 64) - 1)
                        value_223 = float(value_222)
                        value_224 = value_218 < value_223
                        value_225 = value_224
                        if value_224:
                            value_226 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_226 is None:
                                raise PortableFault(1, None)
                            value_227 = value_226.get()
                            value_228 = local_t2p_l11176_b7273e441c_216
                            value_229 = value_228
                            if math.isnan(value_229):
                                value_229 = 0
                            elif math.isinf(value_229):
                                value_229 = ((1 << 64) - 1) if value_229 > 0 else 0
                            else:
                                value_229 = int(value_229)
                            value_230 = int(value_229) & ((1 << 64) - 1)
                            if value_230 < 0 or value_230 >= len(value_227.cells):
                                raise PortableFault(1, None)
                            value_231 = value_227.cells[value_230].get()
                            value_232 = value_231 != 47.0
                            value_225 = value_232
                        value_233 = value_225
                        if value_225:
                            value_234 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            value_236 = local_t2p_l11176_b7273e441c_216
                            value_237 = value_236
                            if math.isnan(value_237):
                                value_237 = 0
                            elif math.isinf(value_237):
                                value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                            else:
                                value_237 = int(value_237)
                            value_238 = int(value_237) & ((1 << 64) - 1)
                            if value_238 < 0 or value_238 >= len(value_235.cells):
                                raise PortableFault(1, None)
                            value_239 = value_235.cells[value_238].get()
                            value_240 = value_239 != 63.0
                            value_233 = value_240
                        value_241 = value_233
                        if value_233:
                            value_242 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_242 is None:
                                raise PortableFault(1, None)
                            value_243 = value_242.get()
                            value_244 = local_t2p_l11176_b7273e441c_216
                            value_245 = value_244
                            if math.isnan(value_245):
                                value_245 = 0
                            elif math.isinf(value_245):
                                value_245 = ((1 << 64) - 1) if value_245 > 0 else 0
                            else:
                                value_245 = int(value_245)
                            value_246 = int(value_245) & ((1 << 64) - 1)
                            if value_246 < 0 or value_246 >= len(value_243.cells):
                                raise PortableFault(1, None)
                            value_247 = value_243.cells[value_246].get()
                            value_248 = value_247 != 35.0
                            value_241 = value_248
                        value_249 = value_241
                    finally:
                        _roots.heap.poll()
                    if not value_249:
                        break
                    try:
                        try:
                            value_250 = local_t2p_l11176_b7273e441c_216
                            value_251 = value_250 + 1.0
                            local_t2p_l11176_b7273e441c_216 = value_251
                        finally:
                            _roots.heap.poll()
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
            with _roots.heap.statement_context:
                value_252 = local_t2p_l11176_b7273e441c_216
                value_253 = local_t2p_l11175_8d69a409d8_195
                value_254 = value_252 == value_253
                if value_254:
                    with _roots.heap.statement_context:
                        value_255 = local_t2p_l11174_d1656c43ee_159
                        if value_255:
                            value_257 = local_t2p_l11167_f5ba9d1677_0.get()
                            value_258 = _Cell(value_257)
                            _roots.operands[-1].append(value_258)
                            value_259 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_258)
                            _roots.operands[-1].append(value_259)
                            value_256 = value_259
                        else:
                            value_260 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                            _roots.operands[-1].append(value_260)
                            value_256 = value_260
                        _roots.operands[0].append(value_256)
                        return value_256
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    value_261 = local_t2p_l11175_8d69a409d8_195
                    local_t2p_l11177_7ba04127aa_261 = value_261
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_263 = local_t2p_l11177_7ba04127aa_261
                            value_264 = local_t2p_l11176_b7273e441c_216
                            value_265 = value_263 < value_264
                            value_266 = value_265
                        finally:
                            _roots.heap.poll()
                        if not value_266:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_267 = local_t2p_l11169_3675d3cdb6_8.get()
                                _roots.operands[-1].append(value_267)
                                if value_267 is None:
                                    raise PortableFault(1, None)
                                value_268 = value_267.get()
                                _roots.operands[-1].append(value_268)
                                value_269 = local_t2p_l11177_7ba04127aa_261
                                value_270 = _roots.keep(value_269)
                                if math.isnan(value_270):
                                    value_270 = 0
                                elif math.isinf(value_270):
                                    value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                                else:
                                    value_270 = int(value_270)
                                value_271 = int(value_270) & ((1 << 64) - 1)
                                if value_271 < 0 or value_271 >= len(value_268.cells):
                                    raise PortableFault(1, None)
                                value_272 = value_268.cells[value_271].get()
                                value_273 = value_272 == 64.0
                                value_274 = value_273
                                if not value_273:
                                    value_275 = local_t2p_l11169_3675d3cdb6_8.get()
                                    _roots.operands[-1].append(value_275)
                                    if value_275 is None:
                                        raise PortableFault(1, None)
                                    value_276 = value_275.get()
                                    _roots.operands[-1].append(value_276)
                                    value_277 = local_t2p_l11177_7ba04127aa_261
                                    value_278 = _roots.keep(value_277)
                                    if math.isnan(value_278):
                                        value_278 = 0
                                    elif math.isinf(value_278):
                                        value_278 = ((1 << 64) - 1) if value_278 > 0 else 0
                                    else:
                                        value_278 = int(value_278)
                                    value_279 = int(value_278) & ((1 << 64) - 1)
                                    if value_279 < 0 or value_279 >= len(value_276.cells):
                                        raise PortableFault(1, None)
                                    value_280 = value_276.cells[value_279].get()
                                    value_281 = value_280 == 37.0
                                    value_274 = value_281
                                if value_274:
                                    with _roots.heap.statement_context:
                                        value_282 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                        _roots.operands[-1].append(value_282)
                                        _roots.operands[0].append(value_282)
                                        return value_282
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_283 = local_t2p_l11177_7ba04127aa_261
                                value_284 = value_283 + 1.0
                                local_t2p_l11177_7ba04127aa_261 = value_284
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_285 = local_t2p_l11175_8d69a409d8_195
                local_t2p_l11178_df3b6d75b1_285 = value_285
            finally:
                _roots.heap.poll()
            try:
                value_287 = local_t2p_l11175_8d69a409d8_195
                local_t2p_l11179_12157e9c19_287 = value_287
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_289 = local_t2p_l11178_df3b6d75b1_285
                        value_290 = local_t2p_l11176_b7273e441c_216
                        value_291 = value_289 < value_290
                        value_292 = value_291
                        if value_291:
                            value_293 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_293 is None:
                                raise PortableFault(1, None)
                            value_294 = value_293.get()
                            value_295 = local_t2p_l11178_df3b6d75b1_285
                            value_296 = value_295
                            if math.isnan(value_296):
                                value_296 = 0
                            elif math.isinf(value_296):
                                value_296 = ((1 << 64) - 1) if value_296 > 0 else 0
                            else:
                                value_296 = int(value_296)
                            value_297 = int(value_296) & ((1 << 64) - 1)
                            if value_297 < 0 or value_297 >= len(value_294.cells):
                                raise PortableFault(1, None)
                            value_298 = value_294.cells[value_297].get()
                            value_299 = value_298 != 58.0
                            value_292 = value_299
                        value_300 = value_292
                    finally:
                        _roots.heap.poll()
                    if not value_300:
                        break
                    try:
                        try:
                            value_301 = local_t2p_l11169_3675d3cdb6_8.get()
                            if value_301 is None:
                                raise PortableFault(1, None)
                            value_302 = value_301.get()
                            value_303 = local_t2p_l11178_df3b6d75b1_285
                            value_304 = value_303
                            if math.isnan(value_304):
                                value_304 = 0
                            elif math.isinf(value_304):
                                value_304 = ((1 << 64) - 1) if value_304 > 0 else 0
                            else:
                                value_304 = int(value_304)
                            value_305 = int(value_304) & ((1 << 64) - 1)
                            if value_305 < 0 or value_305 >= len(value_302.cells):
                                raise PortableFault(1, None)
                            value_306 = value_302.cells[value_305].get()
                            local_t2p_l11180_52cacbbb13_306 = value_306
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_308 = local_t2p_l11180_52cacbbb13_306
                            value_309 = value_308 == 46.0
                            if value_309:
                                with _roots.heap.statement_context:
                                    value_310 = local_t2p_l11178_df3b6d75b1_285
                                    value_311 = local_t2p_l11179_12157e9c19_287
                                    value_312 = value_310 == value_311
                                    if value_312:
                                        def value_313():
                                            nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11180_52cacbbb13_306
                                            with _roots.heap.statement_context:
                                                value_314 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                _roots.operands[-1].append(value_314)
                                                raise _Return(value_314)
                                        value_313()
                                    else:
                                        pass
                                try:
                                    value_315 = local_t2p_l11178_df3b6d75b1_285
                                    value_316 = value_315 + 1.0
                                    local_t2p_l11179_12157e9c19_287 = value_316
                                finally:
                                    _roots.heap.poll()
                            else:
                                with _roots.heap.statement_context:
                                    value_317 = local_t2p_l11180_52cacbbb13_306
                                    value_318 = _Cell(value_317)
                                    _roots.operands[-1].append(value_318)
                                    value_319 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_318)
                                    value_320 = _roots.keep(not (value_319))
                                    value_321 = value_320
                                    if value_320:
                                        value_322 = local_t2p_l11180_52cacbbb13_306
                                        value_323 = _Cell(value_322)
                                        _roots.operands[-1].append(value_323)
                                        value_324 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_323)
                                        value_325 = _roots.keep(not (value_324))
                                        value_321 = value_325
                                    value_326 = value_321
                                    if value_321:
                                        value_327 = local_t2p_l11180_52cacbbb13_306
                                        value_328 = value_327 != 45.0
                                        value_326 = value_328
                                    if value_326:
                                        def value_329():
                                            nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11180_52cacbbb13_306
                                            with _roots.heap.statement_context:
                                                value_330 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                _roots.operands[-1].append(value_330)
                                                raise _Return(value_330)
                                        value_329()
                                    else:
                                        pass
                        try:
                            value_331 = local_t2p_l11178_df3b6d75b1_285
                            value_332 = value_331 + 1.0
                            local_t2p_l11178_df3b6d75b1_285 = value_332
                        finally:
                            _roots.heap.poll()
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
            with _roots.heap.statement_context:
                value_333 = local_t2p_l11178_df3b6d75b1_285
                value_334 = local_t2p_l11179_12157e9c19_287
                value_335 = value_333 == value_334
                if value_335:
                    with _roots.heap.statement_context:
                        value_336 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _roots.operands[-1].append(value_336)
                        _roots.operands[0].append(value_336)
                        return value_336
                else:
                    pass
            with _roots.heap.statement_context:
                value_337 = local_t2p_l11174_d1656c43ee_159
                if value_337:
                    value_339 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_339)
                    value_340 = _Cell(value_339)
                    _roots.operands[-1].append(value_340)
                    value_341 = local_t2p_l11175_8d69a409d8_195
                    value_342 = _Cell(value_341)
                    _roots.operands[-1].append(value_342)
                    value_343 = local_t2p_l11178_df3b6d75b1_285
                    value_344 = _Cell(value_343)
                    _roots.operands[-1].append(value_344)
                    value_345 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_340, value_342, value_344)
                    value_338 = value_345
                else:
                    value_346 = local_t2p_l11169_3675d3cdb6_8.get()
                    _roots.operands[-1].append(value_346)
                    if value_346 is None:
                        raise PortableFault(1, None)
                    value_347 = value_346.get()
                    _roots.operands[-1].append(value_347)
                    value_348 = local_t2p_l11175_8d69a409d8_195
                    value_349 = _roots.keep(value_348)
                    if math.isnan(value_349):
                        value_349 = 0
                    elif math.isinf(value_349):
                        value_349 = ((1 << 64) - 1) if value_349 > 0 else 0
                    else:
                        value_349 = int(value_349)
                    value_350 = int(value_349) & ((1 << 64) - 1)
                    value_351 = local_t2p_l11178_df3b6d75b1_285
                    value_352 = _roots.keep(value_351)
                    if math.isnan(value_352):
                        value_352 = 0
                    elif math.isinf(value_352):
                        value_352 = ((1 << 64) - 1) if value_352 > 0 else 0
                    else:
                        value_352 = int(value_352)
                    value_353 = int(value_352) & ((1 << 64) - 1)
                    if value_350 < 0 or value_353 < value_350 or value_353 > len(value_347.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_354 = _roots.keep(bytearray())
                    for value_355 in range(value_350, value_353):
                        value_356 = _roots.keep(value_347.cells[value_355].get())
                        if not (0 <= value_356 <= 65535) or int(value_356) != value_356:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_357 = _roots.keep(int(value_356))
                        value_354.append(value_357 & 255)
                        value_354.append(value_357 >> 8)
                    try:
                        value_358 = value_354.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_338 = value_358
                local_t2p_l11181_cc2a7215ea_358 = value_338
            with _roots.heap.statement_context:
                value_360 = local_t2p_l11174_d1656c43ee_159
                if value_360:
                    try:
                        value_361 = local_t2p_l11175_8d69a409d8_195
                        local_t2p_l11182_a015e00c25_361 = value_361
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            value_363 = local_t2p_l11175_8d69a409d8_195
                            local_t2p_l11183_1be047e5dc_363 = value_363
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_365 = local_t2p_l11183_1be047e5dc_363
                                    value_366 = local_t2p_l11178_df3b6d75b1_285
                                    value_367 = value_365 <= value_366
                                    value_368 = value_367
                                finally:
                                    _roots.heap.poll()
                                if not value_368:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_369 = local_t2p_l11183_1be047e5dc_363
                                        value_370 = local_t2p_l11178_df3b6d75b1_285
                                        value_371 = value_369 == value_370
                                        value_372 = value_371
                                        if not value_371:
                                            value_373 = local_t2p_l11169_3675d3cdb6_8.get()
                                            _roots.operands[-1].append(value_373)
                                            if value_373 is None:
                                                raise PortableFault(1, None)
                                            value_374 = value_373.get()
                                            _roots.operands[-1].append(value_374)
                                            value_375 = local_t2p_l11183_1be047e5dc_363
                                            value_376 = _roots.keep(value_375)
                                            if math.isnan(value_376):
                                                value_376 = 0
                                            elif math.isinf(value_376):
                                                value_376 = ((1 << 64) - 1) if value_376 > 0 else 0
                                            else:
                                                value_376 = int(value_376)
                                            value_377 = int(value_376) & ((1 << 64) - 1)
                                            if value_377 < 0 or value_377 >= len(value_374.cells):
                                                raise PortableFault(1, None)
                                            value_378 = value_374.cells[value_377].get()
                                            value_379 = value_378 == 46.0
                                            value_372 = value_379
                                        if value_372:
                                            def value_380():
                                                nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11181_cc2a7215ea_358, local_t2p_l11182_a015e00c25_361, local_t2p_l11183_1be047e5dc_363
                                                with _roots.heap.statement_context:
                                                    value_381 = local_t2p_l11183_1be047e5dc_363
                                                    value_382 = local_t2p_l11182_a015e00c25_361
                                                    value_383 = value_381 - value_382
                                                    value_384 = value_383 >= 4.0
                                                    value_385 = value_384
                                                    if value_384:
                                                        value_386 = local_t2p_l11169_3675d3cdb6_8.get()
                                                        _roots.operands[-1].append(value_386)
                                                        value_387 = _Cell(value_386)
                                                        _roots.operands[-1].append(value_387)
                                                        value_388 = local_t2p_l11182_a015e00c25_361
                                                        value_389 = _Cell(value_388)
                                                        _roots.operands[-1].append(value_389)
                                                        value_390 = local_t2p_l11182_a015e00c25_361
                                                        value_391 = value_390 + 4.0
                                                        value_392 = _Cell(value_391)
                                                        _roots.operands[-1].append(value_392)
                                                        value_393 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_387, value_389, value_392)
                                                        value_394 = value_393 == "xn--"
                                                        value_385 = value_394
                                                    if value_385:
                                                        with _roots.heap.statement_context:
                                                            value_395 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                            _roots.operands[-1].append(value_395)
                                                            raise _Return(value_395)
                                                    else:
                                                        pass
                                                try:
                                                    value_396 = local_t2p_l11183_1be047e5dc_363
                                                    value_397 = value_396 + 1.0
                                                    local_t2p_l11182_a015e00c25_361 = value_397
                                                finally:
                                                    _roots.heap.poll()
                                            value_380()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_398 = local_t2p_l11183_1be047e5dc_363
                                        value_399 = value_398 + 1.0
                                        local_t2p_l11183_1be047e5dc_363 = value_399
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    try:
                        local_t2p_l11184_60e1c33cf0_399 = True
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            value_401 = local_t2p_l11179_12157e9c19_287
                            local_t2p_l11185_4063e984dc_401 = value_401
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_403 = local_t2p_l11185_4063e984dc_401
                                    value_404 = local_t2p_l11178_df3b6d75b1_285
                                    value_405 = value_403 < value_404
                                    value_406 = value_405
                                finally:
                                    _roots.heap.poll()
                                if not value_406:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_407 = local_t2p_l11169_3675d3cdb6_8.get()
                                        _roots.operands[-1].append(value_407)
                                        if value_407 is None:
                                            raise PortableFault(1, None)
                                        value_408 = value_407.get()
                                        _roots.operands[-1].append(value_408)
                                        value_409 = local_t2p_l11185_4063e984dc_401
                                        value_410 = _roots.keep(value_409)
                                        if math.isnan(value_410):
                                            value_410 = 0
                                        elif math.isinf(value_410):
                                            value_410 = ((1 << 64) - 1) if value_410 > 0 else 0
                                        else:
                                            value_410 = int(value_410)
                                        value_411 = int(value_410) & ((1 << 64) - 1)
                                        if value_411 < 0 or value_411 >= len(value_408.cells):
                                            raise PortableFault(1, None)
                                        value_412 = value_408.cells[value_411].get()
                                        value_413 = _Cell(value_412)
                                        _roots.operands[-1].append(value_413)
                                        value_414 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_413)
                                        value_415 = _roots.keep(not (value_414))
                                        if value_415:
                                            def value_416():
                                                nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11181_cc2a7215ea_358, local_t2p_l11182_a015e00c25_361, local_t2p_l11184_60e1c33cf0_399, local_t2p_l11185_4063e984dc_401
                                                try:
                                                    local_t2p_l11184_60e1c33cf0_399 = False
                                                finally:
                                                    _roots.heap.poll()
                                            value_416()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_417 = local_t2p_l11185_4063e984dc_401
                                        value_418 = value_417 + 1.0
                                        local_t2p_l11185_4063e984dc_401 = value_418
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_419 = local_t2p_l11184_60e1c33cf0_399
                        value_420 = value_419
                        if value_419:
                            value_421 = local_t2p_l11169_3675d3cdb6_8.get()
                            _roots.operands[-1].append(value_421)
                            value_422 = _Cell(value_421)
                            _roots.operands[-1].append(value_422)
                            value_423 = local_t2p_l11175_8d69a409d8_195
                            value_424 = _Cell(value_423)
                            _roots.operands[-1].append(value_424)
                            value_425 = local_t2p_l11178_df3b6d75b1_285
                            value_426 = _Cell(value_425)
                            _roots.operands[-1].append(value_426)
                            value_427 = fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, value_422, value_424, value_426)
                            value_428 = _roots.keep(not (value_427))
                            value_420 = value_428
                        if value_420:
                            with _roots.heap.statement_context:
                                value_429 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                _roots.operands[-1].append(value_429)
                                _roots.operands[0].append(value_429)
                                return value_429
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_430 = local_t2p_l11178_df3b6d75b1_285
                        value_431 = local_t2p_l11179_12157e9c19_287
                        value_432 = value_430 - value_431
                        value_433 = value_432 >= 2.0
                        value_434 = value_433
                        if value_433:
                            value_435 = local_t2p_l11169_3675d3cdb6_8.get()
                            _roots.operands[-1].append(value_435)
                            value_436 = _Cell(value_435)
                            _roots.operands[-1].append(value_436)
                            value_437 = local_t2p_l11179_12157e9c19_287
                            value_438 = _Cell(value_437)
                            _roots.operands[-1].append(value_438)
                            value_439 = local_t2p_l11179_12157e9c19_287
                            value_440 = value_439 + 2.0
                            value_441 = _Cell(value_440)
                            _roots.operands[-1].append(value_441)
                            value_442 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_436, value_438, value_441)
                            value_443 = value_442 == "0x"
                            value_434 = value_443
                        if value_434:
                            with _roots.heap.statement_context:
                                value_444 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                _roots.operands[-1].append(value_444)
                                _roots.operands[0].append(value_444)
                                return value_444
                        else:
                            pass
                else:
                    pass
            try:
                value_445 = local_t2p_l11181_cc2a7215ea_358
                local_t2p_l11186_96c6b1b43c_445 = value_445
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_447 = local_t2p_l11178_df3b6d75b1_285
                value_448 = local_t2p_l11176_b7273e441c_216
                value_449 = value_447 < value_448
                value_450 = value_449
                if value_449:
                    value_451 = local_t2p_l11178_df3b6d75b1_285
                    value_452 = value_451 + 1.0
                    value_453 = local_t2p_l11176_b7273e441c_216
                    value_454 = value_452 < value_453
                    value_450 = value_454
                if value_450:
                    try:
                        local_t2p_l11187_2ddbd020fd_454 = 0.0
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            value_456 = local_t2p_l11178_df3b6d75b1_285
                            value_457 = value_456 + 1.0
                            local_t2p_l11188_5101ae3b50_457 = value_457
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_459 = local_t2p_l11188_5101ae3b50_457
                                    value_460 = local_t2p_l11176_b7273e441c_216
                                    value_461 = value_459 < value_460
                                    value_462 = value_461
                                finally:
                                    _roots.heap.poll()
                                if not value_462:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_463 = local_t2p_l11169_3675d3cdb6_8.get()
                                        _roots.operands[-1].append(value_463)
                                        if value_463 is None:
                                            raise PortableFault(1, None)
                                        value_464 = value_463.get()
                                        _roots.operands[-1].append(value_464)
                                        value_465 = local_t2p_l11188_5101ae3b50_457
                                        value_466 = _roots.keep(value_465)
                                        if math.isnan(value_466):
                                            value_466 = 0
                                        elif math.isinf(value_466):
                                            value_466 = ((1 << 64) - 1) if value_466 > 0 else 0
                                        else:
                                            value_466 = int(value_466)
                                        value_467 = int(value_466) & ((1 << 64) - 1)
                                        if value_467 < 0 or value_467 >= len(value_464.cells):
                                            raise PortableFault(1, None)
                                        value_468 = value_464.cells[value_467].get()
                                        value_469 = _Cell(value_468)
                                        _roots.operands[-1].append(value_469)
                                        value_470 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_469)
                                        value_471 = _roots.keep(not (value_470))
                                        if value_471:
                                            def value_472():
                                                nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11181_cc2a7215ea_358, local_t2p_l11186_96c6b1b43c_445, local_t2p_l11187_2ddbd020fd_454, local_t2p_l11188_5101ae3b50_457
                                                with _roots.heap.statement_context:
                                                    value_473 = local_t2p_l11167_f5ba9d1677_0.get()
                                                    value_474 = _Cell(value_473)
                                                    _roots.operands[-1].append(value_474)
                                                    value_475 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_474)
                                                    _roots.operands[-1].append(value_475)
                                                    raise _Return(value_475)
                                            value_472()
                                        else:
                                            pass
                                    try:
                                        value_476 = local_t2p_l11187_2ddbd020fd_454
                                        value_477 = value_476 * 10.0
                                        value_478 = local_t2p_l11169_3675d3cdb6_8.get()
                                        if value_478 is None:
                                            raise PortableFault(1, None)
                                        value_479 = value_478.get()
                                        value_480 = local_t2p_l11188_5101ae3b50_457
                                        value_481 = value_480
                                        if math.isnan(value_481):
                                            value_481 = 0
                                        elif math.isinf(value_481):
                                            value_481 = ((1 << 64) - 1) if value_481 > 0 else 0
                                        else:
                                            value_481 = int(value_481)
                                        value_482 = int(value_481) & ((1 << 64) - 1)
                                        if value_482 < 0 or value_482 >= len(value_479.cells):
                                            raise PortableFault(1, None)
                                        value_483 = value_479.cells[value_482].get()
                                        value_484 = value_477 + value_483
                                        value_485 = value_484 - 48.0
                                        local_t2p_l11187_2ddbd020fd_454 = value_485
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_486 = local_t2p_l11187_2ddbd020fd_454
                                        value_487 = value_486 > 65535.0
                                        if value_487:
                                            def value_488():
                                                nonlocal local_t2p_l11171_03c57a678b_84, local_t2p_l11173_5d3c11fe67_147, local_t2p_l11174_d1656c43ee_159, local_t2p_l11175_8d69a409d8_195, local_t2p_l11176_b7273e441c_216, local_t2p_l11178_df3b6d75b1_285, local_t2p_l11179_12157e9c19_287, local_t2p_l11181_cc2a7215ea_358, local_t2p_l11186_96c6b1b43c_445, local_t2p_l11187_2ddbd020fd_454, local_t2p_l11188_5101ae3b50_457
                                                with _roots.heap.statement_context:
                                                    value_489 = local_t2p_l11167_f5ba9d1677_0.get()
                                                    value_490 = _Cell(value_489)
                                                    _roots.operands[-1].append(value_490)
                                                    value_491 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_490)
                                                    _roots.operands[-1].append(value_491)
                                                    raise _Return(value_491)
                                            value_488()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_492 = local_t2p_l11188_5101ae3b50_457
                                        value_493 = value_492 + 1.0
                                        local_t2p_l11188_5101ae3b50_457 = value_493
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    try:
                        value_494 = local_t2p_l11173_5d3c11fe67_147
                        value_495 = value_494 == "http"
                        value_496 = value_495
                        if not value_495:
                            value_497 = local_t2p_l11173_5d3c11fe67_147
                            value_498 = value_497 == "ws"
                            value_496 = value_498
                        value_499 = value_496
                        if value_496:
                            value_500 = local_t2p_l11187_2ddbd020fd_454
                            value_501 = value_500 == 80.0
                            value_499 = value_501
                        value_502 = value_499
                        if not value_499:
                            value_503 = local_t2p_l11173_5d3c11fe67_147
                            value_504 = value_503 == "https"
                            value_505 = value_504
                            if not value_504:
                                value_506 = local_t2p_l11173_5d3c11fe67_147
                                value_507 = value_506 == "wss"
                                value_505 = value_507
                            value_508 = value_505
                            if value_505:
                                value_509 = local_t2p_l11187_2ddbd020fd_454
                                value_510 = value_509 == 443.0
                                value_508 = value_510
                            value_502 = value_508
                        local_t2p_l11189_e1bbf56155_510 = value_502
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_512 = local_t2p_l11189_e1bbf56155_510
                        value_513 = _roots.keep(not (value_512))
                        if value_513:
                            with _roots.heap.statement_context:
                                value_514 = local_t2p_l11186_96c6b1b43c_445
                                with _roots.heap.scope_context:
                                    try:
                                        value_515 = local_t2p_l11187_2ddbd020fd_454
                                        local_t2p_l11190_759efc6a9b_515 = value_515
                                    finally:
                                        _roots.heap.poll()
                                    value_517 = local_t2p_l11190_759efc6a9b_515
                                    value_518 = value_517 == 0.0
                                    if value_518:
                                        value_519 = "0"
                                    else:
                                        value_520 = local_t2p_l11190_759efc6a9b_515
                                        value_521 = _roots.keep(_t2p_float_text(value_520, 64, "Decimal"))
                                        value_519 = value_521
                                    value_522 = _roots.keep(value_519)
                                value_523 = ":" + value_522
                                value_524 = value_514 + value_523
                                local_t2p_l11186_96c6b1b43c_445 = value_524
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_525 = local_t2p_l11173_5d3c11fe67_147
                        value_526 = value_525 + ":"
                        value_527 = local_t2p_l11181_cc2a7215ea_358
                        value_528 = local_t2p_l11186_96c6b1b43c_445
                        value_529 = local_t2p_l11174_d1656c43ee_159
                        if value_529:
                            value_531 = local_t2p_l11173_5d3c11fe67_147
                            value_532 = value_531 + "://"
                            value_533 = local_t2p_l11186_96c6b1b43c_445
                            value_534 = value_532 + value_533
                            value_530 = value_534
                        else:
                            value_530 = "null"
                        value_535 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8(value_526, value_527, value_528, value_530))
                        local_t2p_l11191_2fa0bad42b_535 = _roots.bind(_Cell(value_535))
                    value_537 = _roots.keep(local_t2p_l11191_2fa0bad42b_535)
                    value_538 = _roots.keep(value_537)
                _roots.operands[0].append(value_538)
                return value_538
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7(state, local_t2p_l11192_edf545c8b9_0, local_t2p_l11193_3a33a9b3b3_1) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = True
    with state._heap.frame(state, (local_t2p_l11192_edf545c8b9_0, local_t2p_l11193_3a33a9b3b3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = [_Cell(item) for item in ("protocol", "host", "hostname", "origin", "href",)]
                        value_4 = _Vector(value_3, 5)
                        local_t2p_l11194_b265d88584_4 = _roots.bind(_Cell(value_4))
                    finally:
                        _roots.heap.poll()
                    value_6 = _roots.keep(local_t2p_l11194_b265d88584_4)
                    value_7 = _roots.keep(value_6)
                local_t2p_l11195_02f6e5dd62_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11196_91fa861320_8 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l11196_91fa861320_8
                            value_11 = local_t2p_l11195_02f6e5dd62_7.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            _roots.heap.poll()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l11195_02f6e5dd62_7.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = local_t2p_l11196_91fa861320_8
                                    value_21 = value_20
                                    if math.isnan(value_21):
                                        value_21 = 0
                                    elif math.isinf(value_21):
                                        value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                    else:
                                        value_21 = int(value_21)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    if value_22 < 0 or value_22 >= len(value_19.cells):
                                        raise PortableFault(1, None)
                                    value_23 = value_19.cells[value_22].get()
                                    local_t2p_l11197_4138c4ba76_23 = value_23
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l11197_4138c4ba76_23
                                    value_26 = "URL.views." + value_25
                                    value_27 = value_26 + ".get"
                                    value_28 = _Cell(value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l11193_3a33a9b3b3_1.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _roots.operands[-1].append(value_30)
                                    value_31 = local_t2p_l11197_4138c4ba76_23
                                    value_32 = _Cell(value_31)
                                    _roots.operands[-1].append(value_32)
                                    def value_33(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_34 = capture0.get()
                                            value_35 = _Cell(value_34)
                                            value_36 = capture1.get()
                                            value_37 = _Cell(value_36)
                                            return value_33(value_35, value_37)
                                        return _Function(fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa, invoke, clone, state._function_code(fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa), (state, capture0, capture1,))
                                    value_38 = _roots.keep(value_33(value_30, value_32))
                                    value_39 = _Cell(value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_28, value_39)
                                    _roots.operands[-1].append(value_40)
                                    local_t2p_l11198_66fb6da595_40 = _roots.bind(_Cell(value_40))
                                try:
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    local_t2p_l11199_609be130ca_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l11197_4138c4ba76_23
                                    value_45 = value_44 != "origin"
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l11196_91fa861320_8, local_t2p_l11197_4138c4ba76_23
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l11197_4138c4ba76_23
                                                value_48 = "URL.views." + value_47
                                                value_49 = value_48 + ".set"
                                                value_50 = _Cell(value_49)
                                                _roots.operands[-1].append(value_50)
                                                def value_51():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_51()
                                                    return _Function(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, invoke, clone, state._function_code(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b), (state, ))
                                                value_52 = _roots.keep(value_51())
                                                value_53 = _Cell(value_52)
                                                _roots.operands[-1].append(value_53)
                                                value_54 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_50, value_53)
                                                _roots.operands[-1].append(value_54)
                                                local_t2p_l11199_609be130ca_42.value = _storage._store_37f69ecb266d05(local_t2p_l11199_609be130ca_42.value, value_54)
                                        value_46()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l11192_edf545c8b9_0.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l11197_4138c4ba76_23
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = local_t2p_l11198_66fb6da595_40.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = local_t2p_l11199_609be130ca_42.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(True)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _Cell(True)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_57, value_59, value_62, value_65, value_66, value_67)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_69 = local_t2p_l11196_91fa861320_8
                                value_70 = value_69 + 1.0
                                local_t2p_l11196_91fa861320_8 = value_70
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a(state, local_t2p_l11200_5d18f580e6_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a"
    with state._heap.frame(state, (local_t2p_l11200_5d18f580e6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11200_5d18f580e6_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l11201_0f0d237227_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l11201_0f0d237227_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l11202_48c47e5f42_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l11202_48c47e5f42_8.get()
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(len(value_11.cells))
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l11202_48c47e5f42_8.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _roots.keep(0.0)
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_21 = value_18.cells[value_20].get()
                    value_22 = value_21 != 47.0
                    value_16 = value_22
                if value_16:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l11203_23e4de2771_22 = 1.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11204_0d91fe6ef1_23 = 1.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_25 = local_t2p_l11204_0d91fe6ef1_23
                            value_26 = local_t2p_l11202_48c47e5f42_8.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 <= value_30
                            value_32 = value_31
                        finally:
                            _roots.heap.poll()
                        if not value_32:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l11204_0d91fe6ef1_23
                                value_34 = local_t2p_l11202_48c47e5f42_8.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _roots.keep(len(value_35.cells))
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = float(value_37)
                                value_39 = value_33 == value_38
                                value_40 = value_39
                                if not value_39:
                                    value_41 = local_t2p_l11202_48c47e5f42_8.get()
                                    _roots.operands[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _roots.operands[-1].append(value_42)
                                    value_43 = local_t2p_l11204_0d91fe6ef1_23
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
                                    value_47 = value_46 == 47.0
                                    value_40 = value_47
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l11204_0d91fe6ef1_23
                                        value_49 = local_t2p_l11203_23e4de2771_22
                                        value_50 = value_48 == value_49
                                        value_51 = value_50
                                        if value_50:
                                            value_52 = local_t2p_l11204_0d91fe6ef1_23
                                            value_53 = local_t2p_l11202_48c47e5f42_8.get()
                                            _roots.operands[-1].append(value_53)
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _roots.operands[-1].append(value_54)
                                            value_55 = _roots.keep(len(value_54.cells))
                                            value_56 = int(value_55) & ((1 << 64) - 1)
                                            value_57 = float(value_56)
                                            value_58 = value_52 < value_57
                                            value_51 = value_58
                                        value_59 = value_51
                                        if not value_51:
                                            value_60 = local_t2p_l11204_0d91fe6ef1_23
                                            value_61 = local_t2p_l11203_23e4de2771_22
                                            value_62 = value_60 - value_61
                                            value_63 = value_62 == 1.0
                                            value_64 = value_63
                                            if value_63:
                                                value_65 = local_t2p_l11202_48c47e5f42_8.get()
                                                _roots.operands[-1].append(value_65)
                                                if value_65 is None:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65.get()
                                                _roots.operands[-1].append(value_66)
                                                value_67 = local_t2p_l11203_23e4de2771_22
                                                value_68 = _roots.keep(value_67)
                                                if math.isnan(value_68):
                                                    value_68 = 0
                                                elif math.isinf(value_68):
                                                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                                else:
                                                    value_68 = int(value_68)
                                                value_69 = int(value_68) & ((1 << 64) - 1)
                                                if value_69 < 0 or value_69 >= len(value_66.cells):
                                                    raise PortableFault(1, None)
                                                value_70 = value_66.cells[value_69].get()
                                                value_71 = value_70 == 46.0
                                                value_64 = value_71
                                            value_59 = value_64
                                        value_72 = value_59
                                        if not value_59:
                                            value_73 = local_t2p_l11204_0d91fe6ef1_23
                                            value_74 = local_t2p_l11203_23e4de2771_22
                                            value_75 = value_73 - value_74
                                            value_76 = value_75 == 2.0
                                            value_77 = value_76
                                            if value_76:
                                                value_78 = local_t2p_l11202_48c47e5f42_8.get()
                                                _roots.operands[-1].append(value_78)
                                                if value_78 is None:
                                                    raise PortableFault(1, None)
                                                value_79 = value_78.get()
                                                _roots.operands[-1].append(value_79)
                                                value_80 = local_t2p_l11203_23e4de2771_22
                                                value_81 = _roots.keep(value_80)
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
                                                value_84 = value_83 == 46.0
                                                value_77 = value_84
                                            value_85 = value_77
                                            if value_77:
                                                value_86 = local_t2p_l11202_48c47e5f42_8.get()
                                                _roots.operands[-1].append(value_86)
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                _roots.operands[-1].append(value_87)
                                                value_88 = local_t2p_l11203_23e4de2771_22
                                                value_89 = value_88 + 1.0
                                                value_90 = _roots.keep(value_89)
                                                if math.isnan(value_90):
                                                    value_90 = 0
                                                elif math.isinf(value_90):
                                                    value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                                else:
                                                    value_90 = int(value_90)
                                                value_91 = int(value_90) & ((1 << 64) - 1)
                                                if value_91 < 0 or value_91 >= len(value_87.cells):
                                                    raise PortableFault(1, None)
                                                value_92 = value_87.cells[value_91].get()
                                                value_93 = value_92 == 46.0
                                                value_85 = value_93
                                            value_72 = value_85
                                        if value_72:
                                            def value_94():
                                                nonlocal local_t2p_l11203_23e4de2771_22, local_t2p_l11204_0d91fe6ef1_23
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_94()
                                        else:
                                            pass
                                    try:
                                        value_95 = local_t2p_l11204_0d91fe6ef1_23
                                        value_96 = value_95 + 1.0
                                        local_t2p_l11203_23e4de2771_22 = value_96
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    try:
                                        value_97 = local_t2p_l11202_48c47e5f42_8.get()
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        value_99 = local_t2p_l11204_0d91fe6ef1_23
                                        value_100 = value_99
                                        if math.isnan(value_100):
                                            value_100 = 0
                                        elif math.isinf(value_100):
                                            value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                        else:
                                            value_100 = int(value_100)
                                        value_101 = int(value_100) & ((1 << 64) - 1)
                                        if value_101 < 0 or value_101 >= len(value_98.cells):
                                            raise PortableFault(1, None)
                                        value_102 = value_98.cells[value_101].get()
                                        local_t2p_l11205_852a4a36bf_102 = value_102
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_104 = local_t2p_l11205_852a4a36bf_102
                                        value_105 = _Cell(value_104)
                                        _roots.operands[-1].append(value_105)
                                        value_106 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_105)
                                        value_107 = _roots.keep(not (value_106))
                                        value_108 = value_107
                                        if value_107:
                                            value_109 = local_t2p_l11205_852a4a36bf_102
                                            value_110 = _Cell(value_109)
                                            _roots.operands[-1].append(value_110)
                                            value_111 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_110)
                                            value_112 = _roots.keep(not (value_111))
                                            value_108 = value_112
                                        value_113 = value_108
                                        if value_108:
                                            value_114 = local_t2p_l11205_852a4a36bf_102
                                            value_115 = value_114 != 45.0
                                            value_113 = value_115
                                        value_116 = value_113
                                        if value_113:
                                            value_117 = local_t2p_l11205_852a4a36bf_102
                                            value_118 = value_117 != 46.0
                                            value_116 = value_118
                                        value_119 = value_116
                                        if value_116:
                                            value_120 = local_t2p_l11205_852a4a36bf_102
                                            value_121 = value_120 != 95.0
                                            value_119 = value_121
                                        value_122 = value_119
                                        if value_119:
                                            value_123 = local_t2p_l11205_852a4a36bf_102
                                            value_124 = value_123 != 126.0
                                            value_122 = value_124
                                        if value_122:
                                            def value_125():
                                                nonlocal local_t2p_l11203_23e4de2771_22, local_t2p_l11204_0d91fe6ef1_23, local_t2p_l11205_852a4a36bf_102
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_125()
                                        else:
                                            pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_126 = local_t2p_l11204_0d91fe6ef1_23
                                value_127 = value_126 + 1.0
                                local_t2p_l11204_0d91fe6ef1_23 = value_127
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa(state, local_t2p_l11206_93a62e0da7_0, local_t2p_l11207_ab4b4ee46d_1, local_t2p_l11208_62878ba059_2, local_t2p_l11209_5a2767cf72_3, local_t2p_l11210_cb5cbab717_4, local_t2p_l11211_feb802345f_5):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa"
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = True
    with state._heap.frame(state, (local_t2p_l11206_93a62e0da7_0, local_t2p_l11207_ab4b4ee46d_1, local_t2p_l11208_62878ba059_2, local_t2p_l11209_5a2767cf72_3, local_t2p_l11210_cb5cbab717_4, local_t2p_l11211_feb802345f_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11206_93a62e0da7_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l11210_cb5cbab717_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, value_8, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l11212_b428d23540_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l11207_ab4b4ee46d_1.get()
                value_15 = value_14 == "href"
                if value_15:
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l11212_b428d23540_12.get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        value_19 = value_18 == ""
                        if value_19:
                            value_21 = _Cell("t2p: URL serialization needs its original path protocol")
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_21)
                            _roots.operands[-1].append(value_22)
                            value_20 = value_22
                        else:
                            value_23 = local_t2p_l11212_b428d23540_12.get()
                            _roots.operands[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_26)
                            _roots.operands[-1].append(value_27)
                            value_20 = value_27
                        _roots.operands[0].append(value_20)
                        return value_20
                else:
                    pass
            try:
                value_28 = local_t2p_l11212_b428d23540_12.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                local_t2p_l11213_3f31f6a5f1_30 = _roots.bind(_Cell(value_30))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_32 = local_t2p_l11207_ab4b4ee46d_1.get()
                value_33 = value_32 == "protocol"
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l11213_3f31f6a5f1_30.get()
                        _roots.operands[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_37)
                        _roots.operands[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = local_t2p_l11207_ab4b4ee46d_1.get()
                value_40 = value_39 == "host"
                if value_40:
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l11213_3f31f6a5f1_30.get()
                        _roots.operands[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_44)
                        _roots.operands[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l11207_ab4b4ee46d_1.get()
                value_47 = value_46 == "hostname"
                if value_47:
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l11213_3f31f6a5f1_30.get()
                        _roots.operands[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_51)
                        _roots.operands[-1].append(value_52)
                        _roots.operands[0].append(value_52)
                        return value_52
                else:
                    pass
            with _roots.heap.statement_context:
                value_53 = local_t2p_l11213_3f31f6a5f1_30.get()
                _roots.operands[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _roots.operands[-1].append(value_54)
                value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_56)
                _roots.operands[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, local_t2p_l11214_5784cbc91a_0, local_t2p_l11215_59f1656657_1, local_t2p_l11216_c4037145b8_2, local_t2p_l11217_14ad428a93_3):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b"
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = True
    with state._heap.frame(state, (local_t2p_l11214_5784cbc91a_0, local_t2p_l11215_59f1656657_1, local_t2p_l11216_c4037145b8_2, local_t2p_l11217_14ad428a93_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("t2p: URL setters require mutable URL state")
                _roots.operands[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value
