# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635366336353633373437323666366535663634363936313663366636373566366436353734363136343631373436313566373437335f73346137333434363936313663366636373464363537343638366636343566333133303336"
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
                                local_t2p_l23539_e55b77978d_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l23539_e55b77978d_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showOpenDialogSync", 2.0, "function showOpenDialogSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return openDialog(!0,r,o)}", True)
                                local_t2p_l23540_15e60baf26_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l23540_15e60baf26_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showSaveDialog", 2.0, "function showSaveDialog(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return saveDialog(!1,r,o)}", True)
                                local_t2p_l23541_54e8030105_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l23541_54e8030105_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showSaveDialogSync", 2.0, "function showSaveDialogSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return saveDialog(!0,r,o)}", True)
                                local_t2p_l23542_c651e715cf_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l23542_c651e715cf_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showMessageBox", 2.0, "function showMessageBox(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return messageBox(!1,r,o)}", True)
                                local_t2p_l23543_bc933cee1c_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l23543_bc933cee1c_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showMessageBoxSync", 2.0, "function showMessageBoxSync(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;return messageBox(!0,r,o)}", True)
                                local_t2p_l23544_cdd1d0e403_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l23544_cdd1d0e403_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showErrorBox", 0.0, "function showErrorBox(...e){return s.showErrorBox(...e)}", True)
                                local_t2p_l23545_d83ee08def_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l23545_d83ee08def_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_dialog_metadata_ts_JsDia_e7d4a6e6fe("showCertificateTrustDialog", 2.0, "function showCertificateTrustDialog(e,t){const r=!e||e instanceof n.BaseWindow?e:null,o=!e||e instanceof n.BaseWindow?t:e;if(null==o||\"object\"!=typeof o)throw new TypeError(\"options must be an object\");const{certificate:i,message:a=\"\"}=o;if(null==i||\"object\"!=typeof i)throw new TypeError(\"certificate must be an object\");if(\"string\"!=typeof a)throw new TypeError(\"message must be a string\");return s.showCertificateTrustDialog(r,i,a)}", True)
                                local_t2p_l23546_545bfe75d0_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l23546_545bfe75d0_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8))
                        local_t2p_l23547_694877b3bb_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l23547_694877b3bb_41)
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
                        local_t2p_l23548_29b3744b95_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l23548_29b3744b95_1)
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
