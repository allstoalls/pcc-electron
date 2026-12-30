# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_replay_ts_ServiceChannel__3cac72d38c(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f7265706c61795f7473_s536572766963654368616e6e656c5f36313338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_operation_9bf5a24e4a(self):
        return self._cell(0)

    @property
    def _slot_channel_69e36568cd(self):
        return self._cell(1)

class Type_t2p_rt_browser_replay_ts_ReplayWindow_69_3857677095(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f7265706c61795f7473_s5265706c617957696e646f775f36393036"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_handle_c2a116aa91(self):
        return self._cell(0)

    @property
    def _slot_options_a793ab8fcc(self):
        return self._cell(1)

    @property
    def _slot_dead_28a3a5e81d(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c = False
def fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c"
    global _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c, unit_767dd32693a4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l4_683efe3e44_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l4_683efe3e44_3)
                    value_6 = value_5
                local_t2p_l5_b0cb50bf84_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_8 = local_t2p_l5_b0cb50bf84_6.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = local_t2p_l3_4724bf89c3_1.get()
                        value_14 = value_12 < value_13
                        value_15 = value_14
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l3_4724bf89c3_1.get()
                                value_17 = local_t2p_l5_b0cb50bf84_6.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = len(value_18.cells)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                value_21 = float(value_20)
                                value_22 = value_16 - value_21
                                local_t2p_l6_67104717c4_22 = value_22
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2_2f5406a576_0.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l6_67104717c4_22
                                value_27 = value_26 > 65536.0
                                if value_27:
                                    value_28 = 65536.0
                                else:
                                    value_29 = local_t2p_l6_67104717c4_22
                                    value_28 = value_29
                                value_30 = _Cell(value_28)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, value_25, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l7_cf2c831fd4_31 = _roots.bind(_Cell(value_31))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_33 = local_t2p_l7_cf2c831fd4_31.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                value_36 = value_35 != ""
                                if value_36:
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = _Cell("t2p: native document input failed")
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_37)
                                        _stmt_stack[-1].append(value_38)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_39():
                                            nonlocal local_t2p_l6_67104717c4_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_40 = _Vector([], 0)
                                                    local_t2p_l8_73d7c64049_40 = _roots.bind(_Cell(value_40))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_42 = _roots.keep(local_t2p_l8_73d7c64049_40)
                                                value_43 = value_42
                                            return value_43
                                        value_44 = _roots.keep(value_39())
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
                                value_45 = local_t2p_l7_cf2c831fd4_31.get()
                                _stmt_stack[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = (value_46._fields[9].get() if value_46._addressed & (1 << 9) else value_46._fields[9])
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = len(value_48.cells)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                value_51 = float(value_50)
                                value_52 = value_51 == 0.0
                                if value_52:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l5_b0cb50bf84_6.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = len(value_54.cells)
                                        value_56 = int(value_55) & ((1 << 64) - 1)
                                        value_57 = float(value_56)
                                        value_58 = value_57 != 0.0
                                        if value_58:
                                            def value_59():
                                                nonlocal local_t2p_l6_67104717c4_22
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = _Cell("t2p: truncated native document input")
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_60)
                                                    _stmt_stack[-1].append(value_61)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_59()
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
                                        def value_62():
                                            nonlocal local_t2p_l6_67104717c4_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_63 = _Vector([], 0)
                                                    local_t2p_l9_48b1474cb7_63 = _roots.bind(_Cell(value_63))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_65 = _roots.keep(local_t2p_l9_48b1474cb7_63)
                                                value_66 = value_65
                                            return value_66
                                        value_67 = _roots.keep(value_62())
                                        _roots.operands[0].append(value_67)
                                        return value_67
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l10_bfb1783f2d_67 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_69 = local_t2p_l10_bfb1783f2d_67
                                            value_70 = local_t2p_l7_cf2c831fd4_31.get()
                                            if value_70 is None:
                                                raise PortableFault(1, None)
                                            value_71 = value_70.get()
                                            value_72 = (value_71._fields[9].get() if value_71._addressed & (1 << 9) else value_71._fields[9])
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            value_74 = len(value_73.cells)
                                            value_75 = int(value_74) & ((1 << 64) - 1)
                                            value_76 = float(value_75)
                                            value_77 = value_69 < value_76
                                            value_78 = value_77
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_78:
                                            break
                                        try:
                                            def value_79():
                                                nonlocal local_t2p_l10_bfb1783f2d_67, local_t2p_l6_67104717c4_22
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l5_b0cb50bf84_6.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l7_cf2c831fd4_31.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = (value_83._fields[9].get() if value_83._addressed & (1 << 9) else value_83._fields[9])
                                                    _stmt_stack[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l10_bfb1783f2d_67
                                                    value_87 = value_86
                                                    if math.isnan(value_87):
                                                        value_87 = 0
                                                    elif math.isinf(value_87):
                                                        value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                                    else:
                                                        value_87 = int(value_87)
                                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                                    if value_88 < 0 or value_88 >= len(value_85.cells):
                                                        raise PortableFault(1, None)
                                                    value_89 = value_85.cells[value_88].get()
                                                    value_90 = value_81.capacity
                                                    try:
                                                        value_81.cells.append(_Cell(value_89))
                                                        value_91 = len(value_81.cells)
                                                        value_81.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                                        if value_81.capacity != value_90:
                                                            value_81.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_79()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_92():
                                                nonlocal local_t2p_l10_bfb1783f2d_67, local_t2p_l6_67104717c4_22
                                                try:
                                                    value_93 = local_t2p_l10_bfb1783f2d_67
                                                    value_94 = value_93 + 1.0
                                                    local_t2p_l10_bfb1783f2d_67 = value_94
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_92()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
                value_95 = local_t2p_l5_b0cb50bf84_6.get()
                _roots.operands[0].append(value_95)
                return value_95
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

def fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l11_3de17e38ad_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = local_t2p_l12_ce5cecb714_1.get()
            value_6 = value_5
            if math.isnan(value_6):
                value_6 = 0
            elif math.isinf(value_6):
                value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
            else:
                value_6 = int(value_6)
            value_7 = int(value_6) & ((1 << 64) - 1)
            if value_7 < 0 or value_7 >= len(value_4.cells):
                raise PortableFault(1, None)
            value_8 = value_4.cells[value_7].get()
            value_9 = local_t2p_l11_3de17e38ad_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = local_t2p_l12_ce5cecb714_1.get()
            value_12 = value_11 + 1.0
            value_13 = value_12
            if math.isnan(value_13):
                value_13 = 0
            elif math.isinf(value_13):
                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
            else:
                value_13 = int(value_13)
            value_14 = int(value_13) & ((1 << 64) - 1)
            if value_14 < 0 or value_14 >= len(value_10.cells):
                raise PortableFault(1, None)
            value_15 = value_10.cells[value_14].get()
            value_16 = 256.0 * value_15
            value_17 = value_8 + value_16
            value_18 = local_t2p_l11_3de17e38ad_0.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18.get()
            value_20 = local_t2p_l12_ce5cecb714_1.get()
            value_21 = value_20 + 2.0
            value_22 = value_21
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            if value_23 < 0 or value_23 >= len(value_19.cells):
                raise PortableFault(1, None)
            value_24 = value_19.cells[value_23].get()
            value_25 = 65536.0 * value_24
            value_26 = value_17 + value_25
            value_27 = local_t2p_l11_3de17e38ad_0.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27.get()
            value_29 = local_t2p_l12_ce5cecb714_1.get()
            value_30 = value_29 + 3.0
            value_31 = value_30
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            if value_32 < 0 or value_32 >= len(value_28.cells):
                raise PortableFault(1, None)
            value_33 = value_28.cells[value_32].get()
            value_34 = 16777216.0 * value_33
            value_35 = value_26 + value_34
            _leaf_result = value_35
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _leaf_result))

_linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4 = False
def fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4"
    global _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4, unit_5194114b9483, unit_557cc4ea44b0, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_767dd32693a4, unit_8a5ee0abde68, unit_ac73ed8aef22, unit_afafec92a2a5, unit_b534c5afe96c, unit_bc6bfd611a40, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("TAGC_DOCUMENT_CLICKS")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l16_0ee134e0ea_5 = value_5
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l16_0ee134e0ea_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = not (value_9)
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l16_0ee134e0ea_5
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    value_15 = value_14 != "1"
                    value_11 = value_15
                if value_11:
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
                value_16 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("r")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l17_abcbcd630c_19 = value_19
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l17_abcbcd630c_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = value_23 != ""
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: native document input unavailable")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_25)
                        _stmt_stack[-1].append(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_27 = local_t2p_l17_abcbcd630c_19
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = (value_28._fields[9].get() if value_28._addressed & (1 << 9) else value_28._fields[9])
                        value_30 = local_t2p_l17_abcbcd630c_19
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
                        value_33 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_29, value_32)
                        local_t2p_l18_8601e4b9fd_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l18_8601e4b9fd_33)
                    value_36 = value_35
                local_t2p_l19_4c1a73dcb3_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l13_7c5e0b83ce_0.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l20_414de710bd_40 = _roots.bind(_Cell(value_40))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l20_414de710bd_40.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[10].get() if value_43._addressed & (1 << 10) else value_43._fields[10])
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                value_47 = not (value_46)
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l20_414de710bd_40.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[10].get() if value_49._addressed & (1 << 10) else value_49._fields[10])
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(False)
                        _stmt_stack[-1].append(value_52)
                        def value_53():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_e451c55e5f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_53()
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_e451c55e5f, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_e451c55e5f), (state, ))
                        value_54 = _roots.keep(value_53())
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a(state, value_51, value_52, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l21_5df930dc86_56 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_58 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_60 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_60:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = local_t2p_l19_4c1a73dcb3_36.get()
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(8.0)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_62, value_63)
                                            _stmt_stack[-1].append(value_64)
                                            local_t2p_l22_ac72df1520_64 = value_64
                                            _roots.scopes[-1].append(local_t2p_l22_ac72df1520_64)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_66 = local_t2p_l22_ac72df1520_64
                                            if value_66 is None:
                                                raise PortableFault(1, None)
                                            value_67 = value_66.get()
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = len(value_67.cells)
                                            value_69 = int(value_68) & ((1 << 64) - 1)
                                            value_70 = float(value_69)
                                            value_71 = value_70 == 0.0
                                            if value_71:
                                                def value_72():
                                                    nonlocal local_t2p_l21_5df930dc86_56
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_72()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_73 = local_t2p_l22_ac72df1520_64
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_74, value_75)
                                            local_t2p_l23_70c7383ef8_76 = value_76
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_78 = local_t2p_l22_ac72df1520_64
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(4.0)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_79, value_80)
                                            local_t2p_l24_80c640f929_81 = value_81
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_83 = local_t2p_l24_80c640f929_81
                                            value_84 = value_83 >= 2147483648.0
                                            local_t2p_l25_e68f9c066f_84 = value_84
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_86 = local_t2p_l25_e68f9c066f_84
                                            if value_86:
                                                value_88 = local_t2p_l24_80c640f929_81
                                                value_89 = value_88 - 2147483648.0
                                                value_87 = value_89
                                            else:
                                                value_90 = local_t2p_l24_80c640f929_81
                                                value_87 = value_90
                                            local_t2p_l26_3953cfda15_90 = value_87
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            local_t2p_l27_bbe1d21ecf_91 = ""
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_93 = local_t2p_l25_e68f9c066f_84
                                            if value_93:
                                                def value_94():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_95 = local_t2p_l19_4c1a73dcb3_36.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_96, value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            local_t2p_l28_fa5f01525c_98 = value_98
                                                            _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_98)
                                                        with _roots.heap.statement_context:
                                                            value_100 = local_t2p_l28_fa5f01525c_98
                                                            if value_100 is None:
                                                                raise PortableFault(1, None)
                                                            value_101 = value_100.get()
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = len(value_101.cells)
                                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                                            value_104 = float(value_103)
                                                            value_105 = value_104 != 4.0
                                                            if value_105:
                                                                with _roots.heap.statement_context:
                                                                    value_106 = _Cell("t2p: incomplete native edit")
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_108 = local_t2p_l28_fa5f01525c_98
                                                            value_109 = _Cell(value_108)
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_109, value_110)
                                                            local_t2p_l29_4c5d1997b2_111 = value_111
                                                        with _roots.heap.statement_context:
                                                            value_113 = local_t2p_l29_4c5d1997b2_111
                                                            value_114 = value_113 > 8192.0
                                                            value_115 = value_114
                                                            if not value_114:
                                                                value_116 = local_t2p_l29_4c5d1997b2_111
                                                                if 2.0 == 0.0:
                                                                    value_117 = float('nan')
                                                                else:
                                                                    try:
                                                                        value_117 = math.fmod(value_116, 2.0)
                                                                    except ValueError:
                                                                        value_117 = float('nan')
                                                                value_118 = value_117 != 0.0
                                                                value_115 = value_118
                                                            if value_115:
                                                                with _roots.heap.statement_context:
                                                                    value_119 = _Cell("t2p: invalid native edit size")
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_119)
                                                                    _stmt_stack[-1].append(value_120)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_121 = local_t2p_l19_4c1a73dcb3_36.get()
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = _Cell(value_121)
                                                            _stmt_stack[-1].append(value_122)
                                                            value_123 = local_t2p_l29_4c5d1997b2_111
                                                            value_124 = _Cell(value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_122, value_124)
                                                            _stmt_stack[-1].append(value_125)
                                                            local_t2p_l30_f4b3324412_125 = value_125
                                                            _roots.scopes[-1].append(local_t2p_l30_f4b3324412_125)
                                                        with _roots.heap.statement_context:
                                                            value_127 = local_t2p_l30_f4b3324412_125
                                                            if value_127 is None:
                                                                raise PortableFault(1, None)
                                                            value_128 = value_127.get()
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = len(value_128.cells)
                                                            value_130 = int(value_129) & ((1 << 64) - 1)
                                                            value_131 = float(value_130)
                                                            value_132 = local_t2p_l29_4c5d1997b2_111
                                                            value_133 = value_131 != value_132
                                                            if value_133:
                                                                with _roots.heap.statement_context:
                                                                    value_134 = _Cell("t2p: incomplete native edit")
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_134)
                                                                    _stmt_stack[-1].append(value_135)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_136 = _Vector([], 0)
                                                                    local_t2p_l31_c45a39a612_136 = _roots.bind(_Cell(value_136))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_138 = _roots.keep(local_t2p_l31_c45a39a612_136)
                                                                value_139 = value_138
                                                            local_t2p_l32_adacdc6612_139 = value_139
                                                            _roots.scopes[-1].append(local_t2p_l32_adacdc6612_139)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l33_2273933e52_140 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_142 = local_t2p_l33_2273933e52_140
                                                                        value_143 = local_t2p_l30_f4b3324412_125
                                                                        if value_143 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_144 = value_143.get()
                                                                        value_145 = len(value_144.cells)
                                                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                                                        value_147 = float(value_146)
                                                                        value_148 = value_142 < value_147
                                                                        value_149 = value_148
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_149:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_150 = local_t2p_l32_adacdc6612_139
                                                                            if value_150 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_151 = value_150.get()
                                                                            _stmt_stack[-1].append(value_151)
                                                                            value_152 = local_t2p_l30_f4b3324412_125
                                                                            if value_152 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_152.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = local_t2p_l33_2273933e52_140
                                                                            value_155 = value_154
                                                                            if math.isnan(value_155):
                                                                                value_155 = 0
                                                                            elif math.isinf(value_155):
                                                                                value_155 = ((1 << 64) - 1) if value_155 > 0 else 0
                                                                            else:
                                                                                value_155 = int(value_155)
                                                                            value_156 = int(value_155) & ((1 << 64) - 1)
                                                                            if value_156 < 0 or value_156 >= len(value_153.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_157 = value_153.cells[value_156].get()
                                                                            value_158 = local_t2p_l30_f4b3324412_125
                                                                            if value_158 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_159 = value_158.get()
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = local_t2p_l33_2273933e52_140
                                                                            value_161 = value_160 + 1.0
                                                                            value_162 = value_161
                                                                            if math.isnan(value_162):
                                                                                value_162 = 0
                                                                            elif math.isinf(value_162):
                                                                                value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                                                                            else:
                                                                                value_162 = int(value_162)
                                                                            value_163 = int(value_162) & ((1 << 64) - 1)
                                                                            if value_163 < 0 or value_163 >= len(value_159.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_164 = value_159.cells[value_163].get()
                                                                            value_165 = 256.0 * value_164
                                                                            value_166 = value_157 + value_165
                                                                            value_167 = value_151.capacity
                                                                            try:
                                                                                value_151.cells.append(_Cell(value_166))
                                                                                value_168 = len(value_151.cells)
                                                                                value_151.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                                                                                if value_151.capacity != value_167:
                                                                                    value_151.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_169 = local_t2p_l33_2273933e52_140
                                                                            value_170 = value_169 + 2.0
                                                                            local_t2p_l33_2273933e52_140 = value_170
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_171 = local_t2p_l32_adacdc6612_139
                                                            if value_171 is None:
                                                                raise PortableFault(1, None)
                                                            value_172 = value_171.get()
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = 0.0
                                                            if math.isnan(value_173):
                                                                value_173 = 0
                                                            elif math.isinf(value_173):
                                                                value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                                            else:
                                                                value_173 = int(value_173)
                                                            value_174 = int(value_173) & ((1 << 64) - 1)
                                                            value_175 = local_t2p_l32_adacdc6612_139
                                                            if value_175 is None:
                                                                raise PortableFault(1, None)
                                                            value_176 = value_175.get()
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = len(value_176.cells)
                                                            value_178 = int(value_177) & ((1 << 64) - 1)
                                                            value_179 = float(value_178)
                                                            value_180 = value_179
                                                            if math.isnan(value_180):
                                                                value_180 = 0
                                                            elif math.isinf(value_180):
                                                                value_180 = ((1 << 64) - 1) if value_180 > 0 else 0
                                                            else:
                                                                value_180 = int(value_180)
                                                            value_181 = int(value_180) & ((1 << 64) - 1)
                                                            if value_174 < 0 or value_181 < value_174 or value_181 > len(value_172.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_182 = _roots.keep(bytearray())
                                                            for value_183 in range(value_174, value_181):
                                                                value_184 = _roots.keep(value_172.cells[value_183].get())
                                                                if not (0 <= value_184 <= 65535) or int(value_184) != value_184:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_185 = int(value_184)
                                                                value_182.append(value_185 & 255)
                                                                value_182.append(value_185 >> 8)
                                                            try:
                                                                value_186 = value_182.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            local_t2p_l27_bbe1d21ecf_91 = value_186
                                                value_94()
                                            else:
                                                pass
                                        try:
                                            value_187 = local_t2p_l20_414de710bd_40.get()
                                            if value_187 is None:
                                                raise PortableFault(1, None)
                                            value_188 = value_187.get()
                                            value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                                            if value_189 is None:
                                                raise PortableFault(1, None)
                                            value_190 = value_189.get()
                                            value_191 = (value_190._fields[0].get() if value_190._addressed & (1 << 0) else value_190._fields[0])
                                            local_t2p_l34_ff37ecc8ca_191 = _roots.bind(_Cell(value_191))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_193 = local_t2p_l23_70c7383ef8_76
                                            value_194 = local_t2p_l21_5df930dc86_56
                                            value_195 = value_193 != value_194
                                            value_196 = value_195
                                            if not value_195:
                                                value_197 = local_t2p_l26_3953cfda15_90
                                                value_198 = local_t2p_l34_ff37ecc8ca_191.get()
                                                _stmt_stack[-1].append(value_198)
                                                if value_198 is None:
                                                    raise PortableFault(1, None)
                                                value_199 = value_198.get()
                                                _stmt_stack[-1].append(value_199)
                                                value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                                                _stmt_stack[-1].append(value_200)
                                                if value_200 is None:
                                                    raise PortableFault(1, None)
                                                value_201 = value_200.get()
                                                _stmt_stack[-1].append(value_201)
                                                value_202 = len(value_201.cells)
                                                value_203 = int(value_202) & ((1 << 64) - 1)
                                                value_204 = float(value_203)
                                                value_205 = value_197 >= value_204
                                                value_196 = value_205
                                            if value_196:
                                                def value_206():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_206()
                                            else:
                                                pass
                                        try:
                                            value_207 = local_t2p_l34_ff37ecc8ca_191.get()
                                            if value_207 is None:
                                                raise PortableFault(1, None)
                                            value_208 = value_207.get()
                                            value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                                            if value_209 is None:
                                                raise PortableFault(1, None)
                                            value_210 = value_209.get()
                                            value_211 = local_t2p_l26_3953cfda15_90
                                            value_212 = value_211
                                            if math.isnan(value_212):
                                                value_212 = 0
                                            elif math.isinf(value_212):
                                                value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                            else:
                                                value_212 = int(value_212)
                                            value_213 = int(value_212) & ((1 << 64) - 1)
                                            if value_213 < 0 or value_213 >= len(value_210.cells):
                                                raise PortableFault(1, None)
                                            value_214 = value_210.cells[value_213].get()
                                            local_t2p_l35_b2aa569bbd_214 = _roots.bind(_Cell(value_214))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_216 = local_t2p_l34_ff37ecc8ca_191.get()
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = local_t2p_l26_3953cfda15_90
                                            value_219 = _Cell(value_218)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = _Cell("disabled")
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_217, value_219, value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = value_221.tag
                                            value_223 = value_222 != 1
                                            if value_223:
                                                def value_224():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_224()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_225 = local_t2p_l25_e68f9c066f_84
                                            if value_225:
                                                def value_226():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_227 = local_t2p_l34_ff37ecc8ca_191.get()
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l26_3953cfda15_90
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = _Cell("type")
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_228, value_230, value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            local_t2p_l36_817f2a98e4_232 = value_232
                                                            _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_232)
                                                        with _roots.heap.statement_context:
                                                            value_234 = local_t2p_l35_b2aa569bbd_214.get()
                                                            _stmt_stack[-1].append(value_234)
                                                            if value_234 is None:
                                                                raise PortableFault(1, None)
                                                            value_235 = value_234.get()
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = (value_235._fields[2].get() if value_235._addressed & (1 << 2) else value_235._fields[2])
                                                            value_237 = value_236 != "input"
                                                            value_238 = value_237
                                                            if not value_237:
                                                                value_239 = local_t2p_l36_817f2a98e4_232
                                                                value_240 = value_239.tag
                                                                value_241 = value_240 != 4
                                                                value_238 = value_241
                                                            value_242 = value_238
                                                            if not value_238:
                                                                value_243 = local_t2p_l36_817f2a98e4_232
                                                                if value_243.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_244 = value_243._read(0)
                                                                value_245 = value_244 != "password"
                                                                value_242 = value_245
                                                            if value_242:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                value_226()
                                            else:
                                                def value_246():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91
                                                    with _roots.heap.statement_context:
                                                        value_247 = local_t2p_l35_b2aa569bbd_214.get()
                                                        _stmt_stack[-1].append(value_247)
                                                        if value_247 is None:
                                                            raise PortableFault(1, None)
                                                        value_248 = value_247.get()
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = (value_248._fields[2].get() if value_248._addressed & (1 << 2) else value_248._fields[2])
                                                        value_250 = value_249 != "button"
                                                        if value_250:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                value_246()
                                        try:
                                            value_251 = local_t2p_l26_3953cfda15_90
                                            local_t2p_l37_91a9f6584d_251 = value_251
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            local_t2p_l38_1ba6fabe56_252 = False
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_254 = local_t2p_l37_91a9f6584d_251
                                                    value_255 = value_254 >= 0.0
                                                    value_256 = value_255
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_256:
                                                    break
                                                try:
                                                    def value_257():
                                                        nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                        with _roots.heap.statement_context:
                                                            value_258 = local_t2p_l34_ff37ecc8ca_191.get()
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = local_t2p_l37_91a9f6584d_251
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = _Cell("hidden")
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_259, value_261, value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = value_263.tag
                                                            value_265 = value_264 != 1
                                                            if value_265:
                                                                try:
                                                                    local_t2p_l38_1ba6fabe56_252 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_266 = local_t2p_l37_91a9f6584d_251
                                                            value_267 = value_266 == 0.0
                                                            if value_267:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                        try:
                                                            value_268 = local_t2p_l34_ff37ecc8ca_191.get()
                                                            if value_268 is None:
                                                                raise PortableFault(1, None)
                                                            value_269 = value_268.get()
                                                            value_270 = (value_269._fields[1].get() if value_269._addressed & (1 << 1) else value_269._fields[1])
                                                            if value_270 is None:
                                                                raise PortableFault(1, None)
                                                            value_271 = value_270.get()
                                                            value_272 = local_t2p_l37_91a9f6584d_251
                                                            value_273 = value_272
                                                            if math.isnan(value_273):
                                                                value_273 = 0
                                                            elif math.isinf(value_273):
                                                                value_273 = ((1 << 64) - 1) if value_273 > 0 else 0
                                                            else:
                                                                value_273 = int(value_273)
                                                            value_274 = int(value_273) & ((1 << 64) - 1)
                                                            if value_274 < 0 or value_274 >= len(value_271.cells):
                                                                raise PortableFault(1, None)
                                                            value_275 = value_271.cells[value_274].get()
                                                            if value_275 is None:
                                                                raise PortableFault(1, None)
                                                            value_276 = value_275.get()
                                                            value_277 = (value_276._fields[5].get() if value_276._addressed & (1 << 5) else value_276._fields[5])
                                                            local_t2p_l37_91a9f6584d_251 = value_277
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    value_257()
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
                                            value_278 = local_t2p_l38_1ba6fabe56_252
                                            value_279 = value_278
                                            if not value_278:
                                                value_280 = local_t2p_l37_91a9f6584d_251
                                                value_281 = value_280 != 0.0
                                                value_279 = value_281
                                            if value_279:
                                                def value_282():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_282()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_283 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_283)
                                            if value_283 is None:
                                                raise PortableFault(1, None)
                                            value_284 = value_283.get()
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = (value_284._fields[1].get() if value_284._addressed & (1 << 1) else value_284._fields[1])
                                            _stmt_stack[-1].append(value_285)
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = local_t2p_l26_3953cfda15_90
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_286, value_288)
                                            _stmt_stack[-1].append(value_289)
                                            local_t2p_l39_f5e4bdac94_289 = value_289
                                            _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_289)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_291 = local_t2p_l25_e68f9c066f_84
                                            if value_291:
                                                def value_292():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                    with _roots.heap.statement_context:
                                                        value_293 = local_t2p_l20_414de710bd_40.get()
                                                        _stmt_stack[-1].append(value_293)
                                                        if value_293 is None:
                                                            raise PortableFault(1, None)
                                                        value_294 = value_293.get()
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = (value_294._fields[8].get() if value_294._addressed & (1 << 8) else value_294._fields[8])
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = local_t2p_l26_3953cfda15_90
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = local_t2p_l27_bbe1d21ecf_91
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609(state, value_296, value_298, value_300)
                                                value_292()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_302 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_302)
                                            if value_302 is None:
                                                raise PortableFault(1, None)
                                            value_303 = value_302.get()
                                            _stmt_stack[-1].append(value_303)
                                            value_304 = (value_303._fields[3].get() if value_303._addressed & (1 << 3) else value_303._fields[3])
                                            _stmt_stack[-1].append(value_304)
                                            value_305 = _Cell(value_304)
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = _Cell("Event")
                                            _stmt_stack[-1].append(value_306)
                                            value_307 = local_t2p_l25_e68f9c066f_84
                                            if value_307:
                                                value_308 = "input"
                                            else:
                                                value_308 = "click"
                                            value_309 = _Cell(value_308)
                                            _stmt_stack[-1].append(value_309)
                                            value_310 = _Cell(True)
                                            _stmt_stack[-1].append(value_310)
                                            value_311 = local_t2p_l25_e68f9c066f_84
                                            value_312 = not (value_311)
                                            value_313 = _Cell(value_312)
                                            _stmt_stack[-1].append(value_313)
                                            value_314 = _Cell(True)
                                            _stmt_stack[-1].append(value_314)
                                            value_315 = _Cell(True)
                                            _stmt_stack[-1].append(value_315)
                                            value_316 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_305, value_306, value_309, value_310, value_313, value_314, value_315)
                                            _stmt_stack[-1].append(value_316)
                                            local_t2p_l40_8779ef86a9_316 = _roots.bind(_Cell(value_316))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_318 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_318)
                                            if value_318 is None:
                                                raise PortableFault(1, None)
                                            value_319 = value_318.get()
                                            _stmt_stack[-1].append(value_319)
                                            value_320 = (value_319._fields[3].get() if value_319._addressed & (1 << 3) else value_319._fields[3])
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = _Cell(value_320)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = local_t2p_l39_f5e4bdac94_289
                                            value_323 = _Cell(value_322)
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = local_t2p_l40_8779ef86a9_316.get()
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = _Cell(value_324)
                                            _stmt_stack[-1].append(value_325)
                                            value_326 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_321, value_323, value_325)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_327 = local_t2p_l25_e68f9c066f_84
                                            value_328 = not (value_327)
                                            if value_328:
                                                def value_329():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                    with _roots.heap.statement_context:
                                                        value_330 = local_t2p_l20_414de710bd_40.get()
                                                        _stmt_stack[-1].append(value_330)
                                                        if value_330 is None:
                                                            raise PortableFault(1, None)
                                                        value_331 = value_330.get()
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = (value_331._fields[3].get() if value_331._addressed & (1 << 3) else value_331._fields[3])
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = local_t2p_l26_3953cfda15_90
                                                        value_335 = _Cell(value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        value_336 = local_t2p_l40_8779ef86a9_316.get()
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = _Cell(value_336)
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_333, value_335, value_337)
                                                value_329()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_339 = local_t2p_l14_1e0578a88a_1.get()
                                            _stmt_stack[-1].append(value_339)
                                            if value_339 is None:
                                                raise PortableFault(1, None)
                                            value_340 = value_339.invoke()
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_341 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_341)
                                            if value_341 is None:
                                                raise PortableFault(1, None)
                                            value_342 = value_341.get()
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = (value_342._fields[13].get() if value_342._addressed & (1 << 13) else value_342._fields[13])
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = _Cell(value_343)
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_344)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            while True:
                                                _stmt_stack.append([])
                                                try:
                                                    value_346 = local_t2p_l13_7c5e0b83ce_0.get()
                                                    _stmt_stack[-1].append(value_346)
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8(state, value_347)
                                                    value_349 = value_348
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_349:
                                                    break
                                                try:
                                                    def value_350():
                                                        nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                        with _roots.heap.statement_context:
                                                            value_351 = local_t2p_l20_414de710bd_40.get()
                                                            _stmt_stack[-1].append(value_351)
                                                            if value_351 is None:
                                                                raise PortableFault(1, None)
                                                            value_352 = value_351.get()
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = (value_352._fields[13].get() if value_352._addressed & (1 << 13) else value_352._fields[13])
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = _Cell(value_353)
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_354)
                                                    value_350()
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
                                        _stmt_stack.append([])
                                        try:
                                            value_356 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_356)
                                            value_357 = _Cell(value_356)
                                            _stmt_stack[-1].append(value_357)
                                            value_358 = unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1(state, value_357)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_359 = local_t2p_l21_5df930dc86_56
                                            value_360 = value_359 + 1.0
                                            local_t2p_l21_5df930dc86_56 = value_360
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_361 = local_t2p_l15_c11a0aeb31_2.get()
                                            _stmt_stack[-1].append(value_361)
                                            if value_361 is None:
                                                raise PortableFault(1, None)
                                            value_362 = value_361.invoke()
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_363 = local_t2p_l20_414de710bd_40.get()
                                            _stmt_stack[-1].append(value_363)
                                            if value_363 is None:
                                                raise PortableFault(1, None)
                                            value_364 = value_363.get()
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = (value_364._fields[13].get() if value_364._addressed & (1 << 13) else value_364._fields[13])
                                            _stmt_stack[-1].append(value_365)
                                            if value_365 is None:
                                                raise PortableFault(1, None)
                                            value_366 = value_365.get()
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = (value_366._fields[1].get() if value_366._addressed & (1 << 1) else value_366._fields[1])
                                            _stmt_stack[-1].append(value_367)
                                            if value_367 is None:
                                                raise PortableFault(1, None)
                                            value_368 = value_367.get()
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = len(value_368.cells)
                                            value_370 = int(value_369) & ((1 << 64) - 1)
                                            value_371 = float(value_370)
                                            value_372 = value_371 > 0.0
                                            if value_372:
                                                def value_373():
                                                    nonlocal local_t2p_l21_5df930dc86_56, local_t2p_l23_70c7383ef8_76, local_t2p_l24_80c640f929_81, local_t2p_l25_e68f9c066f_84, local_t2p_l26_3953cfda15_90, local_t2p_l27_bbe1d21ecf_91, local_t2p_l37_91a9f6584d_251, local_t2p_l38_1ba6fabe56_252
                                                    with _roots.heap.statement_context:
                                                        value_374 = local_t2p_l20_414de710bd_40.get()
                                                        _stmt_stack[-1].append(value_374)
                                                        if value_374 is None:
                                                            raise PortableFault(1, None)
                                                        value_375 = value_374.get()
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = (value_375._fields[13].get() if value_375._addressed & (1 << 13) else value_375._fields[13])
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = _Cell(50.0)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_377, value_378)
                                                value_373()
                                            else:
                                                pass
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
                    except _Thrown as value_59:
                        raise
                except BaseException as value_59:
                    value_58 = value_59
                if not isinstance(value_58, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_58):
                            _stmt_stack.append([])
                            try:
                                value_380 = local_t2p_l19_4c1a73dcb3_36.get()
                                _stmt_stack[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_381)
                                _stmt_stack[-1].append(value_382)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_59:
                        value_58 = value_59
                if value_58 is not None:
                    raise value_58
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8d9d0e6362(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8d9d0e6362"
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l41_2e65edf862_0.get()
                value_6 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_5))
                    value_7 = len(value_4.cells)
                    value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
                    if value_4.capacity != value_6:
                        value_4.owner = object()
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
                value_8 = state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l41_2e65edf862_0.get()
                        value_11 = local_t2p_l42_cf6373f4d7_1.get()
                        value_12 = Type_t2p_rt_browser_replay_ts_ServiceChannel__3cac72d38c(value_10, value_11)
                        local_t2p_l43_afdf41e8b9_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l43_afdf41e8b9_12)
                    value_15 = value_14
                value_16 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_15))
                    value_17 = len(value_9.cells)
                    value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_9.capacity != value_16:
                        value_9.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_2edbe62edc(state, local_t2p_l44_98e87f3811_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_2edbe62edc"
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l44_98e87f3811_0.get()
                value_5 = value_3.capacity
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = len(value_3.cells)
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8e36972a6c(state, local_t2p_l45_43479e4ff3_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8e36972a6c"
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l45_43479e4ff3_0.get()
                state.global_t2p_rt_browser_replay_ts_installOperatio_8cf7e77015.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c = False
def fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c"
    global _linked_fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("TAGC_DOCUMENT_CLICKS")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_1)
                _stmt_stack[-1].append(value_2)
                local_t2p_l46_1d7e83e9bb_2 = value_2
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_2)
            except (_Return, _Thrown) as _stmt_error:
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
                value_4 = local_t2p_l46_1d7e83e9bb_2
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l46_1d7e83e9bb_2
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 == "1"
                    value_7 = value_11
                return value_7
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7e1304dd06(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7e1304dd06"
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l48_6e13c3f6c3_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l49_dfa465f779_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l50_a93244f920_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e520428185(state, _Cell(argument0))
                    def clone():
                        return value_13()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e520428185, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e520428185), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e4e88f4c60(state)
                    def clone():
                        return value_16()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e4e88f4c60, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e4e88f4c60), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l51_495981ac44_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l51_495981ac44_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e(state, value_6, value_8, value_10, value_12, value_15, value_18, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_beded97b92(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_beded97b92"
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l54_0591951947_2.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l55_88de113ff7_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_94cab8dacb(state, _Cell(argument0))
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_94cab8dacb, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_94cab8dacb), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_a0e52d65c8(state)
                    def clone():
                        return value_18()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_a0e52d65c8, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_a0e52d65c8), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l56_3eec12e389_4.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_22], 1)
                        local_t2p_l58_6c79e4146d_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l58_6c79e4146d_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l57_b6d032597d_5.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e(state, value_8, value_10, value_12, value_14, value_17, value_20, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fe0dd7f961(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fe0dd7f961"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l61_2f58a2b6a6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l62_b3013a9588_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l63_db453540ac_4.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l64_adcd6ff785_5.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l65_f9c133897b_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l65_f9c133897b_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c0e265166c(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c0e265166c"
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l66_5e235f308e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l67_c324e1f797_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l68_7c1e8a52bd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l69_b7c6e616fa_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l70_df915044d4_4.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l71_410ee583b3_5.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l72_8a8b358134_6.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_22], 1)
                        local_t2p_l74_dfd2936577_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l74_dfd2936577_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l73_0c46b7f83c_7.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b(state, value_10, value_12, value_14, value_16, value_18, value_20, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b = False
def fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, local_t2p_l81_ac80d6242e_6, local_t2p_l82_620cd159b2_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b"
    global _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b, unit_41a0f735a912
    if not _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_ef222b757b = True
    with state._heap.frame(state, (local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, local_t2p_l79_e582939d8a_4, local_t2p_l80_57d75c6e32_5, local_t2p_l81_ac80d6242e_6, local_t2p_l82_620cd159b2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l83_8862fa430a_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l83_8862fa430a_9)
                    value_12 = value_11
                local_t2p_l84_b80febd6a6_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l75_8904cfc5f1_0.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l76_7abea40ec6_1.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l79_e582939d8a_4.get()
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l80_57d75c6e32_5.get()
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l77_93acd82ba8_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l78_74f2c69a00_3.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l84_b80febd6a6_12.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            def value_30(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_31 = capture0.get()
                                    value_32 = _Cell(value_31)
                                    value_33 = capture1.get()
                                    value_34 = _Cell(value_33)
                                    value_35 = capture2.get()
                                    value_36 = _Cell(value_35)
                                    return value_30(value_32, value_34, value_36)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10), (state, capture0, capture1, capture2,))
                            value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            def value_39():
                                def invoke():
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_f198b930cd(state)
                                def clone():
                                    return value_39()
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_f198b930cd, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_f198b930cd), (state, ))
                            value_40 = _roots.keep(value_39())
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l81_ac80d6242e_6.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l82_620cd159b2_7.get()
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e(state, value_17, value_19, value_21, value_23, value_38, value_41, value_43, value_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l85_d19e62c43f_46 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_48 = local_t2p_l85_d19e62c43f_46
                                            value_49 = local_t2p_l84_b80febd6a6_12.get()
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = len(value_50.cells)
                                            value_52 = int(value_51) & ((1 << 64) - 1)
                                            value_53 = float(value_52)
                                            value_54 = value_48 < value_53
                                            value_55 = value_54
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_55:
                                            break
                                        try:
                                            def value_56():
                                                nonlocal local_t2p_l85_d19e62c43f_46
                                                with _roots.heap.statement_context:
                                                    value_57 = local_t2p_l84_b80febd6a6_12.get()
                                                    _stmt_stack[-1].append(value_57)
                                                    if value_57 is None:
                                                        raise PortableFault(1, None)
                                                    value_58 = value_57.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = local_t2p_l85_d19e62c43f_46
                                                    value_60 = value_59
                                                    if math.isnan(value_60):
                                                        value_60 = 0
                                                    elif math.isinf(value_60):
                                                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                    else:
                                                        value_60 = int(value_60)
                                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                                    if value_61 < 0 or value_61 >= len(value_58.cells):
                                                        raise PortableFault(1, None)
                                                    value_62 = value_58.cells[value_61].get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_63)
                                            value_56()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_65():
                                                nonlocal local_t2p_l85_d19e62c43f_46
                                                try:
                                                    value_66 = local_t2p_l85_d19e62c43f_46
                                                    value_67 = value_66 + 1.0
                                                    local_t2p_l85_d19e62c43f_46 = value_67
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_65()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_2ffc93f0ce(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l91_73f9084c56_5, local_t2p_l92_887e886a3b_6, local_t2p_l93_bae8f70828_7, local_t2p_l94_457d2acd90_8, local_t2p_l95_83189293b8_9, local_t2p_l96_15cb31a92e_10) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_2ffc93f0ce"
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4, local_t2p_l91_73f9084c56_5, local_t2p_l92_887e886a3b_6, local_t2p_l93_bae8f70828_7, local_t2p_l94_457d2acd90_8, local_t2p_l95_83189293b8_9, local_t2p_l96_15cb31a92e_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l86_e42fdd540d_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l87_b8501ed3b0_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l88_53a4f681e3_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l89_8ab40717a2_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l90_7eadb0def4_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l91_73f9084c56_5.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l92_887e886a3b_6.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l93_bae8f70828_7.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l94_457d2acd90_8.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l95_83189293b8_9.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l96_15cb31a92e_10.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l97_710aa6b62f_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l97_710aa6b62f_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_38, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c6a6e7a07b(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3, local_t2p_l102_cfdbf1cea5_4, local_t2p_l103_c6600a5705_5, local_t2p_l104_7e36effbcb_6, local_t2p_l105_94afa48e74_7, local_t2p_l106_ce297db04e_8, local_t2p_l107_4e12ac27c8_9, local_t2p_l108_d9cd7b3475_10, local_t2p_l109_9cb708f1bd_11, local_t2p_l110_ea352cdc7a_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_c6a6e7a07b"
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3, local_t2p_l102_cfdbf1cea5_4, local_t2p_l103_c6600a5705_5, local_t2p_l104_7e36effbcb_6, local_t2p_l105_94afa48e74_7, local_t2p_l106_ce297db04e_8, local_t2p_l107_4e12ac27c8_9, local_t2p_l108_d9cd7b3475_10, local_t2p_l109_9cb708f1bd_11, local_t2p_l110_ea352cdc7a_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l99_92f082e013_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l100_b145b592de_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l101_11840e347f_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l102_cfdbf1cea5_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l103_c6600a5705_5.get()
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l104_7e36effbcb_6.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l105_94afa48e74_7.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l106_ce297db04e_8.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l107_4e12ac27c8_9.get()
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l108_d9cd7b3475_10.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l109_9cb708f1bd_11.get()
                        value_37 = _Cell(value_36)
                        value_38 = _Vector([value_37], 1)
                        local_t2p_l111_90fcc95819_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l111_90fcc95819_38)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l110_ea352cdc7a_12.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_42, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf = False
def fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf"
    global _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf, unit_13c958c86578, unit_41a0f735a912, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf:
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_13c958c86578
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9555_92231e7ddf = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l125_dfc203f750_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l125_dfc203f750_14)
                    value_17 = value_16
                local_t2p_l126_a538c967b7_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = _Vector([], 0)
                        local_t2p_l127_ca7e0756c7_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l127_ca7e0756c7_19)
                    value_22 = value_21
                local_t2p_l128_3a025aedb1_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = _Vector([], 0)
                        local_t2p_l129_56603719a4_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l129_56603719a4_24)
                    value_27 = value_26
                local_t2p_l130_57da4bd172_27 = value_27
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_27)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = _Vector([], 0)
                        local_t2p_l131_8161343142_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l131_8161343142_29)
                    value_32 = value_31
                local_t2p_l132_5f21fb8a24_32 = value_32
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_32)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = _Vector([], 0)
                        local_t2p_l133_93c8fd8dd5_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l133_93c8fd8dd5_34)
                    value_37 = value_36
                local_t2p_l134_a802cd0be7_37 = value_37
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_37)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l120_83e9545801_8.get()
                        value_40 = unit_13c958c86578.fn_t2p_rt_node_process_ts_jsNodePlatform_14_d8421e7df6(state)
                        value_41 = local_t2p_l130_57da4bd172_27
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        def value_43(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd(state, capture0, _Cell(argument1))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                return value_43(value_45)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd), (state, capture0,))
                        value_46 = _roots.keep(value_43(value_42))
                        value_47 = local_t2p_l112_d2555c70f0_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l132_5f21fb8a24_32
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                                value_54 = _Cell(value_53)
                                value_55 = capture1.get()
                                value_56 = _Cell(value_55)
                                return value_51(value_54, value_56)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7), (state, capture0, capture1,))
                        value_57 = _roots.keep(value_51(value_48, value_50))
                        value_58 = local_t2p_l130_57da4bd172_27
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae(state, capture0, _Cell(argument1))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                return value_60(value_62)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae), (state, capture0,))
                        value_63 = _roots.keep(value_60(value_59))
                        def value_64():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d(state, _Cell(argument0))
                            def clone():
                                return value_64()
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d), (state, ))
                        value_65 = _roots.keep(value_64())
                        value_66 = local_t2p_l130_57da4bd172_27
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105(state, capture0, _Cell(argument1))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                return value_68(value_70)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105), (state, capture0,))
                        value_71 = _roots.keep(value_68(value_67))
                        value_72 = _roots.keep(unit_edcfcb5b6843.Type_t2p_rt_electron_main_ts_JsMainHost_2792__f9a3f83897(value_39, value_40, value_46, value_57, value_63, value_65, value_71))
                        local_t2p_l135_096085a258_72 = _roots.bind(_Cell(value_72))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = _roots.keep(local_t2p_l135_096085a258_72)
                    value_75 = value_74
                local_t2p_l136_ae846fa7aa_75 = value_75
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_75)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l112_d2555c70f0_0.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l113_2af19f2002_1.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l121_e79894b9e9_9.get()
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l122_6062ad4e09_10.get()
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l114_c1b047f1d0_2.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l115_7d3eede67d_3.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l116_1b5eaeac14_4.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l117_eddef7ff3e_5.get()
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l118_0f6ac37989_6.get()
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l119_ee62bc8e3f_7.get()
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l126_a538c967b7_17.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l128_3a025aedb1_22.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l130_57da4bd172_27
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l132_5f21fb8a24_32
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l134_a802cd0be7_37
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l136_ae846fa7aa_75
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            def value_111(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                                def invoke(argument12):
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                                def clone():
                                    value_112 = capture0.get()
                                    value_113 = _Cell(value_112)
                                    value_114 = capture1.get()
                                    value_115 = _Cell(value_114)
                                    value_116 = capture2.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = capture3.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = capture4.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = capture5.get()
                                    value_123 = _Cell(value_122)
                                    value_124 = capture6.get()
                                    value_125 = _Cell(value_124)
                                    value_126 = capture7.get()
                                    value_127 = _Cell(value_126)
                                    value_128 = capture8.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = capture9.get()
                                    value_131 = _Cell(value_130)
                                    value_132 = capture10.get()
                                    value_133 = _Cell(value_132)
                                    value_134 = capture11.get()
                                    value_135 = _Cell(value_134)
                                    return value_111(value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                            value_136 = _roots.keep(value_111(value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110))
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l126_a538c967b7_17.get()
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l132_5f21fb8a24_32
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l134_a802cd0be7_37
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            def value_144(capture0, capture1, capture2):
                                def invoke():
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac(state, capture0, capture1, capture2)
                                def clone():
                                    value_145 = capture0.get()
                                    value_146 = _Cell(value_145)
                                    value_147 = capture1.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = capture2.get()
                                    value_150 = _Cell(value_149)
                                    return value_144(value_146, value_148, value_150)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac), (state, capture0, capture1, capture2,))
                            value_151 = _roots.keep(value_144(value_139, value_141, value_143))
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = local_t2p_l123_b768544202_11.get()
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = local_t2p_l124_90f030d837_12.get()
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e(state, value_80, value_82, value_84, value_86, value_137, value_152, value_154, value_156)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_78:
                        raise
                except BaseException as value_78:
                    value_77 = value_78
                if not isinstance(value_77, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_77):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l137_81d478ef98_157 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_159 = local_t2p_l137_81d478ef98_157
                                            value_160 = local_t2p_l128_3a025aedb1_22.get()
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160.get()
                                            value_162 = len(value_161.cells)
                                            value_163 = int(value_162) & ((1 << 64) - 1)
                                            value_164 = float(value_163)
                                            value_165 = value_159 < value_164
                                            value_166 = value_165
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_166:
                                            break
                                        try:
                                            def value_167():
                                                nonlocal local_t2p_l137_81d478ef98_157
                                                with _roots.heap.statement_context:
                                                    value_168 = local_t2p_l128_3a025aedb1_22.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = local_t2p_l137_81d478ef98_157
                                                    value_171 = value_170
                                                    if math.isnan(value_171):
                                                        value_171 = 0
                                                    elif math.isinf(value_171):
                                                        value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                                    else:
                                                        value_171 = int(value_171)
                                                    value_172 = int(value_171) & ((1 << 64) - 1)
                                                    if value_172 < 0 or value_172 >= len(value_169.cells):
                                                        raise PortableFault(1, None)
                                                    value_173 = value_169.cells[value_172].get()
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_174)
                                            value_167()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_176():
                                                nonlocal local_t2p_l137_81d478ef98_157
                                                try:
                                                    value_177 = local_t2p_l137_81d478ef98_157
                                                    value_178 = value_177 + 1.0
                                                    local_t2p_l137_81d478ef98_157 = value_178
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_176()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l138_ca7e7b6362_178 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_180 = local_t2p_l138_ca7e7b6362_178
                                            value_181 = local_t2p_l126_a538c967b7_17.get()
                                            if value_181 is None:
                                                raise PortableFault(1, None)
                                            value_182 = value_181.get()
                                            value_183 = len(value_182.cells)
                                            value_184 = int(value_183) & ((1 << 64) - 1)
                                            value_185 = float(value_184)
                                            value_186 = value_180 < value_185
                                            value_187 = value_186
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_187:
                                            break
                                        try:
                                            def value_188():
                                                nonlocal local_t2p_l138_ca7e7b6362_178
                                                with _roots.heap.statement_context:
                                                    value_189 = local_t2p_l126_a538c967b7_17.get()
                                                    _stmt_stack[-1].append(value_189)
                                                    if value_189 is None:
                                                        raise PortableFault(1, None)
                                                    value_190 = value_189.get()
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = local_t2p_l138_ca7e7b6362_178
                                                    value_192 = value_191
                                                    if math.isnan(value_192):
                                                        value_192 = 0
                                                    elif math.isinf(value_192):
                                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                                    else:
                                                        value_192 = int(value_192)
                                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                                    if value_193 < 0 or value_193 >= len(value_190.cells):
                                                        raise PortableFault(1, None)
                                                    value_194 = value_190.cells[value_193].get()
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, value_195)
                                            value_188()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_197():
                                                nonlocal local_t2p_l138_ca7e7b6362_178
                                                try:
                                                    value_198 = local_t2p_l138_ca7e7b6362_178
                                                    value_199 = value_198 + 1.0
                                                    local_t2p_l138_ca7e7b6362_178 = value_199
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_197()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except BaseException as value_78:
                        value_77 = value_78
                if value_77 is not None:
                    raise value_77
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08, unit_8a5ee0abde68, unit_ac73ed8aef22, unit_b534c5afe96c, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_a as unit_8a5ee0abde68
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08 = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l139_5521bc3a57_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                local_t2p_l143_6d81c35155_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l143_6d81c35155_7.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[13].get() if value_10._addressed & (1 << 13) else value_10._fields[13])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l144_afba9a0f90_13 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l145_0cd52f4c23_14 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l146_e0c98ecf34_15 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l142_7614050236_3.get()
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = None
                        try:
                            value_20 = local_t2p_l143_6d81c35155_7.get()
                            _stmt_stack[-1].append(value_20)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = (value_21._fields[15].get() if value_21._addressed & (1 << 15) else value_21._fields[15])
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_19 = value_23
                        except PortableFault as value_24:
                            value_18 = value_24
                            value_19 = None
                        value_25 = local_t2p_l141_870182163f_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l143_6d81c35155_7.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_8c13f1e07e(state, capture0, capture1)
                            def clone():
                                value_30 = capture0.get()
                                value_31 = value_30.clone() if value_30 is not None else None
                                value_32 = _Cell(value_31)
                                value_33 = capture1.get()
                                value_34 = _Cell(value_33)
                                return value_29(value_32, value_34)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_8c13f1e07e, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_8c13f1e07e), (state, capture0, capture1,))
                        value_35 = _roots.keep(value_29(value_26, value_28))
                        if value_18 is not None:
                            raise value_18
                        value_19._cell(0).value = value_35
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_36 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_36:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_37 = local_t2p_l140_e536a2cffc_1.get()
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.invoke()
                            if value_38:
                                try:
                                    local_t2p_l145_0cd52f4c23_14 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l139_5521bc3a57_0.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_c3b52aa1a8(state, value_40)
                                    value_42 = not (value_41)
                                    if value_42:
                                        def value_43():
                                            nonlocal local_t2p_l144_afba9a0f90_13, local_t2p_l145_0cd52f4c23_14, local_t2p_l146_e0c98ecf34_15
                                            with _roots.heap.statement_context:
                                                value_44 = local_t2p_l142_7614050236_3.get()
                                                value_45 = value_44
                                                if value_44:
                                                    value_46 = local_t2p_l145_0cd52f4c23_14
                                                    value_45 = value_46
                                                value_47 = value_45
                                                if value_45:
                                                    value_48 = local_t2p_l146_e0c98ecf34_15
                                                    value_49 = not (value_48)
                                                    value_47 = value_49
                                                value_50 = value_47
                                                if value_47:
                                                    value_51 = local_t2p_l143_6d81c35155_7.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = (value_52._fields[5].get() if value_52._addressed & (1 << 5) else value_52._fields[5])
                                                    _stmt_stack[-1].append(value_53)
                                                    if value_53 is None:
                                                        raise PortableFault(1, None)
                                                    value_54 = value_53.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = (value_54._fields[4].get() if value_54._addressed & (1 << 4) else value_54._fields[4])
                                                    _stmt_stack[-1].append(value_55)
                                                    if value_55 is None:
                                                        raise PortableFault(1, None)
                                                    value_56 = value_55.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = len(value_56.cells)
                                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                                    value_59 = float(value_58)
                                                    value_60 = value_59 > 0.0
                                                    value_50 = value_60
                                                if value_50:
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l141_870182163f_2.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.invoke()
                                                    try:
                                                        local_t2p_l146_e0c98ecf34_15 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_63 = local_t2p_l139_5521bc3a57_0.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_3798f795d8(state, value_64)
                                                value_66 = not (value_65)
                                                if value_66:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_43()
                                    else:
                                        pass
                        try:
                            value_67 = local_t2p_l144_afba9a0f90_13
                            value_68 = value_67 + 1.0
                            local_t2p_l144_afba9a0f90_13 = value_68
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l144_afba9a0f90_13
                            value_70 = value_69 > 1024.0
                            if value_70:
                                _stmt_stack.append([])
                                try:
                                    value_71 = _Cell("t2p: browser startup did not settle within its task budget")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_71)
                                    _stmt_stack[-1].append(value_72)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l143_6d81c35155_7.get()
                            _stmt_stack[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = (value_74._fields[13].get() if value_74._addressed & (1 << 13) else value_74._fields[13])
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_76)
                        except (_Return, _Thrown) as _stmt_error:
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l143_6d81c35155_7.get()
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[13].get() if value_79._addressed & (1 << 13) else value_79._fields[13])
                _stmt_stack[-1].append(value_80)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                _stmt_stack[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = len(value_83.cells)
                value_85 = int(value_84) & ((1 << 64) - 1)
                value_86 = float(value_85)
                value_87 = value_86 > 0.0
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l143_6d81c35155_7.get()
                        _stmt_stack[-1].append(value_88)
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = (value_89._fields[13].get() if value_89._addressed & (1 << 13) else value_89._fields[13])
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l143_6d81c35155_7.get()
                        _stmt_stack[-1].append(value_92)
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = (value_93._fields[11].get() if value_93._addressed & (1 << 11) else value_93._fields[11])
                        _stmt_stack[-1].append(value_94)
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = (value_95._fields[6].get() if value_95._addressed & (1 << 6) else value_95._fields[6])
                        _stmt_stack[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.invoke()
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, value_91, value_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l143_6d81c35155_7.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_8a5ee0abde68.fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1(state, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = None
                try:
                    value_105 = local_t2p_l143_6d81c35155_7.get()
                    _stmt_stack[-1].append(value_105)
                    if value_105 is None:
                        raise PortableFault(1, None)
                    value_106 = value_105.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = (value_106._fields[15].get() if value_106._addressed & (1 << 15) else value_106._fields[15])
                    _stmt_stack[-1].append(value_107)
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107.get()
                    _stmt_stack[-1].append(value_108)
                    value_104 = value_108
                except PortableFault as value_109:
                    value_103 = value_109
                    value_104 = None
                def value_110():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e8825dccac(state)
                    def clone():
                        return value_110()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e8825dccac, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e8825dccac), (state, ))
                value_111 = _roots.keep(value_110())
                if value_103 is not None:
                    raise value_103
                value_104._cell(0).value = value_111
            except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = local_t2p_l143_6d81c35155_7.get()
                _stmt_stack[-1].append(value_114)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _stmt_stack[-1].append(value_115)
                value_116 = (value_115._fields[13].get() if value_115._addressed & (1 << 13) else value_115._fields[13])
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
                _stmt_stack[-1].append(value_118)
                if value_118 is None:
                    raise PortableFault(1, None)
                value_119 = value_118.get()
                _stmt_stack[-1].append(value_119)
                value_120 = len(value_119.cells)
                value_121 = int(value_120) & ((1 << 64) - 1)
                value_122 = float(value_121)
                value_123 = value_122 > 0.0
                if value_123:
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l143_6d81c35155_7.get()
                        _stmt_stack[-1].append(value_124)
                        if value_124 is None:
                            raise PortableFault(1, None)
                        value_125 = value_124.get()
                        _stmt_stack[-1].append(value_125)
                        value_126 = (value_125._fields[13].get() if value_125._addressed & (1 << 13) else value_125._fields[13])
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(50.0)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_127, value_128)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e = False
def fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4, local_t2p_l152_3241db987f_5, local_t2p_l153_32630c5be0_6, local_t2p_l154_d6377fcd0c_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e"
    global _linked_fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e, unit_1fd1babd2492, unit_ac73ed8aef22, unit_afafec92a2a5, unit_b534c5afe96c, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_replay_ts_replay_15484____c4263dc96e = True
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4, local_t2p_l152_3241db987f_5, local_t2p_l153_32630c5be0_6, local_t2p_l154_d6377fcd0c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_9 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                def value_11():
                                    def invoke():
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_880832adcf(state)
                                    def clone():
                                        return value_11()
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_880832adcf, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_880832adcf), (state, ))
                                value_12 = _roots.keep(value_11())
                                local_t2p_l155_a896252f35_12 = _roots.bind(_Cell(value_12))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_14 = local_t2p_l147_f90dc91665_0.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l148_6d4368a803_1.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l149_a3697c3e83_2.get()
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l151_9fc4f6207a_4.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l153_32630c5be0_6.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l154_d6377fcd0c_7.get()
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _roots.keep(local_t2p_l155_a896252f35_12)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                    def invoke(argument7):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7))
                                    def clone():
                                        value_29 = capture0.get()
                                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                                        value_31 = _Cell(value_30)
                                        value_32 = capture1.get()
                                        value_33 = _Cell(value_32)
                                        value_34 = capture2.get()
                                        value_35 = _Cell(value_34)
                                        value_36 = capture3.get()
                                        value_37 = value_36.clone() if value_36 is not None else None
                                        value_38 = _Cell(value_37)
                                        value_39 = capture4.get()
                                        value_40 = _Cell(value_39)
                                        value_41 = capture5.get()
                                        value_42 = _Cell(value_41)
                                        value_43 = capture6.get()
                                        value_44 = _Cell(value_43)
                                        return value_28(value_31, value_33, value_35, value_38, value_40, value_42, value_44)
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                                value_45 = _roots.keep(value_28(value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                                local_t2p_l156_cfe87aebb9_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_45)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_47 = local_t2p_l147_f90dc91665_0.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l148_6d4368a803_1.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l149_a3697c3e83_2.get()
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                def value_53():
                                    def invoke(argument0):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822(state, _Cell(argument0))
                                    def clone():
                                        return value_53()
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822), (state, ))
                                value_54 = _roots.keep(value_53())
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l150_e87f8ce08f_3.get()
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                def value_58(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_06cd476b96(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_59 = capture0.get()
                                        value_60 = _Cell(value_59)
                                        return value_58(value_60)
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_06cd476b96, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_06cd476b96), (state, capture0,))
                                value_61 = _roots.keep(value_58(value_57))
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l156_cfe87aebb9_45
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_c7c2a5ffb6(state, value_48, value_50, value_52, value_55, value_62, value_64)
                                _stmt_stack[-1].append(value_65)
                                local_t2p_l157_50fb04dc1b_65 = _roots.bind(_Cell(value_65))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_67 = None
                                try:
                                    try:
                                        def value_69():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_70 = local_t2p_l157_50fb04dc1b_65.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_71 = value_70.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_a5cfc22913(state, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    local_t2p_l158_d72a5b5a82_74 = value_74
                                                    _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_74)
                                                _stmt_stack.append([])
                                                try:
                                                    value_76 = _Cell("PCC_DOCUMENT_LAYOUT")
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    local_t2p_l159_6525af1b89_77 = value_77
                                                    _roots.scopes[-1].append(local_t2p_l159_6525af1b89_77)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_79 = local_t2p_l159_6525af1b89_77
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                                    value_82 = value_81
                                                    if value_81:
                                                        value_83 = local_t2p_l159_6525af1b89_77
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                                        value_86 = value_85 == "1"
                                                        value_82 = value_86
                                                    if value_82:
                                                        value_88 = local_t2p_l157_50fb04dc1b_65.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = local_t2p_l158_d72a5b5a82_74
                                                        value_93 = _Cell(value_92)
                                                        _stmt_stack[-1].append(value_93)
                                                        def value_94():
                                                            def invoke(argument0, argument1):
                                                                return fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb(state, _Cell(argument0), _Cell(argument1))
                                                            def clone():
                                                                return value_94()
                                                            return _Function(fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb), (state, ))
                                                        value_95 = _roots.keep(value_94())
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_6f239b8bfb(state, value_91, value_93, value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_87 = value_97
                                                    else:
                                                        value_98 = local_t2p_l158_d72a5b5a82_74
                                                        value_87 = value_98
                                                    local_t2p_l160_dba3228c45_98 = value_87
                                                    _roots.scopes[-1].append(local_t2p_l160_dba3228c45_98)
                                                _stmt_stack.append([])
                                                try:
                                                    value_100 = local_t2p_l157_50fb04dc1b_65.get()
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = local_t2p_l155_a896252f35_12.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = local_t2p_l160_dba3228c45_98
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c(state)
                                                    value_107 = not (value_106)
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4b5efd1e08(state, value_101, value_103, value_105, value_108)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_110 = local_t2p_l152_3241db987f_5.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    if value_110 is None:
                                                        raise PortableFault(1, None)
                                                    value_111 = value_110.invoke()
                                                _stmt_stack.append([])
                                                try:
                                                    value_112 = local_t2p_l157_50fb04dc1b_65.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = local_t2p_l152_3241db987f_5.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = local_t2p_l160_dba3228c45_98
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = fn_t2p_rt_browser_replay_ts_documentClicks__a5f238f9c4(state, value_113, value_115, value_117)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_119 = _roots.keep("t2p-browser-replay: original source initialization completed; native rendering is not qualified")
                                                    sys.stdout.write(" ".join([value_119]) + "\n")
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_120 = _roots.keep("t2p-browser-replay: document nodes")
                                                    value_121 = local_t2p_l157_50fb04dc1b_65.get()
                                                    _stmt_stack[-1].append(value_121)
                                                    if value_121 is None:
                                                        raise PortableFault(1, None)
                                                    value_122 = value_121.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = (value_122._fields[0].get() if value_122._addressed & (1 << 0) else value_122._fields[0])
                                                    _stmt_stack[-1].append(value_123)
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = (value_124._fields[1].get() if value_124._addressed & (1 << 1) else value_124._fields[1])
                                                    _stmt_stack[-1].append(value_125)
                                                    if value_125 is None:
                                                        raise PortableFault(1, None)
                                                    value_126 = value_125.get()
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
                                                    _stmt_stack[-1].append(value_127)
                                                    if value_127 is None:
                                                        raise PortableFault(1, None)
                                                    value_128 = value_127.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                                    _stmt_stack[-1].append(value_129)
                                                    if value_129 is None:
                                                        raise PortableFault(1, None)
                                                    value_130 = value_129.get()
                                                    _stmt_stack[-1].append(value_130)
                                                    value_131 = len(value_130.cells)
                                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                                    value_133 = float(value_132)
                                                    value_134 = _roots.keep(_t2p_float_text(value_133, 64, "Decimal"))
                                                    sys.stdout.write(" ".join([value_120, value_134]) + "\n")
                                        value_69()
                                    except _Thrown as value_68:
                                        raise
                                except BaseException as value_68:
                                    value_67 = value_68
                                if not isinstance(value_67, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_67):
                                            def value_135():
                                                _stmt_stack.append([])
                                                try:
                                                    value_136 = local_t2p_l157_50fb04dc1b_65.get()
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_eeee181d2c(state, value_137)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_135()
                                    except BaseException as value_68:
                                        value_67 = value_68
                                if value_67 is not None:
                                    raise value_67
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l161_56399994a4_138 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_140 = local_t2p_l161_56399994a4_138.get()
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_141)
                                    value_143 = "t2p: browser source exception: " + value_142
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_144)
                                    _stmt_stack[-1].append(value_145)
                                except (_Return, _Thrown) as _stmt_error:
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
                            raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            pass
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4a08dba7(state, local_t2p_l162_8080691cd2_0):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4a08dba7"
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a.get()
                local_t2p_l163_2b47db7f96_2 = value_2
                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l162_8080691cd2_0.get()
                state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l163_2b47db7f96_2
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb = False
def fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb(state, local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb"
    global _linked_fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb, unit_767dd32693a4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_hostBox_18308___e720c7d9bb = True
    with state._heap.frame(state, (local_t2p_l164_eedf7b2887_0, local_t2p_l165_e9f40e69ab_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("r")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l166_17780fbaaa_6 = value_6
                _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l166_17780fbaaa_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = value_10 != ""
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: native box channel unavailable")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l167_539316a31d_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l167_539316a31d_14)
                            value_17 = value_16
                        raise _Return(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_18 = local_t2p_l166_17780fbaaa_6
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[9].get() if value_19._addressed & (1 << 9) else value_19._fields[9])
                        value_21 = local_t2p_l166_17780fbaaa_6
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[10].get() if value_22._addressed & (1 << 10) else value_22._fields[10])
                        value_24 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_20, value_23)
                        local_t2p_l168_b0cb593167_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l168_b0cb593167_24)
                    value_27 = value_26
                local_t2p_l169_cfb1510321_27 = value_27
                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = local_t2p_l164_eedf7b2887_0.get()
                                    local_t2p_l170_ee05324780_31 = value_31
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = local_t2p_l170_ee05324780_31
                                value_34 = value_33 == 0.0
                                if value_34:
                                    value_35 = "0"
                                else:
                                    value_36 = local_t2p_l170_ee05324780_31
                                    value_37 = _roots.keep(_t2p_float_text(value_36, 64, "Decimal"))
                                    value_35 = value_37
                                value_38 = _roots.keep(value_35)
                            value_39 = "T2_BROWSER_BOX " + value_38
                            value_40 = value_39 + " "
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = local_t2p_l165_e9f40e69ab_1.get()
                                    local_t2p_l171_a234491217_41 = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = local_t2p_l171_a234491217_41
                                value_44 = value_43 == 0.0
                                if value_44:
                                    value_45 = "0"
                                else:
                                    value_46 = local_t2p_l171_a234491217_41
                                    value_47 = _roots.keep(_t2p_float_text(value_46, 64, "Decimal"))
                                    value_45 = value_47
                                value_48 = _roots.keep(value_45)
                            value_49 = value_40 + value_48
                            value_50 = _roots.keep(value_49)
                            sys.stdout.write(" ".join([value_50]) + "\n")
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_51 = local_t2p_l169_cfb1510321_27
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(64.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            raise _Return(value_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_30:
                        raise
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l169_cfb1510321_27
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_56)
                                _stmt_stack[-1].append(value_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_6f239b8bfb(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_6f239b8bfb"
    with state._heap.frame(state, (local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l172_329f1406cf_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l175_9a4619eb6b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l176_e12fe5541c_9 = _roots.bind(_Cell(0.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = -(1.0)
                local_t2p_l177_6943ff4e80_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l178_3fae759af4_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l178_3fae759af4_13)
                    value_16 = value_15
                local_t2p_l179_3f91bb9e57_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l180_1b5db7117d_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l180_1b5db7117d_18)
                    value_21 = value_20
                local_t2p_l181_d33c509333_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l173_06567c6827_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l175_9a4619eb6b_8
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _roots.keep(local_t2p_l176_e12fe5541c_9)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _roots.keep(local_t2p_l177_6943ff4e80_11)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _roots.keep(local_t2p_l179_3f91bb9e57_16)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _roots.keep(local_t2p_l181_d33c509333_21)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ca093a86ae(state, capture0, capture1, capture2, capture3, capture4, capture5)
                    def clone():
                        value_36 = capture0.get()
                        value_37 = value_36.clone() if value_36 is not None else None
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture2.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture4.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture5.get()
                        value_48 = _Cell(value_47)
                        return value_35(value_38, value_40, value_42, value_44, value_46, value_48)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ca093a86ae, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ca093a86ae), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_49 = _roots.keep(value_35(value_24, value_26, value_28, value_30, value_32, value_34))
                local_t2p_l182_cadb927072_49 = value_49
                _roots.scopes[-1].append(local_t2p_l182_cadb927072_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = None
                try:
                    value_53 = local_t2p_l172_329f1406cf_0.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = (value_54._fields[15].get() if value_54._addressed & (1 << 15) else value_54._fields[15])
                    _stmt_stack[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_52 = value_56
                except PortableFault as value_57:
                    value_51 = value_57
                    value_52 = None
                value_58 = local_t2p_l172_329f1406cf_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l174_40543aba3e_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l175_9a4619eb6b_8
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _roots.keep(local_t2p_l176_e12fe5541c_9)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _roots.keep(local_t2p_l177_6943ff4e80_11)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _roots.keep(local_t2p_l179_3f91bb9e57_16)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _roots.keep(local_t2p_l181_d33c509333_21)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l182_cadb927072_49
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = value_77.clone() if value_77 is not None else None
                        value_79 = _Cell(value_78)
                        value_80 = capture2.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture3.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture4.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture5.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture6.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture7.get()
                        value_91 = value_90.clone() if value_90 is not None else None
                        value_92 = _Cell(value_91)
                        return value_74(value_76, value_79, value_81, value_83, value_85, value_87, value_89, value_92)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_93 = _roots.keep(value_74(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73))
                if value_51 is not None:
                    raise value_51
                value_52._cell(1).value = value_93
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l182_cadb927072_49
                _roots.operands[0].append(value_94)
                return value_94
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

_linked_fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35 = False
def fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35(state, local_t2p_l183_c8ce4b4dfb_0) -> str:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35"
    global _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35 = True
    with state._heap.frame(state, (local_t2p_l183_c8ce4b4dfb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l183_c8ce4b4dfb_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l184_b59a86a168_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l184_b59a86a168_5)
                    value_8 = value_7
                local_t2p_l185_cf50a3ed13_8 = value_8
                _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l185_cf50a3ed13_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 < 1.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l185_cf50a3ed13_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = len(value_18.cells)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    value_21 = float(value_20)
                    value_22 = value_21 > 6.0
                    value_16 = value_22
                value_23 = value_16
                if not value_16:
                    value_24 = local_t2p_l185_cf50a3ed13_8
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 0.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    value_29 = value_28 == 48.0
                    value_23 = value_29
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: invalid desktop descriptor")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_30)
                        _stmt_stack[-1].append(value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l186_9ff616a9ae_31 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l187_a8ac76b31e_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_34 = local_t2p_l187_a8ac76b31e_32
                            value_35 = local_t2p_l185_cf50a3ed13_8
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_34 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l185_cf50a3ed13_8
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l187_a8ac76b31e_32
                                value_45 = value_44
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46].get()
                                value_48 = value_47 < 48.0
                                value_49 = value_48
                                if not value_48:
                                    value_50 = local_t2p_l185_cf50a3ed13_8
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l187_a8ac76b31e_32
                                    value_53 = value_52
                                    if math.isnan(value_53):
                                        value_53 = 0
                                    elif math.isinf(value_53):
                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                    else:
                                        value_53 = int(value_53)
                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                    if value_54 < 0 or value_54 >= len(value_51.cells):
                                        raise PortableFault(1, None)
                                    value_55 = value_51.cells[value_54].get()
                                    value_56 = value_55 > 57.0
                                    value_49 = value_56
                                if value_49:
                                    with _roots.heap.statement_context:
                                        value_57 = _Cell("t2p: invalid desktop descriptor")
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_57)
                                        _stmt_stack[-1].append(value_58)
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
                                value_59 = local_t2p_l186_9ff616a9ae_31
                                value_60 = value_59 * 10.0
                                value_61 = local_t2p_l185_cf50a3ed13_8
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                value_63 = local_t2p_l187_a8ac76b31e_32
                                value_64 = value_63
                                if math.isnan(value_64):
                                    value_64 = 0
                                elif math.isinf(value_64):
                                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                else:
                                    value_64 = int(value_64)
                                value_65 = int(value_64) & ((1 << 64) - 1)
                                if value_65 < 0 or value_65 >= len(value_62.cells):
                                    raise PortableFault(1, None)
                                value_66 = value_62.cells[value_65].get()
                                value_67 = value_60 + value_66
                                value_68 = value_67 - 48.0
                                local_t2p_l186_9ff616a9ae_31 = value_68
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
                            try:
                                value_69 = local_t2p_l187_a8ac76b31e_32
                                value_70 = value_69 + 1.0
                                local_t2p_l187_a8ac76b31e_32 = value_70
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
                value_71 = local_t2p_l186_9ff616a9ae_31
                value_72 = value_71 < 3.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("t2p: standard streams cannot carry desktop requests")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_73)
                        _stmt_stack[-1].append(value_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l183_c8ce4b4dfb_0.get()
                value_76 = "/dev/fd/" + value_75
                return value_76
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

def fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178"
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l189_8a5c294126_1.get()
                local_t2p_l190_f685e4f0ec_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l191_cb775d94fb_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l191_cb775d94fb_4
                            value_7 = value_6 < 4.0
                            value_8 = value_7
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_8:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l188_42f5e9db0d_0.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9 is None:
                                    raise PortableFault(1, None)
                                value_10 = value_9.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = local_t2p_l190_f685e4f0ec_3
                                if 256.0 == 0.0:
                                    value_12 = float('nan')
                                else:
                                    try:
                                        value_12 = math.fmod(value_11, 256.0)
                                    except ValueError:
                                        value_12 = float('nan')
                                value_13 = value_10.capacity
                                try:
                                    value_10.cells.append(_Cell(value_12))
                                    value_14 = len(value_10.cells)
                                    value_10.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
                                    if value_10.capacity != value_13:
                                        value_10.owner = object()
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
                                value_15 = local_t2p_l190_f685e4f0ec_3
                                value_16 = local_t2p_l190_f685e4f0ec_3
                                if 256.0 == 0.0:
                                    value_17 = float('nan')
                                else:
                                    try:
                                        value_17 = math.fmod(value_16, 256.0)
                                    except ValueError:
                                        value_17 = float('nan')
                                value_18 = value_15 - value_17
                                if 256.0 == 0.0:
                                    value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 256.0))
                                else:
                                    value_19 = value_18 / 256.0
                                local_t2p_l190_f685e4f0ec_3 = value_19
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
                            try:
                                value_20 = local_t2p_l191_cb775d94fb_4
                                value_21 = value_20 + 1.0
                                local_t2p_l191_cb775d94fb_4 = value_21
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_pushUnits_20899_e7a0b50cde(state, local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushUnits_20899_e7a0b50cde"
    with state._heap.frame(state, (local_t2p_l192_b4c235048b_0, local_t2p_l193_447a231ebb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l194_cfeac37c04_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l194_cfeac37c04_2
                            value_5 = local_t2p_l193_447a231ebb_1.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            try:
                                value_12 = local_t2p_l193_447a231ebb_1.get()
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = local_t2p_l194_cfeac37c04_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                local_t2p_l195_c327a541d6_17 = value_17
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l192_b4c235048b_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l195_c327a541d6_17
                                if 256.0 == 0.0:
                                    value_22 = float('nan')
                                else:
                                    try:
                                        value_22 = math.fmod(value_21, 256.0)
                                    except ValueError:
                                        value_22 = float('nan')
                                value_23 = value_20.capacity
                                try:
                                    value_20.cells.append(_Cell(value_22))
                                    value_24 = len(value_20.cells)
                                    value_20.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                                    if value_20.capacity != value_23:
                                        value_20.owner = object()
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
                                value_25 = local_t2p_l192_b4c235048b_0.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l195_c327a541d6_17
                                value_28 = local_t2p_l195_c327a541d6_17
                                if 256.0 == 0.0:
                                    value_29 = float('nan')
                                else:
                                    try:
                                        value_29 = math.fmod(value_28, 256.0)
                                    except ValueError:
                                        value_29 = float('nan')
                                value_30 = value_27 - value_29
                                if 256.0 == 0.0:
                                    value_31 = float('nan') if value_30 == 0.0 or math.isnan(value_30) else math.copysign(float('inf'), value_30 * math.copysign(1.0, 256.0))
                                else:
                                    value_31 = value_30 / 256.0
                                value_32 = value_26.capacity
                                try:
                                    value_26.cells.append(_Cell(value_31))
                                    value_33 = len(value_26.cells)
                                    value_26.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_26.capacity != value_32:
                                        value_26.owner = object()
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
                                value_34 = local_t2p_l194_cfeac37c04_2
                                value_35 = value_34 + 1.0
                                local_t2p_l194_cfeac37c04_2 = value_35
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d = False
def fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4, local_t2p_l201_6cec617665_5):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d, unit_767dd32693a4, unit_ac73ed8aef22, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d = True
    with state._heap.frame(state, (local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4, local_t2p_l201_6cec617665_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l196_c7afb23433_0.get()
                value_8 = local_t2p_l197_205f8a75d2_1.get()
                value_9 = value_7 == value_8
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: distinct desktop pipes required")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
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
                value_12 = local_t2p_l196_c7afb23433_0.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35(state, value_13)
                local_t2p_l202_29620d5fd4_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l197_205f8a75d2_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_browser_replay_ts_documentDescrip_ff782f1d35(state, value_17)
                local_t2p_l203_4e0e49947a_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l200_41909c15b8_4.get()
                        value_21 = value_20.encode('utf-16-le')
                        def value_22(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_23 = value_22(value_21)
                        local_t2p_l204_5d2babe075_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l204_5d2babe075_23)
                    value_26 = value_25
                local_t2p_l205_1523613f66_26 = value_26
                _roots.scopes[-1].append(local_t2p_l205_1523613f66_26)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l201_6cec617665_5.get()
                        value_29 = value_28.encode('utf-16-le')
                        def value_30(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_31 = value_30(value_29)
                        local_t2p_l206_5d7f623191_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l206_5d7f623191_31)
                    value_34 = value_33
                local_t2p_l207_f203ca8f52_34 = value_34
                _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_34)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = _Vector([], 0)
                        local_t2p_l208_22c452a454_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l208_22c452a454_36)
                    value_39 = value_38
                local_t2p_l209_724b6680cc_39 = value_39
                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l205_1523613f66_26
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45 > 2048.0
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l207_f203ca8f52_34
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_52 > 4194304.0
                    value_47 = value_53
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell("t2p: desktop request exceeds size limit")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_54)
                        _stmt_stack[-1].append(value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l209_724b6680cc_39
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l198_da5bf2b888_2.get()
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178(state, value_57, value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l209_724b6680cc_39
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l199_7c77063e68_3.get()
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178(state, value_62, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l209_724b6680cc_39
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l205_1523613f66_26
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178(state, value_67, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l209_724b6680cc_39
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l207_f203ca8f52_34
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = fn_t2p_rt_browser_replay_ts_pushWord_20766__f46964d178(state, value_76, value_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l209_724b6680cc_39
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l205_1523613f66_26
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = fn_t2p_rt_browser_replay_ts_pushUnits_20899_e7a0b50cde(state, value_85, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = local_t2p_l209_724b6680cc_39
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l207_f203ca8f52_34
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = fn_t2p_rt_browser_replay_ts_pushUnits_20899_e7a0b50cde(state, value_90, value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l203_4e0e49947a_18
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(0.0)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("w")
                _stmt_stack[-1].append(value_97)
                value_98 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_95, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                local_t2p_l210_0f00f135c2_98 = value_98
                _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_98)
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l210_0f00f135c2_98
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                value_103 = value_102 != ""
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = _Cell("t2p: desktop request pipe unavailable")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_104)
                        _stmt_stack[-1].append(value_105)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_106 = local_t2p_l210_0f00f135c2_98
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        value_108 = (value_107._fields[9].get() if value_107._addressed & (1 << 9) else value_107._fields[9])
                        value_109 = local_t2p_l210_0f00f135c2_98
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        value_111 = (value_110._fields[10].get() if value_110._addressed & (1 << 10) else value_110._fields[10])
                        value_112 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_108, value_111)
                        local_t2p_l211_804722c2e7_112 = _roots.bind(_Cell(value_112))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l211_804722c2e7_112)
                    value_115 = value_114
                local_t2p_l212_c44a312e45_115 = value_115
                _roots.scopes[-1].append(local_t2p_l212_c44a312e45_115)
            except (_Return, _Thrown) as _stmt_error:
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
                value_117 = None
                try:
                    try:
                        try:
                            local_t2p_l213_82c75efeee_118 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_120 = local_t2p_l213_82c75efeee_118
                                    value_121 = local_t2p_l209_724b6680cc_39
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = len(value_122.cells)
                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                    value_125 = float(value_124)
                                    value_126 = value_120 < value_125
                                    value_127 = value_126
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_127:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_128 = local_t2p_l212_c44a312e45_115
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = local_t2p_l209_724b6680cc_39
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = local_t2p_l213_82c75efeee_118
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = local_t2p_l209_724b6680cc_39
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = len(value_135.cells)
                                            value_137 = int(value_136) & ((1 << 64) - 1)
                                            value_138 = float(value_137)
                                            value_139 = local_t2p_l213_82c75efeee_118
                                            value_140 = value_138 - value_139
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, value_129, value_131, value_133, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            local_t2p_l214_0cab2ba1c0_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_142)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_144 = local_t2p_l214_0cab2ba1c0_142
                                            if value_144 is None:
                                                raise PortableFault(1, None)
                                            value_145 = value_144.get()
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                                            value_147 = value_146 != ""
                                            value_148 = value_147
                                            if not value_147:
                                                value_149 = local_t2p_l214_0cab2ba1c0_142
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                                                value_152 = value_151 <= 0.0
                                                value_148 = value_152
                                            value_153 = value_148
                                            if not value_148:
                                                value_154 = local_t2p_l214_0cab2ba1c0_142
                                                if value_154 is None:
                                                    raise PortableFault(1, None)
                                                value_155 = value_154.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = (value_155._fields[3].get() if value_155._addressed & (1 << 3) else value_155._fields[3])
                                                value_157 = local_t2p_l209_724b6680cc_39
                                                if value_157 is None:
                                                    raise PortableFault(1, None)
                                                value_158 = value_157.get()
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = len(value_158.cells)
                                                value_160 = int(value_159) & ((1 << 64) - 1)
                                                value_161 = float(value_160)
                                                value_162 = local_t2p_l213_82c75efeee_118
                                                value_163 = value_161 - value_162
                                                value_164 = value_156 > value_163
                                                value_153 = value_164
                                            if value_153:
                                                def value_165():
                                                    nonlocal local_t2p_l202_29620d5fd4_14, local_t2p_l203_4e0e49947a_18, local_t2p_l213_82c75efeee_118
                                                    with _roots.heap.statement_context:
                                                        value_166 = _Cell("t2p: desktop request transmission failed")
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                value_165()
                                            else:
                                                pass
                                        try:
                                            value_168 = local_t2p_l213_82c75efeee_118
                                            value_169 = local_t2p_l214_0cab2ba1c0_142
                                            if value_169 is None:
                                                raise PortableFault(1, None)
                                            value_170 = value_169.get()
                                            value_171 = (value_170._fields[3].get() if value_170._addressed & (1 << 3) else value_170._fields[3])
                                            value_172 = value_168 + value_171
                                            local_t2p_l213_82c75efeee_118 = value_172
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
                    except _Thrown as value_118:
                        raise
                except BaseException as value_118:
                    value_117 = value_118
                if not isinstance(value_117, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_117):
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l212_c44a312e45_115
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_174)
                                _stmt_stack[-1].append(value_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_118:
                        value_117 = value_118
                if value_117 is not None:
                    raise value_117
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l202_29620d5fd4_14
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(0.0)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("r")
                _stmt_stack[-1].append(value_179)
                value_180 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_177, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                local_t2p_l215_d22d0faa12_180 = value_180
                _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_180)
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = local_t2p_l215_d22d0faa12_180
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                _stmt_stack[-1].append(value_183)
                value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                value_185 = value_184 != ""
                if value_185:
                    _stmt_stack.append([])
                    try:
                        value_186 = _Cell("t2p: desktop reply pipe unavailable")
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_186)
                        _stmt_stack[-1].append(value_187)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_188 = local_t2p_l215_d22d0faa12_180
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        value_190 = (value_189._fields[9].get() if value_189._addressed & (1 << 9) else value_189._fields[9])
                        value_191 = local_t2p_l215_d22d0faa12_180
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191.get()
                        value_193 = (value_192._fields[10].get() if value_192._addressed & (1 << 10) else value_192._fields[10])
                        value_194 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_190, value_193)
                        local_t2p_l216_8c17a7d239_194 = _roots.bind(_Cell(value_194))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_196 = _roots.keep(local_t2p_l216_8c17a7d239_194)
                    value_197 = value_196
                local_t2p_l217_b4ca42f6f8_197 = value_197
                _roots.scopes[-1].append(local_t2p_l217_b4ca42f6f8_197)
            except (_Return, _Thrown) as _stmt_error:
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
                value_199 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_201 = local_t2p_l217_b4ca42f6f8_197
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(8.0)
                                _stmt_stack[-1].append(value_203)
                                value_204 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_202, value_203)
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l218_d0778f7314_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l218_d0778f7314_204)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_206 = local_t2p_l218_d0778f7314_204
                                if value_206 is None:
                                    raise PortableFault(1, None)
                                value_207 = value_206.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = len(value_207.cells)
                                value_209 = int(value_208) & ((1 << 64) - 1)
                                value_210 = float(value_209)
                                value_211 = value_210 != 8.0
                                if value_211:
                                    _stmt_stack.append([])
                                    try:
                                        value_212 = _Cell("t2p: desktop reply is missing")
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_212)
                                        _stmt_stack[-1].append(value_213)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_214 = local_t2p_l218_d0778f7314_204
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell(0.0)
                                _stmt_stack[-1].append(value_216)
                                value_217 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_215, value_216)
                                local_t2p_l219_02df5149c4_217 = value_217
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_219 = local_t2p_l218_d0778f7314_204
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = _Cell(4.0)
                                _stmt_stack[-1].append(value_221)
                                value_222 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_220, value_221)
                                local_t2p_l220_e44eb8cb0e_222 = value_222
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_224 = local_t2p_l220_e44eb8cb0e_222
                                value_225 = value_224 > 4194304.0
                                if value_225:
                                    _stmt_stack.append([])
                                    try:
                                        value_226 = _Cell("t2p: desktop reply exceeds size limit")
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_226)
                                        _stmt_stack[-1].append(value_227)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_228 = local_t2p_l217_b4ca42f6f8_197
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l220_e44eb8cb0e_222
                                value_231 = 2.0 * value_230
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = fn_t2p_rt_browser_replay_ts_inputBytes_2630_482c19ee3c(state, value_229, value_232)
                                _stmt_stack[-1].append(value_233)
                                local_t2p_l221_d6c300ab65_233 = _roots.bind(_Cell(value_233))
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_235 = _Vector([], 0)
                                        local_t2p_l222_6f0d581dde_235 = _roots.bind(_Cell(value_235))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_237 = _roots.keep(local_t2p_l222_6f0d581dde_235)
                                    value_238 = value_237
                                local_t2p_l223_5ab93ccfa9_238 = _roots.bind(_Cell(value_238))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_240 = local_t2p_l221_d6c300ab65_233.get()
                                _stmt_stack[-1].append(value_240)
                                if value_240 is None:
                                    raise PortableFault(1, None)
                                value_241 = value_240.get()
                                _stmt_stack[-1].append(value_241)
                                value_242 = len(value_241.cells)
                                value_243 = int(value_242) & ((1 << 64) - 1)
                                value_244 = float(value_243)
                                value_245 = local_t2p_l220_e44eb8cb0e_222
                                value_246 = 2.0 * value_245
                                value_247 = value_244 != value_246
                                if value_247:
                                    _stmt_stack.append([])
                                    try:
                                        value_248 = _Cell("t2p: desktop reply is incomplete")
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_248)
                                        _stmt_stack[-1].append(value_249)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l224_cf6aece5de_249 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_251 = local_t2p_l224_cf6aece5de_249
                                            value_252 = local_t2p_l221_d6c300ab65_233.get()
                                            if value_252 is None:
                                                raise PortableFault(1, None)
                                            value_253 = value_252.get()
                                            value_254 = len(value_253.cells)
                                            value_255 = int(value_254) & ((1 << 64) - 1)
                                            value_256 = float(value_255)
                                            value_257 = value_251 < value_256
                                            value_258 = value_257
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_258:
                                            break
                                        try:
                                            def value_259():
                                                nonlocal local_t2p_l202_29620d5fd4_14, local_t2p_l203_4e0e49947a_18, local_t2p_l219_02df5149c4_217, local_t2p_l220_e44eb8cb0e_222, local_t2p_l224_cf6aece5de_249
                                                with _roots.heap.statement_context:
                                                    value_260 = local_t2p_l223_5ab93ccfa9_238.get()
                                                    _stmt_stack[-1].append(value_260)
                                                    if value_260 is None:
                                                        raise PortableFault(1, None)
                                                    value_261 = value_260.get()
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = local_t2p_l221_d6c300ab65_233.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    if value_262 is None:
                                                        raise PortableFault(1, None)
                                                    value_263 = value_262.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l224_cf6aece5de_249
                                                    value_265 = value_264
                                                    if math.isnan(value_265):
                                                        value_265 = 0
                                                    elif math.isinf(value_265):
                                                        value_265 = ((1 << 64) - 1) if value_265 > 0 else 0
                                                    else:
                                                        value_265 = int(value_265)
                                                    value_266 = int(value_265) & ((1 << 64) - 1)
                                                    if value_266 < 0 or value_266 >= len(value_263.cells):
                                                        raise PortableFault(1, None)
                                                    value_267 = value_263.cells[value_266].get()
                                                    value_268 = local_t2p_l221_d6c300ab65_233.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    if value_268 is None:
                                                        raise PortableFault(1, None)
                                                    value_269 = value_268.get()
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = local_t2p_l224_cf6aece5de_249
                                                    value_271 = value_270 + 1.0
                                                    value_272 = value_271
                                                    if math.isnan(value_272):
                                                        value_272 = 0
                                                    elif math.isinf(value_272):
                                                        value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                                                    else:
                                                        value_272 = int(value_272)
                                                    value_273 = int(value_272) & ((1 << 64) - 1)
                                                    if value_273 < 0 or value_273 >= len(value_269.cells):
                                                        raise PortableFault(1, None)
                                                    value_274 = value_269.cells[value_273].get()
                                                    value_275 = 256.0 * value_274
                                                    value_276 = value_267 + value_275
                                                    value_277 = value_261.capacity
                                                    try:
                                                        value_261.cells.append(_Cell(value_276))
                                                        value_278 = len(value_261.cells)
                                                        value_261.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                                                        if value_261.capacity != value_277:
                                                            value_261.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_259()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_279():
                                                nonlocal local_t2p_l202_29620d5fd4_14, local_t2p_l203_4e0e49947a_18, local_t2p_l219_02df5149c4_217, local_t2p_l220_e44eb8cb0e_222, local_t2p_l224_cf6aece5de_249
                                                try:
                                                    value_280 = local_t2p_l224_cf6aece5de_249
                                                    value_281 = value_280 + 2.0
                                                    local_t2p_l224_cf6aece5de_249 = value_281
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_279()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_282 = local_t2p_l219_02df5149c4_217
                                        value_283 = local_t2p_l223_5ab93ccfa9_238.get()
                                        _stmt_stack[-1].append(value_283)
                                        if value_283 is None:
                                            raise PortableFault(1, None)
                                        value_284 = value_283.get()
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = 0.0
                                        if math.isnan(value_285):
                                            value_285 = 0
                                        elif math.isinf(value_285):
                                            value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
                                        else:
                                            value_285 = int(value_285)
                                        value_286 = int(value_285) & ((1 << 64) - 1)
                                        value_287 = local_t2p_l223_5ab93ccfa9_238.get()
                                        _stmt_stack[-1].append(value_287)
                                        if value_287 is None:
                                            raise PortableFault(1, None)
                                        value_288 = value_287.get()
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = len(value_288.cells)
                                        value_290 = int(value_289) & ((1 << 64) - 1)
                                        value_291 = float(value_290)
                                        value_292 = value_291
                                        if math.isnan(value_292):
                                            value_292 = 0
                                        elif math.isinf(value_292):
                                            value_292 = ((1 << 64) - 1) if value_292 > 0 else 0
                                        else:
                                            value_292 = int(value_292)
                                        value_293 = int(value_292) & ((1 << 64) - 1)
                                        if value_286 < 0 or value_293 < value_286 or value_293 > len(value_284.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_294 = _roots.keep(bytearray())
                                        for value_295 in range(value_286, value_293):
                                            value_296 = _roots.keep(value_284.cells[value_295].get())
                                            if not (0 <= value_296 <= 65535) or int(value_296) != value_296:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_297 = int(value_296)
                                            value_294.append(value_297 & 255)
                                            value_294.append(value_297 >> 8)
                                        try:
                                            value_298 = value_294.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_299 = _roots.keep(unit_b534c5afe96c.Type_t2p_rt_browser_program_ts_JsDesktopReply_32cbdbe1db(value_282, value_298))
                                        local_t2p_l225_a8efe57cb0_299 = _roots.bind(_Cell(value_299))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_301 = _roots.keep(local_t2p_l225_a8efe57cb0_299)
                                    value_302 = value_301
                                raise _Return(value_302)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_200:
                        raise
                except BaseException as value_200:
                    value_199 = value_200
                if not isinstance(value_199, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_199):
                            _stmt_stack.append([])
                            try:
                                value_303 = local_t2p_l217_b4ca42f6f8_197
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_304)
                                _stmt_stack[-1].append(value_305)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_200:
                        value_199 = value_200
                if value_199 is not None:
                    raise value_199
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_e451c55e5f(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_e451c55e5f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, _leaf_result))

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_96d8f2d89b(state, local_t2p_l230_8e22a7c75d_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_96d8f2d89b"
    with state._heap.frame(state, (local_t2p_l230_8e22a7c75d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e520428185(state, local_t2p_l231_a364d5672e_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e520428185"
    with state._heap.frame(state, (local_t2p_l231_a364d5672e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e4e88f4c60(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_e4e88f4c60"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_94cab8dacb(state, local_t2p_l232_30d45adcf1_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_94cab8dacb"
    with state._heap.frame(state, (local_t2p_l232_30d45adcf1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_a0e52d65c8(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_a0e52d65c8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d(state, local_t2p_l233_e0ea624ee3_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l233_e0ea624ee3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = "t2p: Electron IPC host handler is not connected: " + value_4
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10, unit_41a0f735a912, unit_59bd8e19b0fc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_9f7cef4e10 = True
    with state._heap.frame(state, (local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l237_c486ecb3d7_3.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l235_26c22d455c_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l237_c486ecb3d7_3.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                        value_18 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_17)
                        local_t2p_l238_82cc8a8f4f_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l238_82cc8a8f4f_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d(state, _Cell(argument0))
                    def clone():
                        return value_23()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e27862182d), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_10, value_12, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l239_4a1fc9c484_26 = value_26
                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l236_fe30b3e5b5_2.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l239_4a1fc9c484_26
                value_31 = value_29.capacity
                try:
                    value_29.cells.append(_Cell(value_30))
                    value_32 = len(value_29.cells)
                    value_29.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_29.capacity != value_31:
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
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l239_4a1fc9c484_26
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l234_99f8724dff_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_38]) + "\n")
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_f198b930cd(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_f198b930cd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd, unit_1fd1babd2492, unit_3d0c4d3b503e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a5242f7ecd = True
    with state._heap.frame(state, (local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l241_ea025e53d8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_b7981cc2f3(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l241_ea025e53d8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("webPreferences")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l242_b6edf2537f_9 = value_9
                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l242_b6edf2537f_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("nodeIntegration")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l243_ca8ea9adc4_14 = value_14
                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l242_b6edf2537f_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("contextIsolation")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l244_a1c0e986e2_19 = value_19
                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l242_b6edf2537f_9
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("sandbox")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l245_2dbae27358_24 = value_24
                _roots.scopes[-1].append(local_t2p_l245_2dbae27358_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l242_b6edf2537f_9
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("webSecurity")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l246_0cb76d6b74_29 = value_29
                _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l243_ca8ea9adc4_14
                value_32 = value_31.tag
                value_33 = value_32 != 2
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l243_ca8ea9adc4_14
                    if value_35.tag != 2:
                        raise PortableFault(1, None)
                    value_36 = value_35._read(0)
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l244_a1c0e986e2_19
                    value_39 = value_38.tag
                    value_40 = value_39 != 2
                    value_37 = value_40
                value_41 = value_37
                if not value_37:
                    value_42 = local_t2p_l244_a1c0e986e2_19
                    if value_42.tag != 2:
                        raise PortableFault(1, None)
                    value_43 = value_42._read(0)
                    value_44 = not (value_43)
                    value_41 = value_44
                value_45 = value_41
                if not value_41:
                    value_46 = local_t2p_l245_2dbae27358_24
                    value_47 = value_46.tag
                    value_48 = value_47 != 2
                    value_45 = value_48
                value_49 = value_45
                if not value_45:
                    value_50 = local_t2p_l245_2dbae27358_24
                    if value_50.tag != 2:
                        raise PortableFault(1, None)
                    value_51 = value_50._read(0)
                    value_52 = not (value_51)
                    value_49 = value_52
                value_53 = value_49
                if not value_49:
                    value_54 = local_t2p_l246_0cb76d6b74_29
                    value_55 = value_54.tag
                    value_56 = value_55 != 2
                    value_53 = value_56
                value_57 = value_53
                if not value_53:
                    value_58 = local_t2p_l246_0cb76d6b74_29
                    if value_58.tag != 2:
                        raise PortableFault(1, None)
                    value_59 = value_58._read(0)
                    value_60 = not (value_59)
                    value_57 = value_60
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_61 = _Cell("t2p: original main window preferences require their qualified isolation owner")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        _roots.operands[0].append(value_62)
                        return value_62
                    except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_63)
                local_t2p_l247_8ba40fafca_63 = value_63
                _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l240_b2de68daa3_0.get()
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l247_8ba40fafca_63
                        value_68 = local_t2p_l241_ea025e53d8_1.get()
                        value_69 = Type_t2p_rt_browser_replay_ts_ReplayWindow_69_3857677095(value_67, value_68, False)
                        local_t2p_l248_babe08786a_69 = _roots.bind(_Cell(value_69))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_71 = _roots.keep(local_t2p_l248_babe08786a_69)
                    value_72 = value_71
                value_73 = value_66.capacity
                try:
                    value_66.cells.append(_Cell(value_72))
                    value_74 = len(value_66.cells)
                    value_66.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                    if value_66.capacity != value_73:
                        value_66.owner = object()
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
                value_75 = local_t2p_l247_8ba40fafca_63
                _roots.operands[0].append(value_75)
                return value_75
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7, unit_276a81d31fb4, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bcfa05f7a7 = True
    with state._heap.frame(state, (local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l249_fdaedc4341_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("document")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("path")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l253_976a7ba71d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l253_976a7ba71d_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l253_976a7ba71d_11
                value_14 = value_13.tag
                value_15 = value_14 != 4
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l252_8ef0626be3_3.get()
                    value_18 = local_t2p_l253_976a7ba71d_11
                    if value_18.tag != 4:
                        raise PortableFault(1, None)
                    value_19 = value_18._read(0)
                    value_20 = value_17 != value_19
                    value_16 = value_20
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: original main loadFile differs from the bound renderer document")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_23)
                local_t2p_l254_9eb1c5a67d_23 = value_23
                _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l250_56655f14ae_1.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l254_9eb1c5a67d_23
                value_28 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_27))
                    value_29 = len(value_26.cells)
                    value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                    if value_26.capacity != value_28:
                        value_26.owner = object()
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
                value_30 = local_t2p_l254_9eb1c5a67d_23
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_2fc3b8a5ae = True
    with state._heap.frame(state, (local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_browser_replay_ts_clickHost_6762__e81c0da65c(state)
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l255_f3b5395029_0.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = len(value_6.cells)
                    value_8 = int(value_7) & ((1 << 64) - 1)
                    value_9 = float(value_8)
                    value_10 = value_9 == 1.0
                    value_4 = value_10
                value_11 = value_4
                if value_4:
                    value_12 = local_t2p_l255_f3b5395029_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = 0.0
                    if math.isnan(value_14):
                        value_14 = 0
                    elif math.isinf(value_14):
                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                    else:
                        value_14 = int(value_14)
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    if value_15 < 0 or value_15 >= len(value_13.cells):
                        raise PortableFault(1, None)
                    value_16 = value_13.cells[value_15].get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l256_f6bd75e590_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_19, value_21)
                    value_11 = value_22
                value_23 = value_11
                if value_11:
                    value_24 = local_t2p_l255_f3b5395029_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 0.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                    value_31 = not (value_30)
                    value_23 = value_31
                if value_23:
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
                value_32 = _Cell("t2p: original main window presentation requires the native PCC-GUI owner")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_32)
                _stmt_stack[-1].append(value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d(state, local_t2p_l257_5f50f1db47_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a999919a9d = True
    with state._heap.frame(state, (local_t2p_l257_5f50f1db47_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: original main window destruction requires the native PCC-GUI owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105(state, local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d806c38105 = True
    with state._heap.frame(state, (local_t2p_l258_e93f55970c_0, local_t2p_l259_a965fa378c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l260_14554628c3_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l260_14554628c3_2
                            value_5 = local_t2p_l258_e93f55970c_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l258_e93f55970c_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l260_14554628c3_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l259_a965fa378c_1.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_20, value_22)
                                if value_23:
                                    try:
                                        value_24 = local_t2p_l258_e93f55970c_0.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = local_t2p_l260_14554628c3_2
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
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                                        return value_31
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
                                value_32 = local_t2p_l260_14554628c3_2
                                value_33 = value_32 + 1.0
                                local_t2p_l260_14554628c3_2 = value_33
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
                value_34 = _Cell("t2p: main window handle is not owned by this replay")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_34)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6(state, local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6 = True
    with state._heap.frame(state, (local_t2p_l261_2cf8e99793_0, local_t2p_l262_1a84a42345_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47 = True
    with state._heap.frame(state, (local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l263_8a9df07565_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l265_b22032509d_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = 0.0
                if math.isnan(value_8):
                    value_8 = 0
                elif math.isinf(value_8):
                    value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
                else:
                    value_8 = int(value_8)
                value_9 = int(value_8) & ((1 << 64) - 1)
                if value_9 < 0 or value_9 >= len(value_7.cells):
                    raise PortableFault(1, None)
                value_10 = value_7.cells[value_9].get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_5.capacity
                try:
                    value_5.cells.append(_Cell(value_10))
                    value_12 = len(value_5.cells)
                    value_5.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
                    if value_5.capacity != value_11:
                        value_5.owner = object()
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
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, local_t2p_l270_e75ef8568a_4, local_t2p_l271_bf8de92c10_5, local_t2p_l272_de3e04135b_6):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773, unit_1939b7e81368, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773 = True
    with state._heap.frame(state, (local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, local_t2p_l270_e75ef8568a_4, local_t2p_l271_bf8de92c10_5, local_t2p_l272_de3e04135b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l272_de3e04135b_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l267_652bd99482_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l268_7121389634_2.get()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l273_599ca134c8_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l273_599ca134c8_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_9, value_11, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l274_814c01004e_21 = value_21
                _roots.scopes[-1].append(local_t2p_l274_814c01004e_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("original application operations not linked")
                _stmt_stack[-1].append(value_27)
                value_28 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_d1f6aaf4bb.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsHostObject_21574____bfc507b52f(state, value_26, value_27, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l275_13f950b6f8_31 = value_31
                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = state.global_t2p_rt_browser_replay_ts_installOperatio_8cf7e77015.get()
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l275_13f950b6f8_31
                if value_33 is None:
                    raise PortableFault(1, None)
                value_35 = value_33.invoke(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = state.global_t2p_rt_browser_replay_ts_bindHostService_6a1a807f9a.get()
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l275_13f950b6f8_31
                if value_36 is None:
                    raise PortableFault(1, None)
                value_38 = value_36.invoke(value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l276_55f02fefb6_38 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_40 = local_t2p_l276_55f02fefb6_38
                            value_41 = state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1.get()
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            value_43 = len(value_42.cells)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            value_45 = float(value_44)
                            value_46 = value_40 < value_45
                            value_47 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_47:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l275_13f950b6f8_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1.get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l276_55f02fefb6_38
                                value_53 = value_52
                                if math.isnan(value_53):
                                    value_53 = 0
                                elif math.isinf(value_53):
                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                else:
                                    value_53 = int(value_53)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                if value_54 < 0 or value_54 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_55 = value_51.cells[value_54].get()
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_322023___1f81e0a7c2(state, value_49, value_58)
                                value_60 = not (value_59)
                                if value_60:
                                    with _roots.heap.statement_context:
                                        value_61 = local_t2p_l270_e75ef8568a_4.get()
                                        _stmt_stack[-1].append(value_61)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = state.global_t2p_rt_browser_replay_ts_serviceChannels_fc96c11dd1.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = local_t2p_l276_55f02fefb6_38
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
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                        value_71 = value_62.capacity
                                        try:
                                            value_62.cells.append(_Cell(value_70))
                                            value_72 = len(value_62.cells)
                                            value_62.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                                            if value_62.capacity != value_71:
                                                value_62.owner = object()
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
                                value_73 = local_t2p_l276_55f02fefb6_38
                                value_74 = value_73 + 1.0
                                local_t2p_l276_55f02fefb6_38 = value_74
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
                value_75 = local_t2p_l271_bf8de92c10_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l266_fee92970db_0.get()
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l274_814c01004e_21
                        value_80 = _Cell(value_79)
                        value_81 = local_t2p_l275_13f950b6f8_31
                        value_82 = _Cell(value_81)
                        value_83 = _Vector([value_80, value_82], 2)
                        local_t2p_l277_0aa4415d08_83 = _roots.bind(_Cell(value_83))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = _roots.keep(local_t2p_l277_0aa4415d08_83)
                    value_86 = value_85
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_76, value_78, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(1.0)
                _stmt_stack[-1].append(value_91)
                def value_92():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_92()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_313e025ee6), (state, ))
                value_93 = _roots.keep(value_92())
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_90, value_91, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(1.0)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l269_2fffba3d24_3.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                def value_101(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_102 = capture0.get()
                        value_103 = _Cell(value_102)
                        return value_101(value_103)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_b24a545c47), (state, capture0,))
                value_104 = _roots.keep(value_101(value_100))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_97, value_98, value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_89, value_96, value_107)
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_109)
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985:
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985 = True
    with state._heap.frame(state, (local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l279_6d31a1df08_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l280_ccb2842d97_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l278_ed361bf816_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = 0.0
                if math.isnan(value_11):
                    value_11 = 0
                elif math.isinf(value_11):
                    value_11 = ((1 << 64) - 1) if value_11 > 0 else 0
                else:
                    value_11 = int(value_11)
                value_12 = int(value_11) & ((1 << 64) - 1)
                if value_12 < 0 or value_12 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_13 = value_10.cells[value_12].get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l281_864fd093f5_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainIn_8b93e2d028(state, value_6, value_8, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be(state, local_t2p_l282_eccd916f33_0, local_t2p_l283_a60f7df81f_1, local_t2p_l284_dfa7d30a39_2, local_t2p_l285_2425caa580_3, local_t2p_l286_8dc26dbca8_4, local_t2p_l287_01dde00aec_5, local_t2p_l288_8122bdc4d3_6, local_t2p_l289_4cb4af9464_7, local_t2p_l290_3751000242_8, local_t2p_l291_5809a249c8_9, local_t2p_l292_88a9b18506_10, local_t2p_l293_f687b2b006_11, local_t2p_l294_45012bf809_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be, unit_3d0c4d3b503e, unit_41a0f735a912, unit_51fda80c043a, unit_59bd8e19b0fc, unit_ac73ed8aef22, unit_de618a50001c, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_fc1a09d6be = True
    with state._heap.frame(state, (local_t2p_l282_eccd916f33_0, local_t2p_l283_a60f7df81f_1, local_t2p_l284_dfa7d30a39_2, local_t2p_l285_2425caa580_3, local_t2p_l286_8dc26dbca8_4, local_t2p_l287_01dde00aec_5, local_t2p_l288_8122bdc4d3_6, local_t2p_l289_4cb4af9464_7, local_t2p_l290_3751000242_8, local_t2p_l291_5809a249c8_9, local_t2p_l292_88a9b18506_10, local_t2p_l293_f687b2b006_11, local_t2p_l294_45012bf809_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l293_f687b2b006_11.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l295_2000fa4f39_16 = value_16
                _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l296_e9b6d1fa5b_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l296_e9b6d1fa5b_18)
                    value_21 = value_20
                local_t2p_l297_2848b409cc_21 = value_21
                _roots.scopes[-1].append(local_t2p_l297_2848b409cc_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l288_8122bdc4d3_6.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l295_2000fa4f39_16
                value_26 = value_24.capacity
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = len(value_24.cells)
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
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
                value_28 = local_t2p_l295_2000fa4f39_16
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l283_a60f7df81f_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l298_485020c907_32 = value_32
                _roots.scopes[-1].append(local_t2p_l298_485020c907_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l295_2000fa4f39_16
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l284_dfa7d30a39_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l299_75376850f1_38 = value_38
                _roots.scopes[-1].append(local_t2p_l299_75376850f1_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l295_2000fa4f39_16
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[5].get() if value_41._addressed & (1 << 5) else value_41._fields[5])
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l285_2425caa580_3.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l286_8dc26dbca8_4.get()
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l287_01dde00aec_5.get()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l292_88a9b18506_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l297_2848b409cc_21
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l298_485020c907_32
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l299_75376850f1_38
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture6.get()
                        value_74 = _storage._copy_e18b50ad06c684(value_73, True)
                        value_75 = _Cell(value_74)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_72, value_75)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_df0a139773), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_76 = _roots.keep(value_59(value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                if value_44 is None:
                    raise PortableFault(1, None)
                value_77 = value_44.invoke(value_76)
                _stmt_stack[-1].append(value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l292_88a9b18506_10.get()
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = len(value_80.cells)
                value_82 = int(value_81) & ((1 << 64) - 1)
                value_83 = float(value_82)
                value_84 = value_83 > 0.0
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l292_88a9b18506_10.get()
                        _stmt_stack[-1].append(value_85)
                        if value_85 is None:
                            raise PortableFault(1, None)
                        value_86 = value_85.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = 0.0
                        if math.isnan(value_87):
                            value_87 = 0
                        elif math.isinf(value_87):
                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                        else:
                            value_87 = int(value_87)
                        value_88 = int(value_87) & ((1 << 64) - 1)
                        if value_88 < 0 or value_88 >= len(value_86.cells):
                            raise PortableFault(1, None)
                        value_89 = value_86.cells[value_88].get()
                        _stmt_stack[-1].append(value_89)
                        raise _Thrown("_exception_e18b50ad06c684", value_89, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l295_2000fa4f39_16
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _stmt_stack[-1].append(value_91)
                value_92 = (value_91._fields[8].get() if value_91._addressed & (1 << 8) else value_91._fields[8])
                _stmt_stack[-1].append(value_92)
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = len(value_93.cells)
                value_95 = int(value_94) & ((1 << 64) - 1)
                value_96 = float(value_95)
                value_97 = value_96 != 1.0
                value_98 = value_97
                if not value_97:
                    value_99 = local_t2p_l290_3751000242_8.get()
                    _stmt_stack[-1].append(value_99)
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99.get()
                    _stmt_stack[-1].append(value_100)
                    value_101 = len(value_100.cells)
                    value_102 = int(value_101) & ((1 << 64) - 1)
                    value_103 = float(value_102)
                    value_104 = value_103 != 1.0
                    value_98 = value_104
                value_105 = value_98
                if not value_98:
                    value_106 = local_t2p_l291_5809a249c8_9.get()
                    _stmt_stack[-1].append(value_106)
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106.get()
                    _stmt_stack[-1].append(value_107)
                    value_108 = len(value_107.cells)
                    value_109 = int(value_108) & ((1 << 64) - 1)
                    value_110 = float(value_109)
                    value_111 = value_110 != 1.0
                    value_105 = value_111
                value_112 = value_105
                if not value_105:
                    value_113 = local_t2p_l295_2000fa4f39_16
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113.get()
                    _stmt_stack[-1].append(value_114)
                    value_115 = (value_114._fields[6].get() if value_114._addressed & (1 << 6) else value_114._fields[6])
                    _stmt_stack[-1].append(value_115)
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115.get()
                    _stmt_stack[-1].append(value_116)
                    value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                    _stmt_stack[-1].append(value_117)
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117.get()
                    _stmt_stack[-1].append(value_118)
                    value_119 = len(value_118.cells)
                    value_120 = int(value_119) & ((1 << 64) - 1)
                    value_121 = float(value_120)
                    value_122 = value_121 == 0.0
                    value_112 = value_122
                if value_112:
                    _stmt_stack.append([])
                    try:
                        value_123 = _Cell("t2p: original main did not register its window and IPC handlers")
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_123)
                        _stmt_stack[-1].append(value_124)
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l300_5837fcac6d_124 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_126 = local_t2p_l300_5837fcac6d_124
                            value_127 = local_t2p_l297_2848b409cc_21
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127.get()
                            value_129 = len(value_128.cells)
                            value_130 = int(value_129) & ((1 << 64) - 1)
                            value_131 = float(value_130)
                            value_132 = value_126 < value_131
                            value_133 = value_132
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_133:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_134 = local_t2p_l295_2000fa4f39_16
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = (value_135._fields[6].get() if value_135._addressed & (1 << 6) else value_135._fields[6])
                                _stmt_stack[-1].append(value_136)
                                if value_136 is None:
                                    raise PortableFault(1, None)
                                value_137 = value_136.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell("removeHandler")
                                _stmt_stack[-1].append(value_140)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_141 = local_t2p_l297_2848b409cc_21
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = local_t2p_l300_5837fcac6d_124
                                        value_144 = value_143
                                        if math.isnan(value_144):
                                            value_144 = 0
                                        elif math.isinf(value_144):
                                            value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                                        else:
                                            value_144 = int(value_144)
                                        value_145 = int(value_144) & ((1 << 64) - 1)
                                        if value_145 < 0 or value_145 >= len(value_142.cells):
                                            raise PortableFault(1, None)
                                        value_146 = value_142.cells[value_145].get()
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _roots.keep(_Vector([value_149], 1))
                                        local_t2p_l301_ffbfeb1fe0_150 = _roots.bind(_Cell(value_150))
                                    value_152 = _roots.keep(local_t2p_l301_ffbfeb1fe0_150)
                                    value_153 = value_152
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCallMethod_91118____f2ca68e3d7(state, value_139, value_140, value_154)
                                _stmt_stack[-1].append(value_155)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_156 = local_t2p_l300_5837fcac6d_124
                                value_157 = value_156 + 1.0
                                local_t2p_l300_5837fcac6d_124 = value_157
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
                value_158 = local_t2p_l295_2000fa4f39_16
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158.get()
                value_160 = (value_159._fields[8].get() if value_159._addressed & (1 << 8) else value_159._fields[8])
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160.get()
                value_162 = 0.0
                if math.isnan(value_162):
                    value_162 = 0
                elif math.isinf(value_162):
                    value_162 = ((1 << 64) - 1) if value_162 > 0 else 0
                else:
                    value_162 = int(value_162)
                value_163 = int(value_162) & ((1 << 64) - 1)
                if value_163 < 0 or value_163 >= len(value_161.cells):
                    raise PortableFault(1, None)
                value_164 = value_161.cells[value_163].get()
                local_t2p_l302_10e8864d93_164 = value_164
                _roots.scopes[-1].append(local_t2p_l302_10e8864d93_164)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = local_t2p_l290_3751000242_8.get()
                _stmt_stack[-1].append(value_166)
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = 0.0
                if math.isnan(value_168):
                    value_168 = 0
                elif math.isinf(value_168):
                    value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
                else:
                    value_168 = int(value_168)
                value_169 = int(value_168) & ((1 << 64) - 1)
                if value_169 < 0 or value_169 >= len(value_167.cells):
                    raise PortableFault(1, None)
                value_170 = value_167.cells[value_169].get()
                _stmt_stack[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("webPreferences")
                _stmt_stack[-1].append(value_174)
                value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("additionalArguments")
                _stmt_stack[-1].append(value_177)
                value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_176, value_177)
                _stmt_stack[-1].append(value_178)
                local_t2p_l303_3e82642130_178 = value_178
                _roots.scopes[-1].append(local_t2p_l303_3e82642130_178)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = _Vector([], 0)
                        local_t2p_l304_f7bf752b09_180 = _roots.bind(_Cell(value_180))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = _roots.keep(local_t2p_l304_f7bf752b09_180)
                    value_183 = value_182
                local_t2p_l305_b60955803d_183 = value_183
                _roots.scopes[-1].append(local_t2p_l305_b60955803d_183)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l306_e215249c92_184 = 0.0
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
                            value_186 = local_t2p_l306_e215249c92_184
                            value_187 = local_t2p_l303_3e82642130_178
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_188)
                            value_190 = value_186 < value_189
                            value_191 = value_190
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_191:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_192 = local_t2p_l303_3e82642130_178
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = local_t2p_l306_e215249c92_184
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_193, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    local_t2p_l307_165bfd6498_196 = value_196
                                    _roots.scopes[-1].append(local_t2p_l307_165bfd6498_196)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_198 = local_t2p_l307_165bfd6498_196
                                    value_199 = value_198.tag
                                    value_200 = value_199 != 4
                                    if value_200:
                                        def value_201():
                                            nonlocal local_t2p_l306_e215249c92_184
                                            with _roots.heap.statement_context:
                                                value_202 = _Cell("t2p: original preload argument is not a string")
                                                _stmt_stack[-1].append(value_202)
                                                value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_202)
                                                _stmt_stack[-1].append(value_203)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_201()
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
                                    value_204 = local_t2p_l305_b60955803d_183
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l307_165bfd6498_196
                                    if value_206.tag != 4:
                                        raise PortableFault(1, None)
                                    value_207 = value_206._read(0)
                                    value_208 = value_205.capacity
                                    try:
                                        value_205.cells.append(_Cell(value_207))
                                        value_209 = len(value_205.cells)
                                        value_205.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                                        if value_205.capacity != value_208:
                                            value_205.owner = object()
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
                                value_210 = local_t2p_l306_e215249c92_184
                                value_211 = value_210 + 1.0
                                local_t2p_l306_e215249c92_184 = value_211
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
                value_212 = local_t2p_l294_45012bf809_12.get()
                _stmt_stack[-1].append(value_212)
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212.get()
                _stmt_stack[-1].append(value_213)
                value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                _stmt_stack[-1].append(value_214)
                if value_214 is None:
                    raise PortableFault(1, None)
                value_215 = value_214.get()
                _stmt_stack[-1].append(value_215)
                value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = local_t2p_l305_b60955803d_183
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                with _roots.heap.scope_context:
                    try:
                        value_220 = local_t2p_l294_45012bf809_12.get()
                        if value_220 is None:
                            raise PortableFault(1, None)
                        value_221 = value_220.get()
                        value_222 = (value_221._fields[3].get() if value_221._addressed & (1 << 3) else value_221._fields[3])
                        if value_222 is None:
                            raise PortableFault(1, None)
                        value_223 = value_222.get()
                        value_224 = (value_223._fields[6].get() if value_223._addressed & (1 << 6) else value_223._fields[6])
                        value_225 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_224)
                        local_t2p_l308_3e54626ab3_225 = _roots.bind(_Cell(value_225))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_227 = _roots.keep(local_t2p_l308_3e54626ab3_225)
                    value_228 = value_227
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l289_4cb4af9464_7.get()
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = local_t2p_l295_2000fa4f39_16
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = local_t2p_l302_10e8864d93_164
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                def value_236(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_237 = capture0.get()
                        value_238 = _Cell(value_237)
                        value_239 = capture1.get()
                        value_240 = _Cell(value_239)
                        value_241 = capture2.get()
                        value_242 = _Cell(value_241)
                        return value_236(value_238, value_240, value_242)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83e4fe3985), (state, capture0, capture1, capture2,))
                value_243 = _roots.keep(value_236(value_231, value_233, value_235))
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_217, value_219, value_229, value_244)
                _stmt_stack[-1].append(value_245)
                local_t2p_l309_1a90556cb8_245 = value_245
                _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_245)
            except (_Return, _Thrown) as _stmt_error:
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
                value_247 = local_t2p_l289_4cb4af9464_7.get()
                _stmt_stack[-1].append(value_247)
                if value_247 is None:
                    raise PortableFault(1, None)
                value_248 = value_247.get()
                _stmt_stack[-1].append(value_248)
                value_249 = local_t2p_l309_1a90556cb8_245
                value_250 = value_248.capacity
                try:
                    value_248.cells.append(_Cell(value_249))
                    value_251 = len(value_248.cells)
                    value_248.capacity = value_250 if value_251 <= value_250 else max(value_251, max(1, value_250 * 2))
                    if value_248.capacity != value_250:
                        value_248.owner = object()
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
                value_252 = local_t2p_l295_2000fa4f39_16
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l302_10e8864d93_164
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = local_t2p_l309_1a90556cb8_245
                if value_256 is None:
                    raise PortableFault(1, None)
                value_257 = value_256.get()
                _stmt_stack[-1].append(value_257)
                value_258 = (value_257._fields[3].get() if value_257._addressed & (1 << 3) else value_257._fields[3])
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, value_253, value_255, value_259)
            except (_Return, _Thrown) as _stmt_error:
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
                value_261 = local_t2p_l309_1a90556cb8_245
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = local_t2p_l282_eccd916f33_0.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_262, value_264)
            except (_Return, _Thrown) as _stmt_error:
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
                value_266 = _roots.keep("t2p-browser-replay: original main IPC handlers installed")
                value_267 = local_t2p_l295_2000fa4f39_16
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267.get()
                _stmt_stack[-1].append(value_268)
                value_269 = (value_268._fields[6].get() if value_268._addressed & (1 << 6) else value_268._fields[6])
                _stmt_stack[-1].append(value_269)
                if value_269 is None:
                    raise PortableFault(1, None)
                value_270 = value_269.get()
                _stmt_stack[-1].append(value_270)
                value_271 = (value_270._fields[2].get() if value_270._addressed & (1 << 2) else value_270._fields[2])
                _stmt_stack[-1].append(value_271)
                if value_271 is None:
                    raise PortableFault(1, None)
                value_272 = value_271.get()
                _stmt_stack[-1].append(value_272)
                value_273 = len(value_272.cells)
                value_274 = int(value_273) & ((1 << 64) - 1)
                value_275 = float(value_274)
                value_276 = _roots.keep(_t2p_float_text(value_275, 64, "Decimal"))
                sys.stdout.write(" ".join([value_266, value_276]) + "\n")
            except (_Return, _Thrown) as _stmt_error:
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
                value_277 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_277]) + "\n")
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac(state, local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c790a5ee1f15, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_94c4498bac = True
    with state._heap.frame(state, (local_t2p_l310_3975a271aa_0, local_t2p_l311_53ad2dc0e0_1, local_t2p_l312_ab6f8b126c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l310_3975a271aa_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 > 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l310_3975a271aa_0.get()
                                _stmt_stack[-1].append(value_10)
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = 0.0
                                if math.isnan(value_12):
                                    value_12 = 0
                                elif math.isinf(value_12):
                                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                                else:
                                    value_12 = int(value_12)
                                value_13 = int(value_12) & ((1 << 64) - 1)
                                if value_13 < 0 or value_13 >= len(value_11.cells):
                                    raise PortableFault(1, None)
                                value_14 = value_11.cells[value_13].get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, value_17)
                                value_19 = value_18
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_19:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_21 = local_t2p_l311_53ad2dc0e0_1.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = len(value_22.cells)
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = float(value_24)
                        value_26 = value_25 > 0.0
                        value_27 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l311_53ad2dc0e0_1.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l311_53ad2dc0e0_1.get()
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                value_32 = len(value_31.cells)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                value_34 = float(value_33)
                                value_35 = value_34 - 1.0
                                value_36 = value_35
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_29.cells[value_37].get()
                                local_t2p_l313_f74b5ddcdd_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_38)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l311_53ad2dc0e0_1.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = len(value_41.cells)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                value_44 = value_43 > 0
                                if value_44:
                                    _stmt_stack.append([])
                                    try:
                                        value_45 = local_t2p_l311_53ad2dc0e0_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l311_53ad2dc0e0_1.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = len(value_47.cells)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = value_49 - 1
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_45.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_51 < 0 or value_51 > len(value_52.cells):
                                            raise PortableFault(1, None)
                                        for value_53 in value_52.cells[value_51:]:
                                            value_53.clear()
                                        del value_52.cells[value_51:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_54 = local_t2p_l313_f74b5ddcdd_38
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = _Vector([], 0)
                                        local_t2p_l314_1c638b37ab_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_62 = _roots.keep(local_t2p_l314_1c638b37ab_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_57, value_59, value_64)
                                _stmt_stack[-1].append(value_65)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l312_ab6f8b126c_2.get()
                _stmt_stack[-1].append(value_67)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = len(value_68.cells)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = float(value_70)
                value_72 = value_71 > 0.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l312_ab6f8b126c_2.get()
                        _stmt_stack[-1].append(value_73)
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = 0.0
                        if math.isnan(value_75):
                            value_75 = 0
                        elif math.isinf(value_75):
                            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                        else:
                            value_75 = int(value_75)
                        value_76 = int(value_75) & ((1 << 64) - 1)
                        if value_76 < 0 or value_76 >= len(value_74.cells):
                            raise PortableFault(1, None)
                        value_77 = value_74.cells[value_76].get()
                        _stmt_stack[-1].append(value_77)
                        raise _Thrown("_exception_e18b50ad06c684", value_77, True)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_70d35c3ab4(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_70d35c3ab4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_8c13f1e07e(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_8c13f1e07e"
    with state._heap.frame(state, (local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l316_152145f1e3_1.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = (value_6._fields[15].get() if value_6._addressed & (1 << 15) else value_6._fields[15])
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_4 = value_8
                except PortableFault as value_9:
                    value_3 = value_9
                    value_4 = None
                def value_10():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_70d35c3ab4(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_70d35c3ab4, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_70d35c3ab4), (state, ))
                value_11 = _roots.keep(value_10())
                if value_3 is not None:
                    raise value_3
                value_4._cell(0).value = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l315_124c45f2b1_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e8825dccac(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e8825dccac"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_880832adcf(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_880832adcf"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6b87fe69d4(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, local_t2p_l321_fbd27d887b_4, local_t2p_l322_de35ee4485_5):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6b87fe69d4"
    with state._heap.frame(state, (local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, local_t2p_l321_fbd27d887b_4, local_t2p_l322_de35ee4485_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l317_421895d534_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l318_9016ab678c_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l319_55f9447d0a_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l320_011cf9de93_3.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l321_fbd27d887b_4.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l322_de35ee4485_5.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_a2c54e524d(state, value_10, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3, local_t2p_l327_e6eb69a503_4, local_t2p_l328_670452ffce_5, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662, unit_79b938eedb28, unit_a5780ddeb5b5, unit_ac73ed8aef22, unit_afafec92a2a5, unit_b534c5afe96c, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662:
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source import browser_css_document_442e0bce56 as unit_a5780ddeb5b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_efb3997662 = True
    with state._heap.frame(state, (local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, local_t2p_l325_70cef00322_2, local_t2p_l326_c078a6d1d4_3, local_t2p_l327_e6eb69a503_4, local_t2p_l328_670452ffce_5, local_t2p_l329_66e44cccec_6, local_t2p_l330_a7a556d2e6_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l327_e6eb69a503_4.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 > 1.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: a document requires one ordered stylesheet catalog")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l327_e6eb69a503_4.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 == 1.0
                if value_22:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l325_70cef00322_2.get()
                                    value_24 = local_t2p_l328_670452ffce_5.get()
                                    value_25 = -(1.0)
                                    value_26 = -(1.0)
                                    value_27 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_23, value_24, value_25, value_26)
                                    local_t2p_l331_04a0b96ad3_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l331_04a0b96ad3_27)
                                value_30 = value_29
                            local_t2p_l332_2e8e5cea2c_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_30)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_32 = local_t2p_l330_a7a556d2e6_7.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = (value_33._fields[12].get() if value_33._addressed & (1 << 12) else value_33._fields[12])
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l330_a7a556d2e6_7.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l323_ed570822ba_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l327_e6eb69a503_4.get()
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = 0.0
                            if math.isnan(value_44):
                                value_44 = 0
                            elif math.isinf(value_44):
                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                            else:
                                value_44 = int(value_44)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            if value_45 < 0 or value_45 >= len(value_43.cells):
                                raise PortableFault(1, None)
                            value_46 = value_43.cells[value_45].get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l332_2e8e5cea2c_30
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a5780ddeb5b5.fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, value_39, value_41, value_47, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = value_35.capacity
                            try:
                                value_35.cells.append(_Cell(value_50))
                                value_52 = len(value_35.cells)
                                value_35.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                if value_35.capacity != value_51:
                                    value_35.owner = object()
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
                value_53 = local_t2p_l330_a7a556d2e6_7.get()
                _stmt_stack[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = (value_54._fields[13].get() if value_54._addressed & (1 << 13) else value_54._fields[13])
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = _Cell("PCC_DOCUMENT_RX")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l333_c4a0bbdee7_59 = value_59
                _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = _Cell("PCC_DOCUMENT_TX")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l334_b526001ead_62 = value_62
                _roots.scopes[-1].append(local_t2p_l334_b526001ead_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l333_c4a0bbdee7_59
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                value_67 = local_t2p_l334_b526001ead_62
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                value_70 = value_66 != value_69
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("t2p: incomplete desktop session channel")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_71)
                        _stmt_stack[-1].append(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l333_c4a0bbdee7_59
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l330_a7a556d2e6_7.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l333_c4a0bbdee7_59
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l334_b526001ead_62
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        def value_82(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6b87fe69d4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_83 = capture0.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture1.get()
                                value_86 = _Cell(value_85)
                                return value_82(value_84, value_86)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6b87fe69d4, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_6b87fe69d4), (state, capture0, capture1,))
                        value_87 = _roots.keep(value_82(value_79, value_81))
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAttac_7985584879(state, value_77, value_88)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l329_66e44cccec_6.get()
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l330_a7a556d2e6_7.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l324_b4cf9a5979_1.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserScrip_9e14f45c82(state, value_92, value_94)
                _stmt_stack[-1].append(value_95)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_90.value = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l326_c078a6d1d4_3.get()
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l330_a7a556d2e6_7.get()
                _stmt_stack[-1].append(value_97)
                if value_96 is None:
                    raise PortableFault(1, None)
                value_98 = value_96.invoke(value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822(state, local_t2p_l335_a902c26e78_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9055790822 = True
    with state._heap.frame(state, (local_t2p_l335_a902c26e78_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l335_a902c26e78_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_3)
                value_5 = "t2p: browser callback: " + value_4
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_06cd476b96(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_06cd476b96"
    with state._heap.frame(state, (local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l336_38fbb941ca_0.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _roots.keep("t2p-browser-error:")
                        value_6 = local_t2p_l337_e2a8cb9c5b_1.get()
                        value_7 = _roots.keep(value_6)
                        value_8 = local_t2p_l338_73e917c1d2_2.get()
                        value_9 = _roots.keep(value_8)
                        sys.stdout.write(" ".join([value_5, value_7, value_9]) + "\n")
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4be34921a7(state, local_t2p_l339_697156627f_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4be34921a7"
    with state._heap.frame(state, (local_t2p_l339_697156627f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ca093a86ae(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3, local_t2p_l344_14dfc5db96_4, local_t2p_l345_3f7dd99a61_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ca093a86ae"
    with state._heap.frame(state, (local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3, local_t2p_l344_14dfc5db96_4, local_t2p_l345_3f7dd99a61_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l340_8671252379_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l342_b343c6b969_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l342_b343c6b969_2.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = value_11 + 1.0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_9.value = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l343_a5205c3b57_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l341_e05c5baa67_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                if value_13 is None:
                    raise PortableFault(1, None)
                value_13.value = value_16
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l344_14dfc5db96_4.get()
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l346_6915abd1f2_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l346_6915abd1f2_18)
                    value_21 = value_20
                if value_17 is None:
                    raise PortableFault(1, None)
                value_17.value = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l345_3f7dd99a61_5.get()
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l347_8684e3be51_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l347_8684e3be51_23)
                    value_26 = value_25
                if value_22 is None:
                    raise PortableFault(1, None)
                value_22.value = value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3, local_t2p_l352_a99d0414e6_4, local_t2p_l353_e7ab0aad91_5, local_t2p_l354_3cc7795cc5_6, local_t2p_l355_f589554cb5_7, local_t2p_l356_bd67c8ae33_8):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922, unit_42b3f9be1e8e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922:
        from pcc_web.runtime.units.runtime_source import browser_style_8e3493ecee as unit_42b3f9be1e8e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_79ee82c922 = True
    with state._heap.frame(state, (local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3, local_t2p_l352_a99d0414e6_4, local_t2p_l353_e7ab0aad91_5, local_t2p_l354_3cc7795cc5_6, local_t2p_l355_f589554cb5_7, local_t2p_l356_bd67c8ae33_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l356_bd67c8ae33_8.get()
                value_11 = value_10 < 0.0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l356_bd67c8ae33_8.get()
                    value_14 = local_t2p_l350_8dda48208b_2.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_13 >= value_20
                    value_12 = value_21
                value_22 = value_12
                if not value_12:
                    value_23 = local_t2p_l348_5ae7dcd2e8_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[13].get() if value_24._addressed & (1 << 13) else value_24._fields[13])
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                    value_22 = value_27
                if value_22:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l357_942e417ea2_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l357_942e417ea2_28)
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
                value_32 = local_t2p_l352_a99d0414e6_4.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = local_t2p_l350_8dda48208b_2.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                value_37 = value_33 != value_36
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l355_f589554cb5_7.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.invoke()
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l358_0a0b7adb78_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_41 = local_t2p_l358_0a0b7adb78_39
                            value_42 = local_t2p_l353_e7ab0aad91_5.get()
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = len(value_44.cells)
                            value_46 = int(value_45) & ((1 << 64) - 1)
                            value_47 = float(value_46)
                            value_48 = value_41 < value_47
                            value_49 = value_48
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_49:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_50 = local_t2p_l353_e7ab0aad91_5.get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l358_0a0b7adb78_39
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
                                value_57 = local_t2p_l356_bd67c8ae33_8.get()
                                value_58 = value_56 == value_57
                                if value_58:
                                    with _roots.heap.statement_context:
                                        def value_59():
                                            nonlocal local_t2p_l358_0a0b7adb78_39
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_60 = local_t2p_l354_3cc7795cc5_6.get()
                                                    if value_60 is None:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60.get()
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l358_0a0b7adb78_39
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _Cell(value_66)
                                                    value_68 = _Vector([value_67], 1)
                                                    local_t2p_l359_4d42653e51_68 = _roots.bind(_Cell(value_68))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_70 = _roots.keep(local_t2p_l359_4d42653e51_68)
                                                value_71 = value_70
                                            return value_71
                                        value_72 = _roots.keep(value_59())
                                        _roots.operands[0].append(value_72)
                                        return value_72
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_73 = local_t2p_l358_0a0b7adb78_39
                                value_74 = value_73 + 1.0
                                local_t2p_l358_0a0b7adb78_39 = value_74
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
                value_75 = local_t2p_l349_5e2d6d5316_1.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l351_b2d5fd1391_3.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                value_78 = local_t2p_l356_bd67c8ae33_8.get()
                if value_75 is None:
                    raise PortableFault(1, None)
                value_79 = value_75.invoke(value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l360_0fb3d2e78f_79 = value_79
                _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_79)
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l360_0fb3d2e78f_79
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = len(value_82.cells)
                value_84 = int(value_83) & ((1 << 64) - 1)
                value_85 = float(value_84)
                value_86 = value_85 != 64.0
                value_87 = value_86
                if not value_86:
                    value_88 = local_t2p_l360_0fb3d2e78f_79
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell(0.0)
                    _stmt_stack[-1].append(value_90)
                    value_91 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_89, value_90)
                    value_92 = local_t2p_l351_b2d5fd1391_3.get()
                    _stmt_stack[-1].append(value_92)
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    value_94 = value_91 != value_93
                    value_87 = value_94
                value_95 = value_87
                if not value_87:
                    value_96 = local_t2p_l360_0fb3d2e78f_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(4.0)
                    _stmt_stack[-1].append(value_98)
                    value_99 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_97, value_98)
                    value_100 = local_t2p_l356_bd67c8ae33_8.get()
                    value_101 = value_99 != value_100
                    value_95 = value_101
                if value_95:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("t2p: invalid native document box reply")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_102)
                        _stmt_stack[-1].append(value_103)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_104 = _Vector([], 0)
                                local_t2p_l361_5f6d7b4964_104 = _roots.bind(_Cell(value_104))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_106 = _roots.keep(local_t2p_l361_5f6d7b4964_104)
                            value_107 = value_106
                        _roots.operands[0].append(value_107)
                        return value_107
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_108 = _Vector([], 0)
                        local_t2p_l362_879b73cb89_108 = _roots.bind(_Cell(value_108))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l362_879b73cb89_108)
                    value_111 = value_110
                local_t2p_l363_609a962c3d_111 = value_111
                _roots.scopes[-1].append(local_t2p_l363_609a962c3d_111)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l364_986e6144f4_112 = 8.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_114 = local_t2p_l364_986e6144f4_112
                            value_115 = value_114 < 64.0
                            value_116 = value_115
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_116:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l360_0fb3d2e78f_79
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l364_986e6144f4_112
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = fn_t2p_rt_browser_replay_ts_word_3156____8b736ca011(state, value_118, value_120)
                                local_t2p_l365_dc11485d25_121 = value_121
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_123 = local_t2p_l365_dc11485d25_121
                                value_124 = value_123 >= 2147483648.0
                                if value_124:
                                    value_126 = local_t2p_l365_dc11485d25_121
                                    value_127 = value_126 - 4294967296.0
                                    value_125 = value_127
                                else:
                                    value_128 = local_t2p_l365_dc11485d25_121
                                    value_125 = value_128
                                if 64.0 == 0.0:
                                    value_129 = float('nan') if value_125 == 0.0 or math.isnan(value_125) else math.copysign(float('inf'), value_125 * math.copysign(1.0, 64.0))
                                else:
                                    value_129 = value_125 / 64.0
                                local_t2p_l366_a68c10f84e_129 = value_129
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_131 = local_t2p_l364_986e6144f4_112
                                value_132 = value_131 >= 16.0
                                value_133 = value_132
                                if value_132:
                                    value_134 = local_t2p_l366_a68c10f84e_129
                                    value_135 = value_134 < 0.0
                                    value_133 = value_135
                                if value_133:
                                    with _roots.heap.statement_context:
                                        value_136 = _Cell("t2p: negative native box dimension")
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_136)
                                        _stmt_stack[-1].append(value_137)
                                    with _roots.heap.statement_context:
                                        def value_138():
                                            nonlocal local_t2p_l364_986e6144f4_112, local_t2p_l365_dc11485d25_121, local_t2p_l366_a68c10f84e_129
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_139 = _Vector([], 0)
                                                    local_t2p_l367_14d9630820_139 = _roots.bind(_Cell(value_139))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_141 = _roots.keep(local_t2p_l367_14d9630820_139)
                                                value_142 = value_141
                                            return value_142
                                        value_143 = _roots.keep(value_138())
                                        _roots.operands[0].append(value_143)
                                        return value_143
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
                                value_144 = local_t2p_l363_609a962c3d_111
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l366_a68c10f84e_129
                                value_147 = value_145.capacity
                                try:
                                    value_145.cells.append(_Cell(value_146))
                                    value_148 = len(value_145.cells)
                                    value_145.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                                    if value_145.capacity != value_147:
                                        value_145.owner = object()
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
                                value_149 = local_t2p_l364_986e6144f4_112
                                value_150 = value_149 + 4.0
                                local_t2p_l364_986e6144f4_112 = value_150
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
                value_151 = local_t2p_l363_609a962c3d_111
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = 13.0
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                if value_154 < 0 or value_154 >= len(value_152.cells):
                    raise PortableFault(1, None)
                value_155 = value_152.cells[value_154].get()
                value_156 = value_155 <= 0.0
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("t2p: native document requires a positive pixel scale")
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_157)
                        _stmt_stack[-1].append(value_158)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_159 = _Vector([], 0)
                                local_t2p_l368_362cc58a57_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l368_362cc58a57_159)
                            value_162 = value_161
                        _roots.operands[0].append(value_162)
                        return value_162
                    except (_Return, _Thrown) as _stmt_error:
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
                value_163 = local_t2p_l363_609a962c3d_111
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                value_165 = 8.0
                if math.isnan(value_165):
                    value_165 = 0
                elif math.isinf(value_165):
                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                else:
                    value_165 = int(value_165)
                value_166 = int(value_165) & ((1 << 64) - 1)
                if value_166 < 0 or value_166 >= len(value_164.cells):
                    raise PortableFault(1, None)
                value_167 = value_164.cells[value_166].get()
                value_168 = local_t2p_l363_609a962c3d_111
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                value_170 = 13.0
                if math.isnan(value_170):
                    value_170 = 0
                elif math.isinf(value_170):
                    value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
                else:
                    value_170 = int(value_170)
                value_171 = int(value_170) & ((1 << 64) - 1)
                if value_171 < 0 or value_171 >= len(value_169.cells):
                    raise PortableFault(1, None)
                value_172 = value_169.cells[value_171].get()
                value_173 = value_167 * value_172
                value_174 = value_173 + 0.5
                local_t2p_l369_94f30f14f9_174 = value_174
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_176 = local_t2p_l363_609a962c3d_111
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                value_178 = 9.0
                if math.isnan(value_178):
                    value_178 = 0
                elif math.isinf(value_178):
                    value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                else:
                    value_178 = int(value_178)
                value_179 = int(value_178) & ((1 << 64) - 1)
                if value_179 < 0 or value_179 >= len(value_177.cells):
                    raise PortableFault(1, None)
                value_180 = value_177.cells[value_179].get()
                value_181 = local_t2p_l363_609a962c3d_111
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181.get()
                value_183 = 13.0
                if math.isnan(value_183):
                    value_183 = 0
                elif math.isinf(value_183):
                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                else:
                    value_183 = int(value_183)
                value_184 = int(value_183) & ((1 << 64) - 1)
                if value_184 < 0 or value_184 >= len(value_182.cells):
                    raise PortableFault(1, None)
                value_185 = value_182.cells[value_184].get()
                value_186 = value_180 * value_185
                value_187 = value_186 + 0.5
                local_t2p_l370_2b87c65c33_187 = value_187
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_189 = local_t2p_l363_609a962c3d_111
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        value_191 = 0.0
                        if math.isnan(value_191):
                            value_191 = 0
                        elif math.isinf(value_191):
                            value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                        else:
                            value_191 = int(value_191)
                        value_192 = int(value_191) & ((1 << 64) - 1)
                        if value_192 < 0 or value_192 >= len(value_190.cells):
                            raise PortableFault(1, None)
                        value_193 = value_190.cells[value_192].get()
                        value_194 = local_t2p_l363_609a962c3d_111
                        if value_194 is None:
                            raise PortableFault(1, None)
                        value_195 = value_194.get()
                        value_196 = 1.0
                        if math.isnan(value_196):
                            value_196 = 0
                        elif math.isinf(value_196):
                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                        else:
                            value_196 = int(value_196)
                        value_197 = int(value_196) & ((1 << 64) - 1)
                        if value_197 < 0 or value_197 >= len(value_195.cells):
                            raise PortableFault(1, None)
                        value_198 = value_195.cells[value_197].get()
                        value_199 = local_t2p_l363_609a962c3d_111
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199.get()
                        value_201 = 2.0
                        if math.isnan(value_201):
                            value_201 = 0
                        elif math.isinf(value_201):
                            value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                        else:
                            value_201 = int(value_201)
                        value_202 = int(value_201) & ((1 << 64) - 1)
                        if value_202 < 0 or value_202 >= len(value_200.cells):
                            raise PortableFault(1, None)
                        value_203 = value_200.cells[value_202].get()
                        value_204 = local_t2p_l363_609a962c3d_111
                        if value_204 is None:
                            raise PortableFault(1, None)
                        value_205 = value_204.get()
                        value_206 = 3.0
                        if math.isnan(value_206):
                            value_206 = 0
                        elif math.isinf(value_206):
                            value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                        else:
                            value_206 = int(value_206)
                        value_207 = int(value_206) & ((1 << 64) - 1)
                        if value_207 < 0 or value_207 >= len(value_205.cells):
                            raise PortableFault(1, None)
                        value_208 = value_205.cells[value_207].get()
                        value_209 = local_t2p_l363_609a962c3d_111
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209.get()
                        value_211 = 4.0
                        if math.isnan(value_211):
                            value_211 = 0
                        elif math.isinf(value_211):
                            value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                        else:
                            value_211 = int(value_211)
                        value_212 = int(value_211) & ((1 << 64) - 1)
                        if value_212 < 0 or value_212 >= len(value_210.cells):
                            raise PortableFault(1, None)
                        value_213 = value_210.cells[value_212].get()
                        value_214 = local_t2p_l363_609a962c3d_111
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214.get()
                        value_216 = 5.0
                        if math.isnan(value_216):
                            value_216 = 0
                        elif math.isinf(value_216):
                            value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                        else:
                            value_216 = int(value_216)
                        value_217 = int(value_216) & ((1 << 64) - 1)
                        if value_217 < 0 or value_217 >= len(value_215.cells):
                            raise PortableFault(1, None)
                        value_218 = value_215.cells[value_217].get()
                        value_219 = local_t2p_l363_609a962c3d_111
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219.get()
                        value_221 = 6.0
                        if math.isnan(value_221):
                            value_221 = 0
                        elif math.isinf(value_221):
                            value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                        else:
                            value_221 = int(value_221)
                        value_222 = int(value_221) & ((1 << 64) - 1)
                        if value_222 < 0 or value_222 >= len(value_220.cells):
                            raise PortableFault(1, None)
                        value_223 = value_220.cells[value_222].get()
                        value_224 = local_t2p_l363_609a962c3d_111
                        if value_224 is None:
                            raise PortableFault(1, None)
                        value_225 = value_224.get()
                        value_226 = 7.0
                        if math.isnan(value_226):
                            value_226 = 0
                        elif math.isinf(value_226):
                            value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                        else:
                            value_226 = int(value_226)
                        value_227 = int(value_226) & ((1 << 64) - 1)
                        if value_227 < 0 or value_227 >= len(value_225.cells):
                            raise PortableFault(1, None)
                        value_228 = value_225.cells[value_227].get()
                        value_229 = local_t2p_l363_609a962c3d_111
                        if value_229 is None:
                            raise PortableFault(1, None)
                        value_230 = value_229.get()
                        value_231 = 8.0
                        if math.isnan(value_231):
                            value_231 = 0
                        elif math.isinf(value_231):
                            value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                        else:
                            value_231 = int(value_231)
                        value_232 = int(value_231) & ((1 << 64) - 1)
                        if value_232 < 0 or value_232 >= len(value_230.cells):
                            raise PortableFault(1, None)
                        value_233 = value_230.cells[value_232].get()
                        value_234 = local_t2p_l363_609a962c3d_111
                        if value_234 is None:
                            raise PortableFault(1, None)
                        value_235 = value_234.get()
                        value_236 = 9.0
                        if math.isnan(value_236):
                            value_236 = 0
                        elif math.isinf(value_236):
                            value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                        else:
                            value_236 = int(value_236)
                        value_237 = int(value_236) & ((1 << 64) - 1)
                        if value_237 < 0 or value_237 >= len(value_235.cells):
                            raise PortableFault(1, None)
                        value_238 = value_235.cells[value_237].get()
                        value_239 = local_t2p_l363_609a962c3d_111
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        value_241 = 10.0
                        if math.isnan(value_241):
                            value_241 = 0
                        elif math.isinf(value_241):
                            value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                        else:
                            value_241 = int(value_241)
                        value_242 = int(value_241) & ((1 << 64) - 1)
                        if value_242 < 0 or value_242 >= len(value_240.cells):
                            raise PortableFault(1, None)
                        value_243 = value_240.cells[value_242].get()
                        value_244 = local_t2p_l363_609a962c3d_111
                        if value_244 is None:
                            raise PortableFault(1, None)
                        value_245 = value_244.get()
                        value_246 = 11.0
                        if math.isnan(value_246):
                            value_246 = 0
                        elif math.isinf(value_246):
                            value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                        else:
                            value_246 = int(value_246)
                        value_247 = int(value_246) & ((1 << 64) - 1)
                        if value_247 < 0 or value_247 >= len(value_245.cells):
                            raise PortableFault(1, None)
                        value_248 = value_245.cells[value_247].get()
                        value_249 = local_t2p_l363_609a962c3d_111
                        if value_249 is None:
                            raise PortableFault(1, None)
                        value_250 = value_249.get()
                        value_251 = 12.0
                        if math.isnan(value_251):
                            value_251 = 0
                        elif math.isinf(value_251):
                            value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                        else:
                            value_251 = int(value_251)
                        value_252 = int(value_251) & ((1 << 64) - 1)
                        if value_252 < 0 or value_252 >= len(value_250.cells):
                            raise PortableFault(1, None)
                        value_253 = value_250.cells[value_252].get()
                        value_254 = local_t2p_l369_94f30f14f9_174
                        value_255 = local_t2p_l369_94f30f14f9_174
                        if 1.0 == 0.0:
                            value_256 = float('nan')
                        else:
                            try:
                                value_256 = math.fmod(value_255, 1.0)
                            except ValueError:
                                value_256 = float('nan')
                        value_257 = value_254 - value_256
                        value_258 = local_t2p_l370_2b87c65c33_187
                        value_259 = local_t2p_l370_2b87c65c33_187
                        if 1.0 == 0.0:
                            value_260 = float('nan')
                        else:
                            try:
                                value_260 = math.fmod(value_259, 1.0)
                            except ValueError:
                                value_260 = float('nan')
                        value_261 = value_258 - value_260
                        value_262 = unit_42b3f9be1e8e.Type_t2p_rt_browser_style_ts_JsBrowserBox_311_899d08773f(value_193, value_198, value_203, value_208, value_213, value_218, value_223, value_228, value_253, value_233, value_238, value_243, value_248, value_257, value_261)
                        local_t2p_l371_6ecd3c440e_262 = _roots.bind(_Cell(value_262))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = _roots.keep(local_t2p_l371_6ecd3c440e_262)
                    value_265 = value_264
                local_t2p_l372_e9c71ca793_265 = value_265
                _roots.scopes[-1].append(local_t2p_l372_e9c71ca793_265)
            except (_Return, _Thrown) as _stmt_error:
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
                value_267 = local_t2p_l353_e7ab0aad91_5.get()
                _stmt_stack[-1].append(value_267)
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267.get()
                _stmt_stack[-1].append(value_268)
                if value_268 is None:
                    raise PortableFault(1, None)
                value_269 = value_268.get()
                _stmt_stack[-1].append(value_269)
                value_270 = local_t2p_l356_bd67c8ae33_8.get()
                value_271 = value_269.capacity
                try:
                    value_269.cells.append(_Cell(value_270))
                    value_272 = len(value_269.cells)
                    value_269.capacity = value_271 if value_272 <= value_271 else max(value_272, max(1, value_271 * 2))
                    if value_269.capacity != value_271:
                        value_269.owner = object()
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
                value_273 = local_t2p_l354_3cc7795cc5_6.get()
                _stmt_stack[-1].append(value_273)
                if value_273 is None:
                    raise PortableFault(1, None)
                value_274 = value_273.get()
                _stmt_stack[-1].append(value_274)
                if value_274 is None:
                    raise PortableFault(1, None)
                value_275 = value_274.get()
                _stmt_stack[-1].append(value_275)
                value_276 = local_t2p_l372_e9c71ca793_265
                value_277 = value_275.capacity
                try:
                    value_275.cells.append(_Cell(value_276))
                    value_278 = len(value_275.cells)
                    value_275.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                    if value_275.capacity != value_277:
                        value_275.owner = object()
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
                with _roots.heap.scope_context:
                    try:
                        value_279 = local_t2p_l372_e9c71ca793_265
                        value_280 = _Cell(value_279)
                        value_281 = _Vector([value_280], 1)
                        local_t2p_l373_fd1ef3ff75_281 = _roots.bind(_Cell(value_281))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = _roots.keep(local_t2p_l373_fd1ef3ff75_281)
                    value_284 = value_283
                _roots.operands[0].append(value_284)
                return value_284
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_installOperatio_69eea6cd29(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_installOperatio_69eea6cd29"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_96d8f2d89b(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_96d8f2d89b, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_96d8f2d89b), (state, ))
                value_2 = _roots.keep(value_1())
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

def fn_t2p_rt_browser_replay_ts_operationKeys_6_5c789c3d1e(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_operationKeys_6_5c789c3d1e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_serviceChannels_3da2151af8(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_serviceChannels_3da2151af8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l1_135d58562b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l1_135d58562b_1)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_bindHostService_5aeefdce95(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_bindHostService_5aeefdce95"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4be34921a7(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4be34921a7, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4be34921a7), (state, ))
                value_2 = _roots.keep(value_1())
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
