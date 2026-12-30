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
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(_WeakMap(state._heap))
                        value_2 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsMainU_6015435428(value_1))
                        local_t2p_l22468_ff3af2a4a2_2 = _roots.bind(_Cell(value_2))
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
                    value_4 = _roots.keep(local_t2p_l22468_ff3af2a4a2_2)
                    value_5 = value_4
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, local_t2p_l22469_53f6334fe4_0, local_t2p_l22470_d8ea0e7852_1, local_t2p_l22471_06ba44f8f9_2) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282 = True
    with state._heap.frame(state, (local_t2p_l22469_53f6334fe4_0, local_t2p_l22470_d8ea0e7852_1, local_t2p_l22471_06ba44f8f9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22470_d8ea0e7852_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: URL wrapper requires an object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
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
                value_9 = local_t2p_l22469_53f6334fe4_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l22470_d8ea0e7852_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12.tag != 7:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l22471_06ba44f8f9_2.get()
                _stmt_stack[-1].append(value_14)
                if not isinstance(value_11, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_11.check(state._heap, value_13, 1, "t2p: invalid weak-table handle")
                value_11.set_entry(value_13, value_14)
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

def fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba(state, local_t2p_l22472_7c43277aec_0, local_t2p_l22473_00c5de287f_1) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba"
    with state._heap.frame(state, (local_t2p_l22472_7c43277aec_0, local_t2p_l22473_00c5de287f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22473_00c5de287f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l22472_7c43277aec_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l22473_00c5de287f_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                return value_6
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

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, local_t2p_l22474_4ac480225b_0, local_t2p_l22475_cf4d3dcb93_1):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60 = True
    with state._heap.frame(state, (local_t2p_l22474_4ac480225b_0, local_t2p_l22475_cf4d3dcb93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_3 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                                local_t2p_l22476_4b34416870_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l22476_4b34416870_3)
                            value_6 = value_5
                        value_7 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1("", "", False, value_6))
                        local_t2p_l22477_85c400612e_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l22477_85c400612e_7)
                    value_10 = value_9
                local_t2p_l22478_0ad7e26950_10 = value_10
                _roots.scopes[-1].append(local_t2p_l22478_0ad7e26950_10)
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
                value_12 = local_t2p_l22475_cf4d3dcb93_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l22474_4ac480225b_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l22475_cf4d3dcb93_1.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19.tag != 7:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    _stmt_stack[-1].append(value_20)
                    if not isinstance(value_18, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                    value_21 = id(value_20) in value_18.entries
                    value_15 = value_21
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l22474_4ac480225b_0.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l22475_cf4d3dcb93_1.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25.tag != 7:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l22478_0ad7e26950_10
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
                value_31 = local_t2p_l22475_cf4d3dcb93_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 1
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("Cannot read properties of null (reading '#context')")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
                        _stmt_stack[-1].append(value_35)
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
                value_36 = local_t2p_l22475_cf4d3dcb93_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                value_38 = value_37 == 0
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = _Cell("Cannot read properties of undefined (reading '#context')")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39)
                        _stmt_stack[-1].append(value_40)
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
                value_41 = _Cell("Cannot read private member #context from an object whose class did not declare it")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_41)
                _stmt_stack[-1].append(value_42)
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
                value_43 = local_t2p_l22478_0ad7e26950_10
                _roots.operands[0].append(value_43)
                return value_43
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

def fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, local_t2p_l22479_6f71e0dfef_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22479_6f71e0dfef_0.get()
            value_3 = value_2 >= 65.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l22479_6f71e0dfef_0.get()
                value_6 = value_5 <= 90.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l22479_6f71e0dfef_0.get()
                value_9 = value_8 >= 97.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l22479_6f71e0dfef_0.get()
                    value_12 = value_11 <= 122.0
                    value_10 = value_12
                value_7 = value_10
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22479_6f71e0dfef_0, _leaf_result))

def fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, local_t2p_l22480_0d5838993b_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22480_0d5838993b_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l22480_0d5838993b_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22480_0d5838993b_0, _leaf_result))

_linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = False
def fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111"
    global _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: URL authority requires its wider WHATWG parsing profile")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                        local_t2p_l22481_e35ca3e379_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l22481_e35ca3e379_3)
                    value_6 = value_5
                _roots.operands[0].append(value_6)
                return value_6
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

_linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = False
def fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, local_t2p_l22482_6391b312ad_0):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da"
    global _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da = True
    with state._heap.frame(state, (local_t2p_l22482_6391b312ad_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("Invalid URL")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l22483_8ef6243466_5 = value_5
                _roots.scopes[-1].append(local_t2p_l22483_8ef6243466_5)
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
                value_7 = local_t2p_l22483_8ef6243466_5
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("code")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ERR_INVALID_URL")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, value_10, value_13)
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
                value_15 = local_t2p_l22483_8ef6243466_5
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("input")
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l22482_6391b312ad_0.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, value_18, value_22)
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
                value_24 = local_t2p_l22483_8ef6243466_5
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_26)
                _stmt_stack[-1].append(value_27)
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
                        value_28 = Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("", "", "", "")
                        local_t2p_l22484_8eb74f7b43_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l22484_8eb74f7b43_28)
                    value_31 = value_30
                _roots.operands[0].append(value_31)
                return value_31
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

def fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, local_t2p_l22485_4893a027ae_0, local_t2p_l22486_f93b0ea145_1, local_t2p_l22487_3520752f64_2) -> str:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7"
    with state._heap.frame(state, (local_t2p_l22485_4893a027ae_0, local_t2p_l22486_f93b0ea145_1, local_t2p_l22487_3520752f64_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l22488_dfd102fe33_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l22488_dfd102fe33_4)
                    value_7 = value_6
                local_t2p_l22489_07e4b449e1_7 = value_7
                _roots.scopes[-1].append(local_t2p_l22489_07e4b449e1_7)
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
                    value_9 = local_t2p_l22486_f93b0ea145_1.get()
                    local_t2p_l22490_4f0eafcc5a_9 = value_9
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l22490_4f0eafcc5a_9
                            value_12 = local_t2p_l22487_3520752f64_2.get()
                            value_13 = value_11 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            try:
                                value_15 = local_t2p_l22485_4893a027ae_0.get()
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                value_17 = local_t2p_l22490_4f0eafcc5a_9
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
                                local_t2p_l22491_578115b317_20 = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l22489_07e4b449e1_7
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l22491_578115b317_20
                                value_25 = value_24 >= 65.0
                                value_26 = value_25
                                if value_25:
                                    value_27 = local_t2p_l22491_578115b317_20
                                    value_28 = value_27 <= 90.0
                                    value_26 = value_28
                                if value_26:
                                    value_30 = local_t2p_l22491_578115b317_20
                                    value_31 = value_30 + 32.0
                                    value_29 = value_31
                                else:
                                    value_32 = local_t2p_l22491_578115b317_20
                                    value_29 = value_32
                                value_33 = value_23.capacity
                                try:
                                    value_23.cells.append(_Cell(value_29))
                                    value_34 = len(value_23.cells)
                                    value_23.capacity = value_33 if value_34 <= value_33 else max(value_34, max(1, value_33 * 2))
                                    if value_23.capacity != value_33:
                                        value_23.owner = object()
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
                                value_35 = local_t2p_l22490_4f0eafcc5a_9
                                value_36 = value_35 + 1.0
                                local_t2p_l22490_4f0eafcc5a_9 = value_36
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
                value_37 = local_t2p_l22489_07e4b449e1_7
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = 0.0
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                value_41 = local_t2p_l22489_07e4b449e1_7
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45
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
                    value_51 = int(value_50)
                    value_48.append(value_51 & 255)
                    value_48.append(value_51 >> 8)
                try:
                    value_52 = value_48.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_52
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

def fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, local_t2p_l22492_fe182f8dd7_0, local_t2p_l22493_cc9e23c94a_1, local_t2p_l22494_a66e8f7403_2) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634"
    with state._heap.frame(state, (local_t2p_l22492_fe182f8dd7_0, local_t2p_l22493_cc9e23c94a_1, local_t2p_l22494_a66e8f7403_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l22495_4b74d6984e_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l22493_cc9e23c94a_1.get()
                local_t2p_l22496_94eed2688e_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_7 = local_t2p_l22496_94eed2688e_5
                        value_8 = local_t2p_l22494_a66e8f7403_2.get()
                        value_9 = value_7 < value_8
                        value_10 = value_9
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_10:
                        break
                    try:
                        try:
                            value_11 = local_t2p_l22496_94eed2688e_5
                            local_t2p_l22497_cbecfcd698_11 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            local_t2p_l22498_9a1037e4ce_12 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l22496_94eed2688e_5
                                    value_15 = local_t2p_l22494_a66e8f7403_2.get()
                                    value_16 = value_14 < value_15
                                    value_17 = value_16
                                    if value_16:
                                        value_18 = local_t2p_l22492_fe182f8dd7_0.get()
                                        _stmt_stack[-1].append(value_18)
                                        if value_18 is None:
                                            raise PortableFault(1, None)
                                        value_19 = value_18.get()
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l22496_94eed2688e_5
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
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_24)
                                        value_17 = value_25
                                    value_26 = value_17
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
                                if not value_26:
                                    break
                                try:
                                    try:
                                        value_27 = local_t2p_l22498_9a1037e4ce_12
                                        value_28 = value_27 * 10.0
                                        value_29 = local_t2p_l22492_fe182f8dd7_0.get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = local_t2p_l22496_94eed2688e_5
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
                                        local_t2p_l22498_9a1037e4ce_12 = value_36
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_37 = local_t2p_l22496_94eed2688e_5
                                        value_38 = value_37 + 1.0
                                        local_t2p_l22496_94eed2688e_5 = value_38
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                            value_39 = local_t2p_l22496_94eed2688e_5
                            value_40 = local_t2p_l22497_cbecfcd698_11
                            value_41 = value_39 == value_40
                            value_42 = value_41
                            if not value_41:
                                value_43 = local_t2p_l22498_9a1037e4ce_12
                                value_44 = value_43 > 255.0
                                value_42 = value_44
                            value_45 = value_42
                            if not value_42:
                                value_46 = local_t2p_l22496_94eed2688e_5
                                value_47 = local_t2p_l22497_cbecfcd698_11
                                value_48 = value_46 - value_47
                                value_49 = value_48 > 1.0
                                value_50 = value_49
                                if value_49:
                                    value_51 = local_t2p_l22492_fe182f8dd7_0.get()
                                    _stmt_stack[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l22497_cbecfcd698_11
                                    value_54 = value_53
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
                            value_58 = local_t2p_l22495_4b74d6984e_3
                            value_59 = value_58 + 1.0
                            local_t2p_l22495_4b74d6984e_3 = value_59
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l22496_94eed2688e_5
                            value_61 = local_t2p_l22494_a66e8f7403_2.get()
                            value_62 = value_60 == value_61
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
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
                            value_63 = local_t2p_l22492_fe182f8dd7_0.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l22496_94eed2688e_5
                            value_66 = value_65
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
                                value_71 = local_t2p_l22496_94eed2688e_5
                                value_72 = value_71 + 1.0
                                value_73 = local_t2p_l22494_a66e8f7403_2.get()
                                value_74 = value_72 == value_73
                                value_70 = value_74
                            if value_70:
                                try:
                                    return False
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
                            value_75 = local_t2p_l22496_94eed2688e_5
                            value_76 = value_75 + 1.0
                            local_t2p_l22496_94eed2688e_5 = value_76
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                value_77 = local_t2p_l22495_4b74d6984e_3
                value_78 = value_77 == 4.0
                return value_78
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

def fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, local_t2p_l22499_ba401adfc4_0):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3"
    with state._heap.frame(state, (local_t2p_l22499_ba401adfc4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l22499_ba401adfc4_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l22500_e89e25409b_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l22500_e89e25409b_5)
                    value_8 = value_7
                local_t2p_l22501_9fb6b9b86b_8 = _roots.bind(_Cell(value_8))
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
                    local_t2p_l22502_7739ad935f_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l22502_7739ad935f_9
                            value_12 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l22501_9fb6b9b86b_8.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l22502_7739ad935f_9
                                value_22 = value_21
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
                                    value_27 = local_t2p_l22501_9fb6b9b86b_8.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l22502_7739ad935f_9
                                    value_30 = value_29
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
                                    value_35 = local_t2p_l22501_9fb6b9b86b_8.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l22502_7739ad935f_9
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
                                    value_41 = value_40 == 92.0
                                    value_34 = value_41
                                if value_34:
                                    with _roots.heap.statement_context:
                                        value_42 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                        _stmt_stack[-1].append(value_42)
                                        _roots.operands[0].append(value_42)
                                        return value_42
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
                                value_43 = local_t2p_l22502_7739ad935f_9
                                value_44 = value_43 + 1.0
                                local_t2p_l22502_7739ad935f_9 = value_44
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
                value_45 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = len(value_46.cells)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = float(value_48)
                value_50 = value_49 == 0.0
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l22499_ba401adfc4_0.get()
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_52)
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
                value_54 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = 0.0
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
                    value_61 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_63)
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    _stmt_stack[-1].append(value_64)
                    value_65 = len(value_64.cells)
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    value_67 = float(value_66)
                    value_68 = value_67 - 1.0
                    value_69 = value_68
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
                    _stmt_stack.append([])
                    try:
                        value_73 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _stmt_stack[-1].append(value_73)
                        _roots.operands[0].append(value_73)
                        return value_73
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
                value_74 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = 0.0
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
                _stmt_stack[-1].append(value_79)
                value_80 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_79)
                value_81 = not (value_80)
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l22499_ba401adfc4_0.get()
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        _roots.operands[0].append(value_84)
                        return value_84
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
                local_t2p_l22503_30f606e063_84 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_86 = local_t2p_l22503_30f606e063_84
                        value_87 = local_t2p_l22501_9fb6b9b86b_8.get()
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        value_89 = len(value_88.cells)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = float(value_90)
                        value_92 = value_86 < value_91
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94.get()
                            value_96 = local_t2p_l22503_30f606e063_84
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
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_101:
                        break
                    try:
                        try:
                            value_102 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            value_104 = local_t2p_l22503_30f606e063_84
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
                            local_t2p_l22504_6f7404a6ff_107 = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l22504_6f7404a6ff_107
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_110)
                            value_112 = not (value_111)
                            value_113 = value_112
                            if value_112:
                                value_114 = local_t2p_l22504_6f7404a6ff_107
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_115)
                                value_117 = not (value_116)
                                value_113 = value_117
                            value_118 = value_113
                            if value_113:
                                value_119 = local_t2p_l22504_6f7404a6ff_107
                                value_120 = value_119 != 43.0
                                value_118 = value_120
                            value_121 = value_118
                            if value_118:
                                value_122 = local_t2p_l22504_6f7404a6ff_107
                                value_123 = value_122 != 45.0
                                value_121 = value_123
                            value_124 = value_121
                            if value_121:
                                value_125 = local_t2p_l22504_6f7404a6ff_107
                                value_126 = value_125 != 46.0
                                value_124 = value_126
                            if value_124:
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l22499_ba401adfc4_0.get()
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    _roots.operands[0].append(value_129)
                                    return value_129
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
                            value_130 = local_t2p_l22503_30f606e063_84
                            value_131 = value_130 + 1.0
                            local_t2p_l22503_30f606e063_84 = value_131
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                value_132 = local_t2p_l22503_30f606e063_84
                value_133 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_133)
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133.get()
                _stmt_stack[-1].append(value_134)
                value_135 = len(value_134.cells)
                value_136 = int(value_135) & ((1 << 64) - 1)
                value_137 = float(value_136)
                value_138 = value_132 == value_137
                if value_138:
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l22499_ba401adfc4_0.get()
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_140)
                        _stmt_stack[-1].append(value_141)
                        _roots.operands[0].append(value_141)
                        return value_141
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
                value_142 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(0.0)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l22503_30f606e063_84
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_143, value_144, value_146)
                local_t2p_l22505_840e2a969e_147 = value_147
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
                value_149 = local_t2p_l22505_840e2a969e_147
                value_150 = value_149 == "http"
                value_151 = value_150
                if not value_150:
                    value_152 = local_t2p_l22505_840e2a969e_147
                    value_153 = value_152 == "https"
                    value_151 = value_153
                value_154 = value_151
                if not value_151:
                    value_155 = local_t2p_l22505_840e2a969e_147
                    value_156 = value_155 == "ws"
                    value_154 = value_156
                value_157 = value_154
                if not value_154:
                    value_158 = local_t2p_l22505_840e2a969e_147
                    value_159 = value_158 == "wss"
                    value_157 = value_159
                local_t2p_l22506_c30291481b_159 = value_157
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_161 = local_t2p_l22506_c30291481b_159
                value_162 = not (value_161)
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l22505_840e2a969e_147
                    value_165 = value_164 != "dsh-app"
                    value_163 = value_165
                if value_163:
                    _stmt_stack.append([])
                    try:
                        value_166 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _stmt_stack[-1].append(value_166)
                        _roots.operands[0].append(value_166)
                        return value_166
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
                value_167 = local_t2p_l22503_30f606e063_84
                value_168 = value_167 + 2.0
                value_169 = local_t2p_l22501_9fb6b9b86b_8.get()
                _stmt_stack[-1].append(value_169)
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _stmt_stack[-1].append(value_170)
                value_171 = len(value_170.cells)
                value_172 = int(value_171) & ((1 << 64) - 1)
                value_173 = float(value_172)
                value_174 = value_168 >= value_173
                value_175 = value_174
                if not value_174:
                    value_176 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_176)
                    if value_176 is None:
                        raise PortableFault(1, None)
                    value_177 = value_176.get()
                    _stmt_stack[-1].append(value_177)
                    value_178 = local_t2p_l22503_30f606e063_84
                    value_179 = value_178 + 1.0
                    value_180 = value_179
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
                    value_185 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_185)
                    if value_185 is None:
                        raise PortableFault(1, None)
                    value_186 = value_185.get()
                    _stmt_stack[-1].append(value_186)
                    value_187 = local_t2p_l22503_30f606e063_84
                    value_188 = value_187 + 2.0
                    value_189 = value_188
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
                    _stmt_stack.append([])
                    try:
                        value_193 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _stmt_stack[-1].append(value_193)
                        _roots.operands[0].append(value_193)
                        return value_193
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
                value_194 = local_t2p_l22503_30f606e063_84
                value_195 = value_194 + 3.0
                local_t2p_l22507_0fd2fb8704_195 = value_195
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l22506_c30291481b_159
                if value_197:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_198 = local_t2p_l22507_0fd2fb8704_195
                                value_199 = local_t2p_l22501_9fb6b9b86b_8.get()
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                value_201 = len(value_200.cells)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                value_203 = float(value_202)
                                value_204 = value_198 < value_203
                                value_205 = value_204
                                if value_204:
                                    value_206 = local_t2p_l22501_9fb6b9b86b_8.get()
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    value_208 = local_t2p_l22507_0fd2fb8704_195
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
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_213:
                                break
                            try:
                                try:
                                    value_214 = local_t2p_l22507_0fd2fb8704_195
                                    value_215 = value_214 + 1.0
                                    local_t2p_l22507_0fd2fb8704_195 = value_215
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                value_216 = local_t2p_l22507_0fd2fb8704_195
                local_t2p_l22508_7aa0e2fa10_216 = value_216
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_218 = local_t2p_l22508_7aa0e2fa10_216
                        value_219 = local_t2p_l22501_9fb6b9b86b_8.get()
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219.get()
                        value_221 = len(value_220.cells)
                        value_222 = int(value_221) & ((1 << 64) - 1)
                        value_223 = float(value_222)
                        value_224 = value_218 < value_223
                        value_225 = value_224
                        if value_224:
                            value_226 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_226 is None:
                                raise PortableFault(1, None)
                            value_227 = value_226.get()
                            value_228 = local_t2p_l22508_7aa0e2fa10_216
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
                            value_234 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            value_236 = local_t2p_l22508_7aa0e2fa10_216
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
                            value_242 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_242 is None:
                                raise PortableFault(1, None)
                            value_243 = value_242.get()
                            value_244 = local_t2p_l22508_7aa0e2fa10_216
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
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_249:
                        break
                    try:
                        try:
                            value_250 = local_t2p_l22508_7aa0e2fa10_216
                            value_251 = value_250 + 1.0
                            local_t2p_l22508_7aa0e2fa10_216 = value_251
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                value_252 = local_t2p_l22508_7aa0e2fa10_216
                value_253 = local_t2p_l22507_0fd2fb8704_195
                value_254 = value_252 == value_253
                if value_254:
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l22506_c30291481b_159
                        if value_255:
                            value_257 = local_t2p_l22499_ba401adfc4_0.get()
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_258)
                            _stmt_stack[-1].append(value_259)
                            value_256 = value_259
                        else:
                            value_260 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                            _stmt_stack[-1].append(value_260)
                            value_256 = value_260
                        _roots.operands[0].append(value_256)
                        return value_256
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
                    value_261 = local_t2p_l22507_0fd2fb8704_195
                    local_t2p_l22509_35be691ad8_261 = value_261
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_263 = local_t2p_l22509_35be691ad8_261
                            value_264 = local_t2p_l22508_7aa0e2fa10_216
                            value_265 = value_263 < value_264
                            value_266 = value_265
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_266:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_267 = local_t2p_l22501_9fb6b9b86b_8.get()
                                _stmt_stack[-1].append(value_267)
                                if value_267 is None:
                                    raise PortableFault(1, None)
                                value_268 = value_267.get()
                                _stmt_stack[-1].append(value_268)
                                value_269 = local_t2p_l22509_35be691ad8_261
                                value_270 = value_269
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
                                    value_275 = local_t2p_l22501_9fb6b9b86b_8.get()
                                    _stmt_stack[-1].append(value_275)
                                    if value_275 is None:
                                        raise PortableFault(1, None)
                                    value_276 = value_275.get()
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = local_t2p_l22509_35be691ad8_261
                                    value_278 = value_277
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
                                        _stmt_stack[-1].append(value_282)
                                        _roots.operands[0].append(value_282)
                                        return value_282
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
                                value_283 = local_t2p_l22509_35be691ad8_261
                                value_284 = value_283 + 1.0
                                local_t2p_l22509_35be691ad8_261 = value_284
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
            try:
                value_285 = local_t2p_l22507_0fd2fb8704_195
                local_t2p_l22510_4f7e1fa12c_285 = value_285
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_287 = local_t2p_l22507_0fd2fb8704_195
                local_t2p_l22511_d59911b1a4_287 = value_287
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_289 = local_t2p_l22510_4f7e1fa12c_285
                        value_290 = local_t2p_l22508_7aa0e2fa10_216
                        value_291 = value_289 < value_290
                        value_292 = value_291
                        if value_291:
                            value_293 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_293 is None:
                                raise PortableFault(1, None)
                            value_294 = value_293.get()
                            value_295 = local_t2p_l22510_4f7e1fa12c_285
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
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_300:
                        break
                    try:
                        try:
                            value_301 = local_t2p_l22501_9fb6b9b86b_8.get()
                            if value_301 is None:
                                raise PortableFault(1, None)
                            value_302 = value_301.get()
                            value_303 = local_t2p_l22510_4f7e1fa12c_285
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
                            local_t2p_l22512_8073a19c20_306 = value_306
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_308 = local_t2p_l22512_8073a19c20_306
                            value_309 = value_308 == 46.0
                            if value_309:
                                _stmt_stack.append([])
                                try:
                                    value_310 = local_t2p_l22510_4f7e1fa12c_285
                                    value_311 = local_t2p_l22511_d59911b1a4_287
                                    value_312 = value_310 == value_311
                                    if value_312:
                                        def value_313():
                                            nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22512_8073a19c20_306
                                            with _roots.heap.statement_context:
                                                value_314 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                _stmt_stack[-1].append(value_314)
                                                _roots.operands[0].append(value_314)
                                                return (value_314,)
                                        _forwarded = value_313()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_315 = local_t2p_l22510_4f7e1fa12c_285
                                    value_316 = value_315 + 1.0
                                    local_t2p_l22511_d59911b1a4_287 = value_316
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_317 = local_t2p_l22512_8073a19c20_306
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_318)
                                    value_320 = not (value_319)
                                    value_321 = value_320
                                    if value_320:
                                        value_322 = local_t2p_l22512_8073a19c20_306
                                        value_323 = _Cell(value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_323)
                                        value_325 = not (value_324)
                                        value_321 = value_325
                                    value_326 = value_321
                                    if value_321:
                                        value_327 = local_t2p_l22512_8073a19c20_306
                                        value_328 = value_327 != 45.0
                                        value_326 = value_328
                                    if value_326:
                                        def value_329():
                                            nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22512_8073a19c20_306
                                            with _roots.heap.statement_context:
                                                value_330 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                _stmt_stack[-1].append(value_330)
                                                _roots.operands[0].append(value_330)
                                                return (value_330,)
                                        _forwarded = value_329()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                        try:
                            value_331 = local_t2p_l22510_4f7e1fa12c_285
                            value_332 = value_331 + 1.0
                            local_t2p_l22510_4f7e1fa12c_285 = value_332
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
                value_333 = local_t2p_l22510_4f7e1fa12c_285
                value_334 = local_t2p_l22511_d59911b1a4_287
                value_335 = value_333 == value_334
                if value_335:
                    _stmt_stack.append([])
                    try:
                        value_336 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                        _stmt_stack[-1].append(value_336)
                        _roots.operands[0].append(value_336)
                        return value_336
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
                value_337 = local_t2p_l22506_c30291481b_159
                if value_337:
                    value_339 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_339)
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l22507_0fd2fb8704_195
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    value_343 = local_t2p_l22510_4f7e1fa12c_285
                    value_344 = _Cell(value_343)
                    _stmt_stack[-1].append(value_344)
                    value_345 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_340, value_342, value_344)
                    value_338 = value_345
                else:
                    value_346 = local_t2p_l22501_9fb6b9b86b_8.get()
                    _stmt_stack[-1].append(value_346)
                    if value_346 is None:
                        raise PortableFault(1, None)
                    value_347 = value_346.get()
                    _stmt_stack[-1].append(value_347)
                    value_348 = local_t2p_l22507_0fd2fb8704_195
                    value_349 = value_348
                    if math.isnan(value_349):
                        value_349 = 0
                    elif math.isinf(value_349):
                        value_349 = ((1 << 64) - 1) if value_349 > 0 else 0
                    else:
                        value_349 = int(value_349)
                    value_350 = int(value_349) & ((1 << 64) - 1)
                    value_351 = local_t2p_l22510_4f7e1fa12c_285
                    value_352 = value_351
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
                        value_357 = int(value_356)
                        value_354.append(value_357 & 255)
                        value_354.append(value_357 >> 8)
                    try:
                        value_358 = value_354.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_338 = value_358
                local_t2p_l22513_02e8aae852_358 = value_338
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
                value_360 = local_t2p_l22506_c30291481b_159
                if value_360:
                    try:
                        value_361 = local_t2p_l22507_0fd2fb8704_195
                        local_t2p_l22514_aa00b09c85_361 = value_361
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        try:
                            value_363 = local_t2p_l22507_0fd2fb8704_195
                            local_t2p_l22515_068bd379c1_363 = value_363
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_365 = local_t2p_l22515_068bd379c1_363
                                    value_366 = local_t2p_l22510_4f7e1fa12c_285
                                    value_367 = value_365 <= value_366
                                    value_368 = value_367
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_368:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_369 = local_t2p_l22515_068bd379c1_363
                                        value_370 = local_t2p_l22510_4f7e1fa12c_285
                                        value_371 = value_369 == value_370
                                        value_372 = value_371
                                        if not value_371:
                                            value_373 = local_t2p_l22501_9fb6b9b86b_8.get()
                                            _stmt_stack[-1].append(value_373)
                                            if value_373 is None:
                                                raise PortableFault(1, None)
                                            value_374 = value_373.get()
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = local_t2p_l22515_068bd379c1_363
                                            value_376 = value_375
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
                                                nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22513_02e8aae852_358, local_t2p_l22514_aa00b09c85_361, local_t2p_l22515_068bd379c1_363
                                                with _roots.heap.statement_context:
                                                    value_381 = local_t2p_l22515_068bd379c1_363
                                                    value_382 = local_t2p_l22514_aa00b09c85_361
                                                    value_383 = value_381 - value_382
                                                    value_384 = value_383 >= 4.0
                                                    value_385 = value_384
                                                    if value_384:
                                                        value_386 = local_t2p_l22501_9fb6b9b86b_8.get()
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = _Cell(value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = local_t2p_l22514_aa00b09c85_361
                                                        value_389 = _Cell(value_388)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = local_t2p_l22514_aa00b09c85_361
                                                        value_391 = value_390 + 4.0
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_387, value_389, value_392)
                                                        value_394 = value_393 == "xn--"
                                                        value_385 = value_394
                                                    if value_385:
                                                        with _roots.heap.statement_context:
                                                            value_395 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                                            _stmt_stack[-1].append(value_395)
                                                            _roots.operands[0].append(value_395)
                                                            return (value_395,)
                                                    else:
                                                        pass
                                                try:
                                                    value_396 = local_t2p_l22515_068bd379c1_363
                                                    value_397 = value_396 + 1.0
                                                    local_t2p_l22514_aa00b09c85_361 = value_397
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_380()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_398 = local_t2p_l22515_068bd379c1_363
                                        value_399 = value_398 + 1.0
                                        local_t2p_l22515_068bd379c1_363 = value_399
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
                        local_t2p_l22516_989e9226c6_399 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            value_401 = local_t2p_l22511_d59911b1a4_287
                            local_t2p_l22517_f3dde82c2c_401 = value_401
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_403 = local_t2p_l22517_f3dde82c2c_401
                                    value_404 = local_t2p_l22510_4f7e1fa12c_285
                                    value_405 = value_403 < value_404
                                    value_406 = value_405
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_406:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_407 = local_t2p_l22501_9fb6b9b86b_8.get()
                                        _stmt_stack[-1].append(value_407)
                                        if value_407 is None:
                                            raise PortableFault(1, None)
                                        value_408 = value_407.get()
                                        _stmt_stack[-1].append(value_408)
                                        value_409 = local_t2p_l22517_f3dde82c2c_401
                                        value_410 = value_409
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
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_413)
                                        value_415 = not (value_414)
                                        if value_415:
                                            def value_416():
                                                nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22513_02e8aae852_358, local_t2p_l22514_aa00b09c85_361, local_t2p_l22516_989e9226c6_399, local_t2p_l22517_f3dde82c2c_401
                                                try:
                                                    local_t2p_l22516_989e9226c6_399 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_416()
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
                                        value_417 = local_t2p_l22517_f3dde82c2c_401
                                        value_418 = value_417 + 1.0
                                        local_t2p_l22517_f3dde82c2c_401 = value_418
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
                        value_419 = local_t2p_l22516_989e9226c6_399
                        value_420 = value_419
                        if value_419:
                            value_421 = local_t2p_l22501_9fb6b9b86b_8.get()
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = local_t2p_l22507_0fd2fb8704_195
                            value_424 = _Cell(value_423)
                            _stmt_stack[-1].append(value_424)
                            value_425 = local_t2p_l22510_4f7e1fa12c_285
                            value_426 = _Cell(value_425)
                            _stmt_stack[-1].append(value_426)
                            value_427 = fn_t2p_rt_electron_url_authority_ts_canonic_24f5b0a634(state, value_422, value_424, value_426)
                            value_428 = not (value_427)
                            value_420 = value_428
                        if value_420:
                            _stmt_stack.append([])
                            try:
                                value_429 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                _stmt_stack[-1].append(value_429)
                                _roots.operands[0].append(value_429)
                                return value_429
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
                        value_430 = local_t2p_l22510_4f7e1fa12c_285
                        value_431 = local_t2p_l22511_d59911b1a4_287
                        value_432 = value_430 - value_431
                        value_433 = value_432 >= 2.0
                        value_434 = value_433
                        if value_433:
                            value_435 = local_t2p_l22501_9fb6b9b86b_8.get()
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(value_435)
                            _stmt_stack[-1].append(value_436)
                            value_437 = local_t2p_l22511_d59911b1a4_287
                            value_438 = _Cell(value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = local_t2p_l22511_d59911b1a4_287
                            value_440 = value_439 + 2.0
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            value_442 = fn_t2p_rt_electron_url_authority_ts_lower_2_3c126f80b7(state, value_436, value_438, value_441)
                            value_443 = value_442 == "0x"
                            value_434 = value_443
                        if value_434:
                            _stmt_stack.append([])
                            try:
                                value_444 = fn_t2p_rt_electron_url_authority_ts_unsuppo_480577c111(state)
                                _stmt_stack[-1].append(value_444)
                                _roots.operands[0].append(value_444)
                                return value_444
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
                else:
                    pass
            try:
                value_445 = local_t2p_l22513_02e8aae852_358
                local_t2p_l22518_e919946e6b_445 = value_445
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_447 = local_t2p_l22510_4f7e1fa12c_285
                value_448 = local_t2p_l22508_7aa0e2fa10_216
                value_449 = value_447 < value_448
                value_450 = value_449
                if value_449:
                    value_451 = local_t2p_l22510_4f7e1fa12c_285
                    value_452 = value_451 + 1.0
                    value_453 = local_t2p_l22508_7aa0e2fa10_216
                    value_454 = value_452 < value_453
                    value_450 = value_454
                if value_450:
                    try:
                        local_t2p_l22519_7241578a59_454 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            value_456 = local_t2p_l22510_4f7e1fa12c_285
                            value_457 = value_456 + 1.0
                            local_t2p_l22520_ead2f250a5_457 = value_457
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_459 = local_t2p_l22520_ead2f250a5_457
                                    value_460 = local_t2p_l22508_7aa0e2fa10_216
                                    value_461 = value_459 < value_460
                                    value_462 = value_461
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_462:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_463 = local_t2p_l22501_9fb6b9b86b_8.get()
                                        _stmt_stack[-1].append(value_463)
                                        if value_463 is None:
                                            raise PortableFault(1, None)
                                        value_464 = value_463.get()
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = local_t2p_l22520_ead2f250a5_457
                                        value_466 = value_465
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
                                        _stmt_stack[-1].append(value_469)
                                        value_470 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_469)
                                        value_471 = not (value_470)
                                        if value_471:
                                            def value_472():
                                                nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22513_02e8aae852_358, local_t2p_l22518_e919946e6b_445, local_t2p_l22519_7241578a59_454, local_t2p_l22520_ead2f250a5_457
                                                with _roots.heap.statement_context:
                                                    value_473 = local_t2p_l22499_ba401adfc4_0.get()
                                                    value_474 = _Cell(value_473)
                                                    _stmt_stack[-1].append(value_474)
                                                    value_475 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_474)
                                                    _stmt_stack[-1].append(value_475)
                                                    _roots.operands[0].append(value_475)
                                                    return (value_475,)
                                            _forwarded = value_472()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    try:
                                        value_476 = local_t2p_l22519_7241578a59_454
                                        value_477 = value_476 * 10.0
                                        value_478 = local_t2p_l22501_9fb6b9b86b_8.get()
                                        if value_478 is None:
                                            raise PortableFault(1, None)
                                        value_479 = value_478.get()
                                        value_480 = local_t2p_l22520_ead2f250a5_457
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
                                        local_t2p_l22519_7241578a59_454 = value_485
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_486 = local_t2p_l22519_7241578a59_454
                                        value_487 = value_486 > 65535.0
                                        if value_487:
                                            def value_488():
                                                nonlocal local_t2p_l22503_30f606e063_84, local_t2p_l22505_840e2a969e_147, local_t2p_l22506_c30291481b_159, local_t2p_l22507_0fd2fb8704_195, local_t2p_l22508_7aa0e2fa10_216, local_t2p_l22510_4f7e1fa12c_285, local_t2p_l22511_d59911b1a4_287, local_t2p_l22513_02e8aae852_358, local_t2p_l22518_e919946e6b_445, local_t2p_l22519_7241578a59_454, local_t2p_l22520_ead2f250a5_457
                                                with _roots.heap.statement_context:
                                                    value_489 = local_t2p_l22499_ba401adfc4_0.get()
                                                    value_490 = _Cell(value_489)
                                                    _stmt_stack[-1].append(value_490)
                                                    value_491 = fn_t2p_rt_electron_url_authority_ts_invalid_4a48dcc1da(state, value_490)
                                                    _stmt_stack[-1].append(value_491)
                                                    _roots.operands[0].append(value_491)
                                                    return (value_491,)
                                            _forwarded = value_488()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_492 = local_t2p_l22520_ead2f250a5_457
                                        value_493 = value_492 + 1.0
                                        local_t2p_l22520_ead2f250a5_457 = value_493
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
                    try:
                        value_494 = local_t2p_l22505_840e2a969e_147
                        value_495 = value_494 == "http"
                        value_496 = value_495
                        if not value_495:
                            value_497 = local_t2p_l22505_840e2a969e_147
                            value_498 = value_497 == "ws"
                            value_496 = value_498
                        value_499 = value_496
                        if value_496:
                            value_500 = local_t2p_l22519_7241578a59_454
                            value_501 = value_500 == 80.0
                            value_499 = value_501
                        value_502 = value_499
                        if not value_499:
                            value_503 = local_t2p_l22505_840e2a969e_147
                            value_504 = value_503 == "https"
                            value_505 = value_504
                            if not value_504:
                                value_506 = local_t2p_l22505_840e2a969e_147
                                value_507 = value_506 == "wss"
                                value_505 = value_507
                            value_508 = value_505
                            if value_505:
                                value_509 = local_t2p_l22519_7241578a59_454
                                value_510 = value_509 == 443.0
                                value_508 = value_510
                            value_502 = value_508
                        local_t2p_l22521_44d2f30488_510 = value_502
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_512 = local_t2p_l22521_44d2f30488_510
                        value_513 = not (value_512)
                        if value_513:
                            _stmt_stack.append([])
                            try:
                                value_514 = local_t2p_l22518_e919946e6b_445
                                with _roots.heap.scope_context:
                                    try:
                                        value_515 = local_t2p_l22519_7241578a59_454
                                        local_t2p_l22522_d11b7c1cc1_515 = value_515
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_517 = local_t2p_l22522_d11b7c1cc1_515
                                    value_518 = value_517 == 0.0
                                    if value_518:
                                        value_519 = "0"
                                    else:
                                        value_520 = local_t2p_l22522_d11b7c1cc1_515
                                        value_521 = _roots.keep(_t2p_float_text(value_520, 64, "Decimal"))
                                        value_519 = value_521
                                    value_522 = _roots.keep(value_519)
                                value_523 = ":" + value_522
                                value_524 = value_514 + value_523
                                local_t2p_l22518_e919946e6b_445 = value_524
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_525 = local_t2p_l22505_840e2a969e_147
                        value_526 = value_525 + ":"
                        value_527 = local_t2p_l22513_02e8aae852_358
                        value_528 = local_t2p_l22518_e919946e6b_445
                        value_529 = local_t2p_l22506_c30291481b_159
                        if value_529:
                            value_531 = local_t2p_l22505_840e2a969e_147
                            value_532 = value_531 + "://"
                            value_533 = local_t2p_l22518_e919946e6b_445
                            value_534 = value_532 + value_533
                            value_530 = value_534
                        else:
                            value_530 = "null"
                        value_535 = _roots.keep(Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8(value_526, value_527, value_528, value_530))
                        local_t2p_l22523_082e6654cc_535 = _roots.bind(_Cell(value_535))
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
                    value_537 = _roots.keep(local_t2p_l22523_082e6654cc_535)
                    value_538 = value_537
                _roots.operands[0].append(value_538)
                return value_538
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

_linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = False
def fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7(state, local_t2p_l22524_fc470d670d_0, local_t2p_l22525_8df3466ed2_1) -> None:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7"
    global _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7 = True
    with state._heap.frame(state, (local_t2p_l22524_fc470d670d_0, local_t2p_l22525_8df3466ed2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = [_Cell(item) for item in ("protocol", "host", "hostname", "origin", "href",)]
                        value_4 = _Vector(value_3, 5)
                        local_t2p_l22526_d686c5a925_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l22526_d686c5a925_4)
                    value_7 = value_6
                local_t2p_l22527_f8d1d339ed_7 = value_7
                _roots.scopes[-1].append(local_t2p_l22527_f8d1d339ed_7)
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
                    local_t2p_l22528_4fcda08998_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l22528_4fcda08998_8
                            value_11 = local_t2p_l22527_f8d1d339ed_7
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l22527_f8d1d339ed_7
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = local_t2p_l22528_4fcda08998_8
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
                                    local_t2p_l22529_e76cafad58_23 = value_23
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l22529_e76cafad58_23
                                    value_26 = "URL.views." + value_25
                                    value_27 = value_26 + ".get"
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l22525_8df3466ed2_1.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l22529_e76cafad58_23
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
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
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_28, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    local_t2p_l22530_b4661bf50b_40 = value_40
                                    _roots.scopes[-1].append(local_t2p_l22530_b4661bf50b_40)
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
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    local_t2p_l22531_cc3a42e672_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l22529_e76cafad58_23
                                    value_45 = value_44 != "origin"
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l22528_4fcda08998_8, local_t2p_l22529_e76cafad58_23
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l22529_e76cafad58_23
                                                value_48 = "URL.views." + value_47
                                                value_49 = value_48 + ".set"
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                def value_51():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_51()
                                                    return _Function(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, invoke, clone, state._function_code(fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b), (state, ))
                                                value_52 = _roots.keep(value_51())
                                                value_53 = _Cell(value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_50, value_53)
                                                _stmt_stack[-1].append(value_54)
                                                local_t2p_l22531_cc3a42e672_42.value = _storage._store_722c8d56560652(local_t2p_l22531_cc3a42e672_42.value, value_54)
                                        value_46()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l22524_fc470d670d_0.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l22529_e76cafad58_23
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l22530_b4661bf50b_40
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l22531_cc3a42e672_42.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _storage._copy_722c8d56560652(value_63, False)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(True)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(True)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_57, value_59, value_62, value_65, value_66, value_67)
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
                                value_69 = local_t2p_l22528_4fcda08998_8
                                value_70 = value_69 + 1.0
                                local_t2p_l22528_4fcda08998_8 = value_70
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a(state, local_t2p_l22532_d493c967eb_0) -> bool:
    "Generated function: fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a"
    with state._heap.frame(state, (local_t2p_l22532_d493c967eb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l22532_d493c967eb_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l22533_f127827c94_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l22533_f127827c94_5)
                    value_8 = value_7
                local_t2p_l22534_18d43b6160_8 = value_8
                _roots.scopes[-1].append(local_t2p_l22534_18d43b6160_8)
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
                value_10 = local_t2p_l22534_18d43b6160_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l22534_18d43b6160_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = 0.0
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
                local_t2p_l22535_55ae5c410d_22 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l22536_461e6b5d7f_23 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l22536_461e6b5d7f_23
                            value_26 = local_t2p_l22534_18d43b6160_8
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 <= value_30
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
                                value_33 = local_t2p_l22536_461e6b5d7f_23
                                value_34 = local_t2p_l22534_18d43b6160_8
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = len(value_35.cells)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                value_38 = float(value_37)
                                value_39 = value_33 == value_38
                                value_40 = value_39
                                if not value_39:
                                    value_41 = local_t2p_l22534_18d43b6160_8
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l22536_461e6b5d7f_23
                                    value_44 = value_43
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
                                        value_48 = local_t2p_l22536_461e6b5d7f_23
                                        value_49 = local_t2p_l22535_55ae5c410d_22
                                        value_50 = value_48 == value_49
                                        value_51 = value_50
                                        if value_50:
                                            value_52 = local_t2p_l22536_461e6b5d7f_23
                                            value_53 = local_t2p_l22534_18d43b6160_8
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = len(value_54.cells)
                                            value_56 = int(value_55) & ((1 << 64) - 1)
                                            value_57 = float(value_56)
                                            value_58 = value_52 < value_57
                                            value_51 = value_58
                                        value_59 = value_51
                                        if not value_51:
                                            value_60 = local_t2p_l22536_461e6b5d7f_23
                                            value_61 = local_t2p_l22535_55ae5c410d_22
                                            value_62 = value_60 - value_61
                                            value_63 = value_62 == 1.0
                                            value_64 = value_63
                                            if value_63:
                                                value_65 = local_t2p_l22534_18d43b6160_8
                                                if value_65 is None:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65.get()
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = local_t2p_l22535_55ae5c410d_22
                                                value_68 = value_67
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
                                            value_73 = local_t2p_l22536_461e6b5d7f_23
                                            value_74 = local_t2p_l22535_55ae5c410d_22
                                            value_75 = value_73 - value_74
                                            value_76 = value_75 == 2.0
                                            value_77 = value_76
                                            if value_76:
                                                value_78 = local_t2p_l22534_18d43b6160_8
                                                if value_78 is None:
                                                    raise PortableFault(1, None)
                                                value_79 = value_78.get()
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = local_t2p_l22535_55ae5c410d_22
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
                                                value_84 = value_83 == 46.0
                                                value_77 = value_84
                                            value_85 = value_77
                                            if value_77:
                                                value_86 = local_t2p_l22534_18d43b6160_8
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = local_t2p_l22535_55ae5c410d_22
                                                value_89 = value_88 + 1.0
                                                value_90 = value_89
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
                                                nonlocal local_t2p_l22535_55ae5c410d_22, local_t2p_l22536_461e6b5d7f_23
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_94()
                                        else:
                                            pass
                                    try:
                                        value_95 = local_t2p_l22536_461e6b5d7f_23
                                        value_96 = value_95 + 1.0
                                        local_t2p_l22535_55ae5c410d_22 = value_96
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    try:
                                        value_97 = local_t2p_l22534_18d43b6160_8
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        value_99 = local_t2p_l22536_461e6b5d7f_23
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
                                        local_t2p_l22537_701b054475_102 = value_102
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_104 = local_t2p_l22537_701b054475_102
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = fn_t2p_rt_electron_url_authority_ts_letter__1d6e48eb94(state, value_105)
                                        value_107 = not (value_106)
                                        value_108 = value_107
                                        if value_107:
                                            value_109 = local_t2p_l22537_701b054475_102
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = fn_t2p_rt_electron_url_authority_ts_digit_2_543d4007e9(state, value_110)
                                            value_112 = not (value_111)
                                            value_108 = value_112
                                        value_113 = value_108
                                        if value_108:
                                            value_114 = local_t2p_l22537_701b054475_102
                                            value_115 = value_114 != 45.0
                                            value_113 = value_115
                                        value_116 = value_113
                                        if value_113:
                                            value_117 = local_t2p_l22537_701b054475_102
                                            value_118 = value_117 != 46.0
                                            value_116 = value_118
                                        value_119 = value_116
                                        if value_116:
                                            value_120 = local_t2p_l22537_701b054475_102
                                            value_121 = value_120 != 95.0
                                            value_119 = value_121
                                        value_122 = value_119
                                        if value_119:
                                            value_123 = local_t2p_l22537_701b054475_102
                                            value_124 = value_123 != 126.0
                                            value_122 = value_124
                                        if value_122:
                                            def value_125():
                                                nonlocal local_t2p_l22535_55ae5c410d_22, local_t2p_l22536_461e6b5d7f_23, local_t2p_l22537_701b054475_102
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_125()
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
                                value_126 = local_t2p_l22536_461e6b5d7f_23
                                value_127 = value_126 + 1.0
                                local_t2p_l22536_461e6b5d7f_23 = value_127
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
            try:
                return True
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

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa(state, local_t2p_l22538_d25d8857a6_0, local_t2p_l22539_fbd3f8fe9c_1, local_t2p_l22540_70f1404911_2, local_t2p_l22541_f8cc0fd99f_3, local_t2p_l22542_43852b8760_4, local_t2p_l22543_342d6796b2_5):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa"
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_a915532faa = True
    with state._heap.frame(state, (local_t2p_l22538_d25d8857a6_0, local_t2p_l22539_fbd3f8fe9c_1, local_t2p_l22540_70f1404911_2, local_t2p_l22541_f8cc0fd99f_3, local_t2p_l22542_43852b8760_4, local_t2p_l22543_342d6796b2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l22538_d25d8857a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l22542_43852b8760_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l22544_13bc8f7687_12 = value_12
                _roots.scopes[-1].append(local_t2p_l22544_13bc8f7687_12)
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
                value_14 = local_t2p_l22539_fbd3f8fe9c_1.get()
                value_15 = value_14 == "href"
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l22544_13bc8f7687_12
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                        value_19 = value_18 == ""
                        if value_19:
                            value_21 = _Cell("t2p: URL serialization needs its original path protocol")
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                            _stmt_stack[-1].append(value_22)
                            value_20 = value_22
                        else:
                            value_23 = local_t2p_l22544_13bc8f7687_12
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_20 = value_27
                        _roots.operands[0].append(value_20)
                        return value_20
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
                value_28 = local_t2p_l22544_13bc8f7687_12
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                local_t2p_l22545_adc520e423_30 = value_30
                _roots.scopes[-1].append(local_t2p_l22545_adc520e423_30)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l22539_fbd3f8fe9c_1.get()
                value_33 = value_32 == "protocol"
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l22545_adc520e423_30
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l22539_fbd3f8fe9c_1.get()
                value_40 = value_39 == "host"
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l22545_adc520e423_30
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = (value_42._fields[2].get() if value_42._addressed & (1 << 2) else value_42._fields[2])
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        _roots.operands[0].append(value_45)
                        return value_45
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
                value_46 = local_t2p_l22539_fbd3f8fe9c_1.get()
                value_47 = value_46 == "hostname"
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l22545_adc520e423_30
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        _roots.operands[0].append(value_52)
                        return value_52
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
                value_53 = local_t2p_l22545_adc520e423_30
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_56)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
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

_linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = False
def fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b(state, local_t2p_l22546_cd95f57b1e_0, local_t2p_l22547_98b601cab7_1, local_t2p_l22548_b949b08b53_2, local_t2p_l22549_eaf59f376d_3):
    "Generated function: fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b"
    global _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_url_authority_ts_t2p_sta_185a2f815b = True
    with state._heap.frame(state, (local_t2p_l22546_cd95f57b1e_0, local_t2p_l22547_98b601cab7_1, local_t2p_l22548_b949b08b53_2, local_t2p_l22549_eaf59f376d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: URL setters require mutable URL state")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
