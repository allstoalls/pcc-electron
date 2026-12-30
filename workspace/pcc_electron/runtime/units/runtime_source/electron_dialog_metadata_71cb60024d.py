# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6469616c6f675f6d657461646174615f7473_s4a734469616c6f674d6574686f645f313036"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(1)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(2)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(3)

def fn_t2p_rt_electron_dialog_metadata_ts_jsDia_f7f1cb0825(state):
    "Generated function: fn_t2p_rt_electron_dialog_metadata_ts_jsDia_f7f1cb0825"
    with state._heap.frame(state, ()) as _roots:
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
                                value_1 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showOpenDialog", 2.0, "function showOpenDialog(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return openDialog(!1,r,o)}", True)
                                local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showOpenDialogSync", 2.0, "function showOpenDialogSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return openDialog(!0,r,o)}", True)
                                local_t2p_l1_135d58562b_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l1_135d58562b_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showSaveDialog", 2.0, "function showSaveDialog(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return saveDialog(!1,r,o)}", True)
                                local_t2p_l2_2f5406a576_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l2_2f5406a576_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showSaveDialogSync", 2.0, "function showSaveDialogSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return saveDialog(!0,r,o)}", True)
                                local_t2p_l3_4724bf89c3_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l3_4724bf89c3_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showMessageBox", 2.0, "function showMessageBox(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return messageBox(!1,r,o)}", True)
                                local_t2p_l4_683efe3e44_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l4_683efe3e44_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showMessageBoxSync", 2.0, "function showMessageBoxSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return messageBox(!0,r,o)}", True)
                                local_t2p_l5_b0cb50bf84_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l5_b0cb50bf84_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showErrorBox", 0.0, "function showErrorBox(...e){return s.showErrorBox(...e)}", True)
                                local_t2p_l6_67104717c4_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l6_67104717c4_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showCertificateTrustDialog", 2.0, "function showCertificateTrustDialog(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;if(null==o||\"object\"!=typeof o)throw new TypeError(\"options must be an object\");const{certificate:i,message:a=\"\"}=o;if(null==i||\"object\"!=typeof i)throw new TypeError(\"certificate must be an object\");if(\"string\"!=typeof a)throw new TypeError(\"message must be a string\");return s.showCertificateTrustDialog(r,i,a)}", True)
                                local_t2p_l7_cf2c831fd4_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l7_cf2c831fd4_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8))
                        local_t2p_l8_73d7c64049_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l8_73d7c64049_41)
                    value_44 = value_43
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_dialog_metadata_ts_jsDia_d9a3fdf536(state):
    "Generated function: fn_t2p_rt_electron_dialog_metadata_ts_jsDia_d9a3fdf536"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("normalizeAccessKey", 1.0, "e=>\"string\"!=typeof e?e:\"darwin\"===process.platform?e.replaceAll(/&(&?)/g,\"$1\"):\"linux\"===process.platform?e.replaceAll(\"_\",\"__\").replaceAll(/&(.?)/g,(e,t)=>\"&\"===t?t:`_${t}`):e", False)
                        local_t2p_l9_48b1474cb7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l9_48b1474cb7_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_dialog_metadata_ts_t2p_i_394b504082(state) -> None:
    "Generated function: fn_t2p_rt_electron_dialog_metadata_ts_t2p_i_394b504082"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
