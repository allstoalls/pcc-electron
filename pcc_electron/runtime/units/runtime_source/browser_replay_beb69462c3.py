# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_browser_replay_ts_ServiceChannel__f3b28e4755(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663732363537303663363137393566373437335f733533363537323736363936333635343336383631366536653635366335663335333733343337"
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

class Type_t2p_rt_browser_replay_ts_ReplayWindow_65_ed0f840b35(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663732363537303663363137393566373437335f7335323635373036633631373935373639366536343666373735663336333533313335"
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

_linked_fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5 = False
def fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5(state, local_t2p_l13806_4bcdba1466_0, local_t2p_l13807_a68ccb41d1_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5"
    global _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5, unit_73e301235121, unit_767dd32693a4
    if not _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        _linked_fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5 = True
    with state._heap.frame(state, (local_t2p_l13806_4bcdba1466_0, local_t2p_l13807_a68ccb41d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l13808_b744b7a432_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l13808_b744b7a432_3)
                    value_6 = _roots.keep(value_5)
                local_t2p_l13809_c4a2948547_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_8 = local_t2p_l13809_c4a2948547_6.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = local_t2p_l13807_a68ccb41d1_1.get()
                        value_14 = value_12 < value_13
                        value_15 = value_14
                    finally:
                        _roots.heap.poll()
                    if not value_15:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l13806_4bcdba1466_0.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l13807_a68ccb41d1_1.get()
                                value_19 = local_t2p_l13809_c4a2948547_6.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _roots.keep(len(value_20.cells))
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                value_23 = float(value_22)
                                value_24 = value_18 - value_23
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_d4f1981e76(state, value_17, value_25)
                                _roots.operands[-1].append(value_26)
                                local_t2p_l13810_560ce2b7ce_26 = _roots.bind(_Cell(value_26))
                            with _roots.heap.statement_context:
                                value_28 = local_t2p_l13810_560ce2b7ce_26.get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                value_31 = value_30 != ""
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = _Cell("t2p: native document input failed")
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_32)
                                        _roots.operands[-1].append(value_33)
                                    with _roots.heap.statement_context:
                                        def value_34():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_35 = _Vector([], 0)
                                                    local_t2p_l13811_d166475741_35 = _roots.bind(_Cell(value_35))
                                                finally:
                                                    _roots.heap.poll()
                                                value_37 = _roots.keep(local_t2p_l13811_d166475741_35)
                                                value_38 = _roots.keep(value_37)
                                            return value_38
                                        value_39 = _roots.keep(value_34())
                                        _roots.operands[0].append(value_39)
                                        return value_39
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l13810_560ce2b7ce_26.get()
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = (value_41._fields[9].get() if value_41._addressed & (1 << 9) else value_41._fields[9])
                                _roots.operands[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _roots.keep(len(value_43.cells))
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                value_46 = float(value_45)
                                value_47 = value_46 == 0.0
                                if value_47:
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l13809_c4a2948547_6.get()
                                        _roots.operands[-1].append(value_48)
                                        if value_48 is None:
                                            raise PortableFault(1, None)
                                        value_49 = value_48.get()
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _roots.keep(len(value_49.cells))
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        value_52 = float(value_51)
                                        value_53 = value_52 != 0.0
                                        if value_53:
                                            def value_54():
                                                with _roots.heap.statement_context:
                                                    value_55 = _Cell("t2p: truncated native document input")
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_55)
                                                    _roots.operands[-1].append(value_56)
                                            value_54()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_57():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_58 = _Vector([], 0)
                                                    local_t2p_l13812_8e88ee3560_58 = _roots.bind(_Cell(value_58))
                                                finally:
                                                    _roots.heap.poll()
                                                value_60 = _roots.keep(local_t2p_l13812_8e88ee3560_58)
                                                value_61 = _roots.keep(value_60)
                                            return value_61
                                        value_62 = _roots.keep(value_57())
                                        _roots.operands[0].append(value_62)
                                        return value_62
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l13813_e136e6fc27_62 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_64 = local_t2p_l13813_e136e6fc27_62
                                            value_65 = local_t2p_l13810_560ce2b7ce_26.get()
                                            if value_65 is None:
                                                raise PortableFault(1, None)
                                            value_66 = value_65.get()
                                            value_67 = (value_66._fields[9].get() if value_66._addressed & (1 << 9) else value_66._fields[9])
                                            if value_67 is None:
                                                raise PortableFault(1, None)
                                            value_68 = value_67.get()
                                            value_69 = len(value_68.cells)
                                            value_70 = int(value_69) & ((1 << 64) - 1)
                                            value_71 = float(value_70)
                                            value_72 = value_64 < value_71
                                            value_73 = value_72
                                        finally:
                                            _roots.heap.poll()
                                        if not value_73:
                                            break
                                        try:
                                            def value_74():
                                                nonlocal local_t2p_l13813_e136e6fc27_62
                                                with _roots.heap.statement_context:
                                                    value_75 = local_t2p_l13809_c4a2948547_6.get()
                                                    _roots.operands[-1].append(value_75)
                                                    if value_75 is None:
                                                        raise PortableFault(1, None)
                                                    value_76 = value_75.get()
                                                    _roots.operands[-1].append(value_76)
                                                    value_77 = local_t2p_l13810_560ce2b7ce_26.get()
                                                    _roots.operands[-1].append(value_77)
                                                    if value_77 is None:
                                                        raise PortableFault(1, None)
                                                    value_78 = value_77.get()
                                                    _roots.operands[-1].append(value_78)
                                                    value_79 = (value_78._fields[9].get() if value_78._addressed & (1 << 9) else value_78._fields[9])
                                                    _roots.operands[-1].append(value_79)
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    _roots.operands[-1].append(value_80)
                                                    value_81 = local_t2p_l13813_e136e6fc27_62
                                                    value_82 = _roots.keep(value_81)
                                                    if math.isnan(value_82):
                                                        value_82 = 0
                                                    elif math.isinf(value_82):
                                                        value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                    else:
                                                        value_82 = int(value_82)
                                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                                    if value_83 < 0 or value_83 >= len(value_80.cells):
                                                        raise PortableFault(1, None)
                                                    value_84 = value_80.cells[value_83].get()
                                                    value_85 = _roots.keep(value_76.capacity)
                                                    try:
                                                        value_76.cells.append(_Cell(value_84))
                                                        value_86 = _roots.keep(len(value_76.cells))
                                                        value_76.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                                                        if value_76.capacity != value_85:
                                                            value_76.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_74()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_87():
                                                nonlocal local_t2p_l13813_e136e6fc27_62
                                                try:
                                                    value_88 = local_t2p_l13813_e136e6fc27_62
                                                    value_89 = value_88 + 1.0
                                                    local_t2p_l13813_e136e6fc27_62 = value_89
                                                finally:
                                                    _roots.heap.poll()
                                            value_87()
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
                value_90 = local_t2p_l13809_c4a2948547_6.get()
                _roots.operands[0].append(value_90)
                return value_90
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_word_2891____0d7130675e(state, local_t2p_l13814_4aeb96bf14_0, local_t2p_l13815_bf1606094d_1) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_word_2891____0d7130675e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l13814_4aeb96bf14_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = local_t2p_l13815_bf1606094d_1.get()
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
            value_9 = local_t2p_l13814_4aeb96bf14_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = local_t2p_l13815_bf1606094d_1.get()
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
            value_18 = local_t2p_l13814_4aeb96bf14_0.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18.get()
            value_20 = local_t2p_l13815_bf1606094d_1.get()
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
            value_27 = local_t2p_l13814_4aeb96bf14_0.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27.get()
            value_29 = local_t2p_l13815_bf1606094d_1.get()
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
            state._heap.poll((state, local_t2p_l13814_4aeb96bf14_0, local_t2p_l13815_bf1606094d_1, _leaf_result))

_linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db = False
def fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db(state, local_t2p_l13816_d1613ebccc_0, local_t2p_l13817_7812508cfe_1, local_t2p_l13818_39cf0b450e_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db"
    global _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db, unit_5194114b9483, unit_557cc4ea44b0, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_73e301235121, unit_767dd32693a4, unit_afafec92a2a5, unit_b534c5afe96c, unit_bc6bfd611a40, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db = True
    with state._heap.frame(state, (local_t2p_l13816_d1613ebccc_0, local_t2p_l13817_7812508cfe_1, local_t2p_l13818_39cf0b450e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = _Cell("TAGC_DOCUMENT_CLICKS")
                _roots.operands[-1].append(value_4)
                value_5 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l13819_3ee0b04969_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13819_3ee0b04969_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _roots.keep(not (value_9))
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l13819_3ee0b04969_5.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    value_15 = value_14 != "1"
                    value_11 = value_15
                if value_11:
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = _Cell("/dev/stdin")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(0.0)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("r")
                _roots.operands[-1].append(value_18)
                value_19 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_003608c025(state, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l13820_8bddf40a77_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l13820_8bddf40a77_19.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = value_23 != ""
                if value_24:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: native document input unavailable")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l13820_8bddf40a77_19.get()
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = (value_28._fields[9].get() if value_28._addressed & (1 << 9) else value_28._fields[9])
                        value_30 = local_t2p_l13820_8bddf40a77_19.get()
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
                        value_33 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_29, value_32)
                        local_t2p_l13821_eea3d3257e_33 = _roots.bind(_Cell(value_33))
                    finally:
                        _roots.heap.poll()
                    value_35 = _roots.keep(local_t2p_l13821_eea3d3257e_33)
                    value_36 = _roots.keep(value_35)
                local_t2p_l13822_87deca1ba0_36 = _roots.bind(_Cell(value_36))
            try:
                value_38 = local_t2p_l13816_d1613ebccc_0.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l13823_ec0930ba3b_40 = _roots.bind(_Cell(value_40))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_42 = local_t2p_l13823_ec0930ba3b_40.get()
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[10].get() if value_43._addressed & (1 << 10) else value_43._fields[10])
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(False)
                _roots.operands[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_5cf9891f55(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_47()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_5cf9891f55, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_5cf9891f55), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_e96a1b6fa5(state, value_45, value_46, value_49)
            try:
                local_t2p_l13824_2ad0fa46bf_50 = 1.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_52 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_54 = True
                                finally:
                                    _roots.heap.poll()
                                if not value_54:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_55 = local_t2p_l13822_87deca1ba0_36.get()
                                            _roots.operands[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _roots.operands[-1].append(value_56)
                                            value_57 = _Cell(8.0)
                                            _roots.operands[-1].append(value_57)
                                            value_58 = fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5(state, value_56, value_57)
                                            _roots.operands[-1].append(value_58)
                                            local_t2p_l13825_696f5f8a56_58 = _roots.bind(_Cell(value_58))
                                        with _roots.heap.statement_context:
                                            value_60 = local_t2p_l13825_696f5f8a56_58.get()
                                            _roots.operands[-1].append(value_60)
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _roots.keep(len(value_61.cells))
                                            value_63 = int(value_62) & ((1 << 64) - 1)
                                            value_64 = float(value_63)
                                            value_65 = value_64 == 0.0
                                            if value_65:
                                                def value_66():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_66()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_67 = local_t2p_l13825_696f5f8a56_58.get()
                                            _roots.operands[-1].append(value_67)
                                            value_68 = _Cell(value_67)
                                            _roots.operands[-1].append(value_68)
                                            value_69 = _Cell(0.0)
                                            _roots.operands[-1].append(value_69)
                                            value_70 = fn_t2p_rt_browser_replay_ts_word_2891____0d7130675e(state, value_68, value_69)
                                            local_t2p_l13826_2048fd221c_70 = value_70
                                        with _roots.heap.statement_context:
                                            value_72 = local_t2p_l13825_696f5f8a56_58.get()
                                            _roots.operands[-1].append(value_72)
                                            value_73 = _Cell(value_72)
                                            _roots.operands[-1].append(value_73)
                                            value_74 = _Cell(4.0)
                                            _roots.operands[-1].append(value_74)
                                            value_75 = fn_t2p_rt_browser_replay_ts_word_2891____0d7130675e(state, value_73, value_74)
                                            local_t2p_l13827_bb971d1dbe_75 = value_75
                                        try:
                                            value_77 = local_t2p_l13827_bb971d1dbe_75
                                            value_78 = value_77 >= 2147483648.0
                                            local_t2p_l13828_cf4f91a034_78 = value_78
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_80 = local_t2p_l13828_cf4f91a034_78
                                            if value_80:
                                                value_82 = local_t2p_l13827_bb971d1dbe_75
                                                value_83 = value_82 - 2147483648.0
                                                value_81 = value_83
                                            else:
                                                value_84 = local_t2p_l13827_bb971d1dbe_75
                                                value_81 = value_84
                                            local_t2p_l13829_ea94f51c4a_84 = value_81
                                        try:
                                            local_t2p_l13830_c21a647e34_85 = ""
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_87 = local_t2p_l13828_cf4f91a034_78
                                            if value_87:
                                                def value_88():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l13822_87deca1ba0_36.get()
                                                            _roots.operands[-1].append(value_89)
                                                            value_90 = _Cell(value_89)
                                                            _roots.operands[-1].append(value_90)
                                                            value_91 = _Cell(4.0)
                                                            _roots.operands[-1].append(value_91)
                                                            value_92 = fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5(state, value_90, value_91)
                                                            _roots.operands[-1].append(value_92)
                                                            local_t2p_l13831_d01bb5e401_92 = _roots.bind(_Cell(value_92))
                                                        with _roots.heap.statement_context:
                                                            value_94 = local_t2p_l13831_d01bb5e401_92.get()
                                                            _roots.operands[-1].append(value_94)
                                                            if value_94 is None:
                                                                raise PortableFault(1, None)
                                                            value_95 = value_94.get()
                                                            _roots.operands[-1].append(value_95)
                                                            value_96 = _roots.keep(len(value_95.cells))
                                                            value_97 = int(value_96) & ((1 << 64) - 1)
                                                            value_98 = float(value_97)
                                                            value_99 = value_98 != 4.0
                                                            if value_99:
                                                                with _roots.heap.statement_context:
                                                                    value_100 = _Cell("t2p: incomplete native edit")
                                                                    _roots.operands[-1].append(value_100)
                                                                    value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_100)
                                                                    _roots.operands[-1].append(value_101)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_102 = local_t2p_l13831_d01bb5e401_92.get()
                                                            _roots.operands[-1].append(value_102)
                                                            value_103 = _Cell(value_102)
                                                            _roots.operands[-1].append(value_103)
                                                            value_104 = _Cell(0.0)
                                                            _roots.operands[-1].append(value_104)
                                                            value_105 = fn_t2p_rt_browser_replay_ts_word_2891____0d7130675e(state, value_103, value_104)
                                                            local_t2p_l13832_985353c419_105 = value_105
                                                        with _roots.heap.statement_context:
                                                            value_107 = local_t2p_l13832_985353c419_105
                                                            value_108 = value_107 > 8192.0
                                                            value_109 = value_108
                                                            if not value_108:
                                                                value_110 = local_t2p_l13832_985353c419_105
                                                                if 2.0 == 0.0:
                                                                    value_111 = float('nan')
                                                                else:
                                                                    try:
                                                                        value_111 = math.fmod(value_110, 2.0)
                                                                    except ValueError:
                                                                        value_111 = float('nan')
                                                                value_112 = value_111 != 0.0
                                                                value_109 = value_112
                                                            if value_109:
                                                                with _roots.heap.statement_context:
                                                                    value_113 = _Cell("t2p: invalid native edit size")
                                                                    _roots.operands[-1].append(value_113)
                                                                    value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_113)
                                                                    _roots.operands[-1].append(value_114)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_115 = local_t2p_l13822_87deca1ba0_36.get()
                                                            _roots.operands[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _roots.operands[-1].append(value_116)
                                                            value_117 = local_t2p_l13832_985353c419_105
                                                            value_118 = _Cell(value_117)
                                                            _roots.operands[-1].append(value_118)
                                                            value_119 = fn_t2p_rt_browser_replay_ts_inputBytes_2415_4f3013e0a5(state, value_116, value_118)
                                                            _roots.operands[-1].append(value_119)
                                                            local_t2p_l13833_a681bc866c_119 = _roots.bind(_Cell(value_119))
                                                        with _roots.heap.statement_context:
                                                            value_121 = local_t2p_l13833_a681bc866c_119.get()
                                                            _roots.operands[-1].append(value_121)
                                                            if value_121 is None:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121.get()
                                                            _roots.operands[-1].append(value_122)
                                                            value_123 = _roots.keep(len(value_122.cells))
                                                            value_124 = int(value_123) & ((1 << 64) - 1)
                                                            value_125 = float(value_124)
                                                            value_126 = local_t2p_l13832_985353c419_105
                                                            value_127 = value_125 != value_126
                                                            if value_127:
                                                                with _roots.heap.statement_context:
                                                                    value_128 = _Cell("t2p: incomplete native edit")
                                                                    _roots.operands[-1].append(value_128)
                                                                    value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_128)
                                                                    _roots.operands[-1].append(value_129)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_130 = _Vector([], 0)
                                                                    local_t2p_l13834_696baad82a_130 = _roots.bind(_Cell(value_130))
                                                                finally:
                                                                    _roots.heap.poll()
                                                                value_132 = _roots.keep(local_t2p_l13834_696baad82a_130)
                                                                value_133 = _roots.keep(value_132)
                                                            local_t2p_l13835_b2654d1dab_133 = _roots.bind(_Cell(value_133))
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l13836_c90381eacb_134 = 0.0
                                                            finally:
                                                                _roots.heap.poll()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_136 = local_t2p_l13836_c90381eacb_134
                                                                        value_137 = local_t2p_l13833_a681bc866c_119.get()
                                                                        if value_137 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_138 = value_137.get()
                                                                        value_139 = len(value_138.cells)
                                                                        value_140 = int(value_139) & ((1 << 64) - 1)
                                                                        value_141 = float(value_140)
                                                                        value_142 = value_136 < value_141
                                                                        value_143 = value_142
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                    if not value_143:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_144 = local_t2p_l13835_b2654d1dab_133.get()
                                                                            _roots.operands[-1].append(value_144)
                                                                            if value_144 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_145 = value_144.get()
                                                                            _roots.operands[-1].append(value_145)
                                                                            value_146 = local_t2p_l13833_a681bc866c_119.get()
                                                                            _roots.operands[-1].append(value_146)
                                                                            if value_146 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_147 = value_146.get()
                                                                            _roots.operands[-1].append(value_147)
                                                                            value_148 = local_t2p_l13836_c90381eacb_134
                                                                            value_149 = _roots.keep(value_148)
                                                                            if math.isnan(value_149):
                                                                                value_149 = 0
                                                                            elif math.isinf(value_149):
                                                                                value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                                                            else:
                                                                                value_149 = int(value_149)
                                                                            value_150 = int(value_149) & ((1 << 64) - 1)
                                                                            if value_150 < 0 or value_150 >= len(value_147.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_151 = value_147.cells[value_150].get()
                                                                            value_152 = local_t2p_l13833_a681bc866c_119.get()
                                                                            _roots.operands[-1].append(value_152)
                                                                            if value_152 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_152.get()
                                                                            _roots.operands[-1].append(value_153)
                                                                            value_154 = local_t2p_l13836_c90381eacb_134
                                                                            value_155 = value_154 + 1.0
                                                                            value_156 = _roots.keep(value_155)
                                                                            if math.isnan(value_156):
                                                                                value_156 = 0
                                                                            elif math.isinf(value_156):
                                                                                value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                                                                            else:
                                                                                value_156 = int(value_156)
                                                                            value_157 = int(value_156) & ((1 << 64) - 1)
                                                                            if value_157 < 0 or value_157 >= len(value_153.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_158 = value_153.cells[value_157].get()
                                                                            value_159 = 256.0 * value_158
                                                                            value_160 = value_151 + value_159
                                                                            value_161 = _roots.keep(value_145.capacity)
                                                                            try:
                                                                                value_145.cells.append(_Cell(value_160))
                                                                                value_162 = _roots.keep(len(value_145.cells))
                                                                                value_145.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                                                                if value_145.capacity != value_161:
                                                                                    value_145.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_163 = local_t2p_l13836_c90381eacb_134
                                                                            value_164 = value_163 + 2.0
                                                                            local_t2p_l13836_c90381eacb_134 = value_164
                                                                        finally:
                                                                            _roots.heap.poll()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_165 = local_t2p_l13835_b2654d1dab_133.get()
                                                            _roots.operands[-1].append(value_165)
                                                            if value_165 is None:
                                                                raise PortableFault(1, None)
                                                            value_166 = value_165.get()
                                                            _roots.operands[-1].append(value_166)
                                                            value_167 = _roots.keep(0.0)
                                                            if math.isnan(value_167):
                                                                value_167 = 0
                                                            elif math.isinf(value_167):
                                                                value_167 = ((1 << 64) - 1) if value_167 > 0 else 0
                                                            else:
                                                                value_167 = int(value_167)
                                                            value_168 = int(value_167) & ((1 << 64) - 1)
                                                            value_169 = local_t2p_l13835_b2654d1dab_133.get()
                                                            _roots.operands[-1].append(value_169)
                                                            if value_169 is None:
                                                                raise PortableFault(1, None)
                                                            value_170 = value_169.get()
                                                            _roots.operands[-1].append(value_170)
                                                            value_171 = _roots.keep(len(value_170.cells))
                                                            value_172 = int(value_171) & ((1 << 64) - 1)
                                                            value_173 = float(value_172)
                                                            value_174 = _roots.keep(value_173)
                                                            if math.isnan(value_174):
                                                                value_174 = 0
                                                            elif math.isinf(value_174):
                                                                value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                                            else:
                                                                value_174 = int(value_174)
                                                            value_175 = int(value_174) & ((1 << 64) - 1)
                                                            if value_168 < 0 or value_175 < value_168 or value_175 > len(value_166.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_176 = _roots.keep(bytearray())
                                                            for value_177 in range(value_168, value_175):
                                                                value_178 = _roots.keep(value_166.cells[value_177].get())
                                                                if not (0 <= value_178 <= 65535) or int(value_178) != value_178:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_179 = _roots.keep(int(value_178))
                                                                value_176.append(value_179 & 255)
                                                                value_176.append(value_179 >> 8)
                                                            try:
                                                                value_180 = value_176.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            local_t2p_l13830_c21a647e34_85 = value_180
                                                value_88()
                                            else:
                                                pass
                                        try:
                                            value_181 = local_t2p_l13823_ec0930ba3b_40.get()
                                            if value_181 is None:
                                                raise PortableFault(1, None)
                                            value_182 = value_181.get()
                                            value_183 = (value_182._fields[1].get() if value_182._addressed & (1 << 1) else value_182._fields[1])
                                            if value_183 is None:
                                                raise PortableFault(1, None)
                                            value_184 = value_183.get()
                                            value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                            local_t2p_l13837_6a75a01a32_185 = _roots.bind(_Cell(value_185))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_187 = local_t2p_l13826_2048fd221c_70
                                            value_188 = local_t2p_l13824_2ad0fa46bf_50
                                            value_189 = value_187 != value_188
                                            value_190 = value_189
                                            if not value_189:
                                                value_191 = local_t2p_l13829_ea94f51c4a_84
                                                value_192 = local_t2p_l13837_6a75a01a32_185.get()
                                                _roots.operands[-1].append(value_192)
                                                if value_192 is None:
                                                    raise PortableFault(1, None)
                                                value_193 = value_192.get()
                                                _roots.operands[-1].append(value_193)
                                                value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                                                _roots.operands[-1].append(value_194)
                                                if value_194 is None:
                                                    raise PortableFault(1, None)
                                                value_195 = value_194.get()
                                                _roots.operands[-1].append(value_195)
                                                value_196 = _roots.keep(len(value_195.cells))
                                                value_197 = int(value_196) & ((1 << 64) - 1)
                                                value_198 = float(value_197)
                                                value_199 = value_191 >= value_198
                                                value_190 = value_199
                                            if value_190:
                                                def value_200():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_200()
                                            else:
                                                pass
                                        try:
                                            value_201 = local_t2p_l13837_6a75a01a32_185.get()
                                            if value_201 is None:
                                                raise PortableFault(1, None)
                                            value_202 = value_201.get()
                                            value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
                                            if value_203 is None:
                                                raise PortableFault(1, None)
                                            value_204 = value_203.get()
                                            value_205 = local_t2p_l13829_ea94f51c4a_84
                                            value_206 = value_205
                                            if math.isnan(value_206):
                                                value_206 = 0
                                            elif math.isinf(value_206):
                                                value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                                            else:
                                                value_206 = int(value_206)
                                            value_207 = int(value_206) & ((1 << 64) - 1)
                                            if value_207 < 0 or value_207 >= len(value_204.cells):
                                                raise PortableFault(1, None)
                                            value_208 = value_204.cells[value_207].get()
                                            local_t2p_l13838_91462eda3c_208 = _roots.bind(_Cell(value_208))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_210 = local_t2p_l13837_6a75a01a32_185.get()
                                            _roots.operands[-1].append(value_210)
                                            value_211 = _Cell(value_210)
                                            _roots.operands[-1].append(value_211)
                                            value_212 = local_t2p_l13829_ea94f51c4a_84
                                            value_213 = _Cell(value_212)
                                            _roots.operands[-1].append(value_213)
                                            value_214 = _Cell("disabled")
                                            _roots.operands[-1].append(value_214)
                                            value_215 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_211, value_213, value_214)
                                            _roots.operands[-1].append(value_215)
                                            value_216 = value_215.tag
                                            value_217 = value_216 != 1
                                            if value_217:
                                                def value_218():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_218()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_219 = local_t2p_l13828_cf4f91a034_78
                                            if value_219:
                                                def value_220():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_221 = local_t2p_l13837_6a75a01a32_185.get()
                                                            _roots.operands[-1].append(value_221)
                                                            value_222 = _Cell(value_221)
                                                            _roots.operands[-1].append(value_222)
                                                            value_223 = local_t2p_l13829_ea94f51c4a_84
                                                            value_224 = _Cell(value_223)
                                                            _roots.operands[-1].append(value_224)
                                                            value_225 = _Cell("type")
                                                            _roots.operands[-1].append(value_225)
                                                            value_226 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_222, value_224, value_225)
                                                            _roots.operands[-1].append(value_226)
                                                            local_t2p_l13839_0d847edfa9_226 = _roots.bind(_Cell(value_226))
                                                        with _roots.heap.statement_context:
                                                            value_228 = local_t2p_l13838_91462eda3c_208.get()
                                                            _roots.operands[-1].append(value_228)
                                                            if value_228 is None:
                                                                raise PortableFault(1, None)
                                                            value_229 = value_228.get()
                                                            _roots.operands[-1].append(value_229)
                                                            value_230 = (value_229._fields[2].get() if value_229._addressed & (1 << 2) else value_229._fields[2])
                                                            value_231 = value_230 != "input"
                                                            value_232 = value_231
                                                            if not value_231:
                                                                value_233 = local_t2p_l13839_0d847edfa9_226.get()
                                                                _roots.operands[-1].append(value_233)
                                                                value_234 = _storage._read_tag_37f69ecb266d05(value_233, _roots.operands[-1])
                                                                value_235 = value_234 != 4
                                                                value_232 = value_235
                                                            value_236 = value_232
                                                            if not value_232:
                                                                value_237 = local_t2p_l13839_0d847edfa9_226.get()
                                                                _roots.operands[-1].append(value_237)
                                                                if value_237.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_238 = value_237._read(0)
                                                                value_239 = value_238 != "password"
                                                                value_236 = value_239
                                                            if value_236:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                value_220()
                                            else:
                                                def value_240():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85
                                                    with _roots.heap.statement_context:
                                                        value_241 = local_t2p_l13838_91462eda3c_208.get()
                                                        _roots.operands[-1].append(value_241)
                                                        if value_241 is None:
                                                            raise PortableFault(1, None)
                                                        value_242 = value_241.get()
                                                        _roots.operands[-1].append(value_242)
                                                        value_243 = (value_242._fields[2].get() if value_242._addressed & (1 << 2) else value_242._fields[2])
                                                        value_244 = value_243 != "button"
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                value_240()
                                        try:
                                            value_245 = local_t2p_l13829_ea94f51c4a_84
                                            local_t2p_l13840_c19c054788_245 = value_245
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            local_t2p_l13841_c559973654_246 = False
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_248 = local_t2p_l13840_c19c054788_245
                                                    value_249 = value_248 >= 0.0
                                                    value_250 = value_249
                                                finally:
                                                    _roots.heap.poll()
                                                if not value_250:
                                                    break
                                                try:
                                                    def value_251():
                                                        nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85, local_t2p_l13840_c19c054788_245, local_t2p_l13841_c559973654_246
                                                        with _roots.heap.statement_context:
                                                            value_252 = local_t2p_l13837_6a75a01a32_185.get()
                                                            _roots.operands[-1].append(value_252)
                                                            value_253 = _Cell(value_252)
                                                            _roots.operands[-1].append(value_253)
                                                            value_254 = local_t2p_l13840_c19c054788_245
                                                            value_255 = _Cell(value_254)
                                                            _roots.operands[-1].append(value_255)
                                                            value_256 = _Cell("hidden")
                                                            _roots.operands[-1].append(value_256)
                                                            value_257 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_253, value_255, value_256)
                                                            _roots.operands[-1].append(value_257)
                                                            value_258 = value_257.tag
                                                            value_259 = value_258 != 1
                                                            if value_259:
                                                                try:
                                                                    local_t2p_l13841_c559973654_246 = True
                                                                finally:
                                                                    _roots.heap.poll()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_260 = local_t2p_l13840_c19c054788_245
                                                            value_261 = value_260 == 0.0
                                                            if value_261:
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            else:
                                                                pass
                                                        try:
                                                            value_262 = local_t2p_l13837_6a75a01a32_185.get()
                                                            if value_262 is None:
                                                                raise PortableFault(1, None)
                                                            value_263 = value_262.get()
                                                            value_264 = (value_263._fields[0].get() if value_263._addressed & (1 << 0) else value_263._fields[0])
                                                            if value_264 is None:
                                                                raise PortableFault(1, None)
                                                            value_265 = value_264.get()
                                                            value_266 = local_t2p_l13840_c19c054788_245
                                                            value_267 = value_266
                                                            if math.isnan(value_267):
                                                                value_267 = 0
                                                            elif math.isinf(value_267):
                                                                value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                                                            else:
                                                                value_267 = int(value_267)
                                                            value_268 = int(value_267) & ((1 << 64) - 1)
                                                            if value_268 < 0 or value_268 >= len(value_265.cells):
                                                                raise PortableFault(1, None)
                                                            value_269 = value_265.cells[value_268].get()
                                                            if value_269 is None:
                                                                raise PortableFault(1, None)
                                                            value_270 = value_269.get()
                                                            value_271 = (value_270._fields[5].get() if value_270._addressed & (1 << 5) else value_270._fields[5])
                                                            local_t2p_l13840_c19c054788_245 = value_271
                                                        finally:
                                                            _roots.heap.poll()
                                                    value_251()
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
                                            value_272 = local_t2p_l13841_c559973654_246
                                            value_273 = value_272
                                            if not value_272:
                                                value_274 = local_t2p_l13840_c19c054788_245
                                                value_275 = value_274 != 0.0
                                                value_273 = value_275
                                            if value_273:
                                                def value_276():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85, local_t2p_l13840_c19c054788_245, local_t2p_l13841_c559973654_246
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_276()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_277 = local_t2p_l13823_ec0930ba3b_40.get()
                                            _roots.operands[-1].append(value_277)
                                            if value_277 is None:
                                                raise PortableFault(1, None)
                                            value_278 = value_277.get()
                                            _roots.operands[-1].append(value_278)
                                            value_279 = (value_278._fields[1].get() if value_278._addressed & (1 << 1) else value_278._fields[1])
                                            _roots.operands[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _roots.operands[-1].append(value_280)
                                            value_281 = local_t2p_l13829_ea94f51c4a_84
                                            value_282 = _Cell(value_281)
                                            _roots.operands[-1].append(value_282)
                                            value_283 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_280, value_282)
                                            _roots.operands[-1].append(value_283)
                                            local_t2p_l13842_89f672308d_283 = _roots.bind(_Cell(value_283))
                                        with _roots.heap.statement_context:
                                            value_285 = local_t2p_l13828_cf4f91a034_78
                                            if value_285:
                                                def value_286():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85, local_t2p_l13840_c19c054788_245, local_t2p_l13841_c559973654_246
                                                    with _roots.heap.statement_context:
                                                        value_287 = local_t2p_l13823_ec0930ba3b_40.get()
                                                        _roots.operands[-1].append(value_287)
                                                        if value_287 is None:
                                                            raise PortableFault(1, None)
                                                        value_288 = value_287.get()
                                                        _roots.operands[-1].append(value_288)
                                                        value_289 = (value_288._fields[8].get() if value_288._addressed & (1 << 8) else value_288._fields[8])
                                                        _roots.operands[-1].append(value_289)
                                                        value_290 = _Cell(value_289)
                                                        _roots.operands[-1].append(value_290)
                                                        value_291 = local_t2p_l13829_ea94f51c4a_84
                                                        value_292 = _Cell(value_291)
                                                        _roots.operands[-1].append(value_292)
                                                        value_293 = local_t2p_l13830_c21a647e34_85
                                                        value_294 = _Cell(value_293)
                                                        _roots.operands[-1].append(value_294)
                                                        value_295 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7d03e78d95(state, value_290, value_292, value_294)
                                                value_286()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_296 = local_t2p_l13823_ec0930ba3b_40.get()
                                            _roots.operands[-1].append(value_296)
                                            if value_296 is None:
                                                raise PortableFault(1, None)
                                            value_297 = value_296.get()
                                            _roots.operands[-1].append(value_297)
                                            value_298 = (value_297._fields[3].get() if value_297._addressed & (1 << 3) else value_297._fields[3])
                                            _roots.operands[-1].append(value_298)
                                            value_299 = _Cell(value_298)
                                            _roots.operands[-1].append(value_299)
                                            value_300 = _Cell("Event")
                                            _roots.operands[-1].append(value_300)
                                            value_301 = local_t2p_l13828_cf4f91a034_78
                                            if value_301:
                                                value_302 = "input"
                                            else:
                                                value_302 = "click"
                                            value_303 = _Cell(value_302)
                                            _roots.operands[-1].append(value_303)
                                            value_304 = _Cell(True)
                                            _roots.operands[-1].append(value_304)
                                            value_305 = local_t2p_l13828_cf4f91a034_78
                                            value_306 = _roots.keep(not (value_305))
                                            value_307 = _Cell(value_306)
                                            _roots.operands[-1].append(value_307)
                                            value_308 = _Cell(True)
                                            _roots.operands[-1].append(value_308)
                                            value_309 = _Cell(True)
                                            _roots.operands[-1].append(value_309)
                                            value_310 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_299, value_300, value_303, value_304, value_307, value_308, value_309)
                                            _roots.operands[-1].append(value_310)
                                            local_t2p_l13843_5574d45115_310 = _roots.bind(_Cell(value_310))
                                        with _roots.heap.statement_context:
                                            value_312 = local_t2p_l13823_ec0930ba3b_40.get()
                                            _roots.operands[-1].append(value_312)
                                            if value_312 is None:
                                                raise PortableFault(1, None)
                                            value_313 = value_312.get()
                                            _roots.operands[-1].append(value_313)
                                            value_314 = (value_313._fields[3].get() if value_313._addressed & (1 << 3) else value_313._fields[3])
                                            _roots.operands[-1].append(value_314)
                                            value_315 = _Cell(value_314)
                                            _roots.operands[-1].append(value_315)
                                            value_316 = local_t2p_l13842_89f672308d_283.get()
                                            _roots.operands[-1].append(value_316)
                                            value_317 = _storage._copy_37f69ecb266d05(value_316, False)
                                            _roots.operands[-1].append(value_317)
                                            value_318 = _Cell(value_317)
                                            _roots.operands[-1].append(value_318)
                                            value_319 = local_t2p_l13843_5574d45115_310.get()
                                            _roots.operands[-1].append(value_319)
                                            value_320 = _Cell(value_319)
                                            _roots.operands[-1].append(value_320)
                                            value_321 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_315, value_318, value_320)
                                        with _roots.heap.statement_context:
                                            value_322 = local_t2p_l13828_cf4f91a034_78
                                            value_323 = _roots.keep(not (value_322))
                                            if value_323:
                                                def value_324():
                                                    nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85, local_t2p_l13840_c19c054788_245, local_t2p_l13841_c559973654_246
                                                    with _roots.heap.statement_context:
                                                        value_325 = local_t2p_l13823_ec0930ba3b_40.get()
                                                        _roots.operands[-1].append(value_325)
                                                        if value_325 is None:
                                                            raise PortableFault(1, None)
                                                        value_326 = value_325.get()
                                                        _roots.operands[-1].append(value_326)
                                                        value_327 = (value_326._fields[3].get() if value_326._addressed & (1 << 3) else value_326._fields[3])
                                                        _roots.operands[-1].append(value_327)
                                                        value_328 = _Cell(value_327)
                                                        _roots.operands[-1].append(value_328)
                                                        value_329 = local_t2p_l13829_ea94f51c4a_84
                                                        value_330 = _Cell(value_329)
                                                        _roots.operands[-1].append(value_330)
                                                        value_331 = local_t2p_l13843_5574d45115_310.get()
                                                        _roots.operands[-1].append(value_331)
                                                        value_332 = _Cell(value_331)
                                                        _roots.operands[-1].append(value_332)
                                                        value_333 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_328, value_330, value_332)
                                                value_324()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_334 = local_t2p_l13817_7812508cfe_1.get()
                                            _roots.operands[-1].append(value_334)
                                            if value_334 is None:
                                                raise PortableFault(1, None)
                                            value_335 = value_334.invoke()
                                        with _roots.heap.statement_context:
                                            value_336 = local_t2p_l13823_ec0930ba3b_40.get()
                                            _roots.operands[-1].append(value_336)
                                            if value_336 is None:
                                                raise PortableFault(1, None)
                                            value_337 = value_336.get()
                                            _roots.operands[-1].append(value_337)
                                            value_338 = (value_337._fields[13].get() if value_337._addressed & (1 << 13) else value_337._fields[13])
                                            _roots.operands[-1].append(value_338)
                                            value_339 = _Cell(value_338)
                                            _roots.operands[-1].append(value_339)
                                            value_340 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_7efdd57287(state, value_339)
                                        with _roots.heap.statement_context:
                                            while True:
                                                with _roots.heap.statement_context:
                                                    value_341 = local_t2p_l13816_d1613ebccc_0.get()
                                                    _roots.operands[-1].append(value_341)
                                                    value_342 = _Cell(value_341)
                                                    _roots.operands[-1].append(value_342)
                                                    value_343 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_c6881fb308(state, value_342)
                                                    value_344 = value_343
                                                if not value_344:
                                                    break
                                                try:
                                                    def value_345():
                                                        nonlocal local_t2p_l13824_2ad0fa46bf_50, local_t2p_l13826_2048fd221c_70, local_t2p_l13827_bb971d1dbe_75, local_t2p_l13828_cf4f91a034_78, local_t2p_l13829_ea94f51c4a_84, local_t2p_l13830_c21a647e34_85, local_t2p_l13840_c19c054788_245, local_t2p_l13841_c559973654_246
                                                        with _roots.heap.statement_context:
                                                            value_346 = local_t2p_l13823_ec0930ba3b_40.get()
                                                            _roots.operands[-1].append(value_346)
                                                            if value_346 is None:
                                                                raise PortableFault(1, None)
                                                            value_347 = value_346.get()
                                                            _roots.operands[-1].append(value_347)
                                                            value_348 = (value_347._fields[13].get() if value_347._addressed & (1 << 13) else value_347._fields[13])
                                                            _roots.operands[-1].append(value_348)
                                                            value_349 = _Cell(value_348)
                                                            _roots.operands[-1].append(value_349)
                                                            value_350 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_7efdd57287(state, value_349)
                                                    value_345()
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
                                            value_351 = local_t2p_l13824_2ad0fa46bf_50
                                            value_352 = value_351 + 1.0
                                            local_t2p_l13824_2ad0fa46bf_50 = value_352
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_353 = local_t2p_l13818_39cf0b450e_2.get()
                                            _roots.operands[-1].append(value_353)
                                            if value_353 is None:
                                                raise PortableFault(1, None)
                                            value_354 = value_353.invoke()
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
                    except _Thrown as value_53:
                        raise
                except BaseException as value_53:
                    value_52 = value_53
                if not isinstance(value_52, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_52):
                            with _roots.heap.statement_context:
                                value_355 = local_t2p_l13822_87deca1ba0_36.get()
                                _roots.operands[-1].append(value_355)
                                value_356 = _Cell(value_355)
                                _roots.operands[-1].append(value_356)
                                value_357 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_b0d766b7db(state, value_356)
                                _roots.operands[-1].append(value_357)
                    except BaseException as value_53:
                        value_52 = value_53
                if value_52 is not None:
                    raise value_52
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_1204ff97e4(state, local_t2p_l13844_f783b64ed4_0, local_t2p_l13845_0fdc4b1991_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_1204ff97e4"
    with state._heap.frame(state, (local_t2p_l13844_f783b64ed4_0, local_t2p_l13845_0fdc4b1991_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l13844_f783b64ed4_0.get()
                value_6 = _roots.keep(value_4.capacity)
                try:
                    value_4.cells.append(_Cell(value_5))
                    value_7 = _roots.keep(len(value_4.cells))
                    value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
                    if value_4.capacity != value_6:
                        value_4.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_8 = state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l13844_f783b64ed4_0.get()
                        value_11 = local_t2p_l13845_0fdc4b1991_1.get()
                        value_12 = Type_t2p_rt_browser_replay_ts_ServiceChannel__f3b28e4755(value_10, value_11)
                        local_t2p_l13846_3e6e0e703d_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l13846_3e6e0e703d_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _roots.keep(value_9.capacity)
                try:
                    value_9.cells.append(_Cell(value_15))
                    value_17 = _roots.keep(len(value_9.cells))
                    value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_9.capacity != value_16:
                        value_9.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7934883542(state, local_t2p_l13847_7ddeeb3ee2_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7934883542"
    with state._heap.frame(state, (local_t2p_l13847_7ddeeb3ee2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l13847_7ddeeb3ee2_0.get()
                value_5 = _roots.keep(value_3.capacity)
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = _roots.keep(len(value_3.cells))
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8a3ee23c8c(state, local_t2p_l13848_eca36efc36_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8a3ee23c8c"
    with state._heap.frame(state, (local_t2p_l13848_eca36efc36_0,)) as _roots:
        try:
            try:
                value_2 = local_t2p_l13848_eca36efc36_0.get()
                state.global_t2p_rt_browser_replay_ts_installOperatio_6af78ff173.value = value_2
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5 = False
def fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5"
    global _linked_fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("TAGC_DOCUMENT_CLICKS")
                _roots.operands[-1].append(value_1)
                value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_e9ac820906(state, value_1)
                _roots.operands[-1].append(value_2)
                local_t2p_l13849_08007acdc3_2 = _roots.bind(_Cell(value_2))
            try:
                value_4 = local_t2p_l13849_08007acdc3_2.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l13849_08007acdc3_2.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 == "1"
                    value_7 = value_11
                return value_7
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fe1813a89c(state, local_t2p_l13850_bf0892f886_0, local_t2p_l13851_e3d8bebd4a_1, local_t2p_l13852_753ee286d6_2, local_t2p_l13853_9f1fd2acf4_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fe1813a89c"
    with state._heap.frame(state, (local_t2p_l13850_bf0892f886_0, local_t2p_l13851_e3d8bebd4a_1, local_t2p_l13852_753ee286d6_2, local_t2p_l13853_9f1fd2acf4_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13850_bf0892f886_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13851_e3d8bebd4a_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13852_753ee286d6_2.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13853_9f1fd2acf4_3.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_f96ad52611(state, _Cell(argument0))
                    def clone():
                        return value_14()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_f96ad52611, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_f96ad52611), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_a1c3fd9eb6(state)
                    def clone():
                        return value_17()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_a1c3fd9eb6, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_a1c3fd9eb6), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l13854_95672f74da_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l13854_95672f74da_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(False)
                _roots.operands[-1].append(value_25)
                value_26 = fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f(state, value_7, value_9, value_11, value_13, value_16, value_19, value_24, value_25)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_740c401b81(state, local_t2p_l13855_19b5d051e9_0, local_t2p_l13856_f75ab5fc02_1, local_t2p_l13857_027067d30f_2, local_t2p_l13858_9856d5c5a9_3, local_t2p_l13859_4efeadee0b_4, local_t2p_l13860_b32e5ffa82_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_740c401b81"
    with state._heap.frame(state, (local_t2p_l13855_19b5d051e9_0, local_t2p_l13856_f75ab5fc02_1, local_t2p_l13857_027067d30f_2, local_t2p_l13858_9856d5c5a9_3, local_t2p_l13859_4efeadee0b_4, local_t2p_l13860_b32e5ffa82_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13855_19b5d051e9_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13856_f75ab5fc02_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13857_027067d30f_2.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l13858_9856d5c5a9_3.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_952aa9b44d(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_952aa9b44d, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_952aa9b44d), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_6444401e37(state)
                    def clone():
                        return value_19()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_6444401e37, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_6444401e37), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l13859_4efeadee0b_4.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l13861_aef421e54d_24 = _roots.bind(_Cell(value_24))
                    finally:
                        _roots.heap.poll()
                    value_26 = _roots.keep(local_t2p_l13861_aef421e54d_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l13860_b32e5ffa82_5.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f(state, value_9, value_11, value_13, value_15, value_18, value_21, value_28, value_30)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_26f8cf2621(state, local_t2p_l13862_c7b961abe3_0, local_t2p_l13863_67b0cd792d_1, local_t2p_l13864_27f4e9a5d9_2, local_t2p_l13865_9149e81169_3, local_t2p_l13866_5c55b9d5e2_4, local_t2p_l13867_16d3416ad8_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_26f8cf2621"
    with state._heap.frame(state, (local_t2p_l13862_c7b961abe3_0, local_t2p_l13863_67b0cd792d_1, local_t2p_l13864_27f4e9a5d9_2, local_t2p_l13865_9149e81169_3, local_t2p_l13866_5c55b9d5e2_4, local_t2p_l13867_16d3416ad8_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13862_c7b961abe3_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13863_67b0cd792d_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13864_27f4e9a5d9_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l13865_9149e81169_3.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l13866_5c55b9d5e2_4.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13867_16d3416ad8_5.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l13868_c1ce2ed638_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l13868_c1ce2ed638_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(False)
                _roots.operands[-1].append(value_25)
                value_26 = fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_25)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_aae61d69c0(state, local_t2p_l13869_e67b677aa9_0, local_t2p_l13870_588dcb94cb_1, local_t2p_l13871_0a1bef3d95_2, local_t2p_l13872_307c266457_3, local_t2p_l13873_2b8745a8c4_4, local_t2p_l13874_84466b3cda_5, local_t2p_l13875_96a4a4a266_6, local_t2p_l13876_daee96ca2b_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_aae61d69c0"
    with state._heap.frame(state, (local_t2p_l13869_e67b677aa9_0, local_t2p_l13870_588dcb94cb_1, local_t2p_l13871_0a1bef3d95_2, local_t2p_l13872_307c266457_3, local_t2p_l13873_2b8745a8c4_4, local_t2p_l13874_84466b3cda_5, local_t2p_l13875_96a4a4a266_6, local_t2p_l13876_daee96ca2b_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l13869_e67b677aa9_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13870_588dcb94cb_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l13871_0a1bef3d95_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l13872_307c266457_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13873_2b8745a8c4_4.get()
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l13874_84466b3cda_5.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l13875_96a4a4a266_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l13877_c8c486e461_24 = _roots.bind(_Cell(value_24))
                    finally:
                        _roots.heap.poll()
                    value_26 = _roots.keep(local_t2p_l13877_c8c486e461_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l13876_daee96ca2b_7.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769(state, value_11, value_13, value_15, value_17, value_19, value_21, value_28, value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769 = False
def fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769(state, local_t2p_l13878_5308407d61_0, local_t2p_l13879_e9d89c7b09_1, local_t2p_l13880_058dc6581f_2, local_t2p_l13881_3c34cd8a58_3, local_t2p_l13882_37f9e2bafe_4, local_t2p_l13883_f8f890dda9_5, local_t2p_l13884_da8b9fdc7b_6, local_t2p_l13885_47c131c15a_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769"
    global _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769, unit_41a0f735a912
    if not _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_7_d863707769 = True
    with state._heap.frame(state, (local_t2p_l13878_5308407d61_0, local_t2p_l13879_e9d89c7b09_1, local_t2p_l13880_058dc6581f_2, local_t2p_l13881_3c34cd8a58_3, local_t2p_l13882_37f9e2bafe_4, local_t2p_l13883_f8f890dda9_5, local_t2p_l13884_da8b9fdc7b_6, local_t2p_l13885_47c131c15a_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l13886_ac2df4444d_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l13886_ac2df4444d_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l13887_ef364ad0e7_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l13878_5308407d61_0.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = local_t2p_l13879_e9d89c7b09_1.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = local_t2p_l13882_37f9e2bafe_4.get()
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = local_t2p_l13883_f8f890dda9_5.get()
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = local_t2p_l13880_058dc6581f_2.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l13881_3c34cd8a58_3.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = local_t2p_l13887_ef364ad0e7_12.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            def value_31(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_32 = capture0.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = capture1.get()
                                    value_35 = _Cell(value_34)
                                    value_36 = capture2.get()
                                    value_37 = _Cell(value_36)
                                    return value_31(value_33, value_35, value_37)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e), (state, capture0, capture1, capture2,))
                            value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            def value_40():
                                def invoke():
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_2bfd5ccaed(state)
                                def clone():
                                    return value_40()
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_2bfd5ccaed, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_2bfd5ccaed), (state, ))
                            value_41 = _roots.keep(value_40())
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l13884_da8b9fdc7b_6.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = local_t2p_l13885_47c131c15a_7.get()
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f(state, value_18, value_20, value_22, value_24, value_39, value_42, value_44, value_46)
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l13888_4cde030a17_47 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_49 = local_t2p_l13888_4cde030a17_47
                                            value_50 = local_t2p_l13887_ef364ad0e7_12.get()
                                            if value_50 is None:
                                                raise PortableFault(1, None)
                                            value_51 = value_50.get()
                                            value_52 = len(value_51.cells)
                                            value_53 = int(value_52) & ((1 << 64) - 1)
                                            value_54 = float(value_53)
                                            value_55 = value_49 < value_54
                                            value_56 = value_55
                                        finally:
                                            _roots.heap.poll()
                                        if not value_56:
                                            break
                                        try:
                                            def value_57():
                                                nonlocal local_t2p_l13888_4cde030a17_47
                                                with _roots.heap.statement_context:
                                                    value_58 = local_t2p_l13887_ef364ad0e7_12.get()
                                                    _roots.operands[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _roots.operands[-1].append(value_59)
                                                    value_60 = local_t2p_l13888_4cde030a17_47
                                                    value_61 = _roots.keep(value_60)
                                                    if math.isnan(value_61):
                                                        value_61 = 0
                                                    elif math.isinf(value_61):
                                                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                    else:
                                                        value_61 = int(value_61)
                                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                                    if value_62 < 0 or value_62 >= len(value_59.cells):
                                                        raise PortableFault(1, None)
                                                    value_63 = value_59.cells[value_62].get()
                                                    _roots.operands[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_64)
                                            value_57()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_66():
                                                nonlocal local_t2p_l13888_4cde030a17_47
                                                try:
                                                    value_67 = local_t2p_l13888_4cde030a17_47
                                                    value_68 = value_67 + 1.0
                                                    local_t2p_l13888_4cde030a17_47 = value_68
                                                finally:
                                                    _roots.heap.poll()
                                            value_66()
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_d1222f9e6f(state, local_t2p_l13889_b0031b06d5_0, local_t2p_l13890_c15c2d2e24_1, local_t2p_l13891_e3616de68c_2, local_t2p_l13892_77c9b09606_3, local_t2p_l13893_35173c5cf7_4, local_t2p_l13894_e7f483de50_5, local_t2p_l13895_e2c310aac6_6, local_t2p_l13896_417e1590b1_7, local_t2p_l13897_43fecd63ef_8, local_t2p_l13898_46586a4588_9, local_t2p_l13899_e8efe86412_10) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_d1222f9e6f"
    with state._heap.frame(state, (local_t2p_l13889_b0031b06d5_0, local_t2p_l13890_c15c2d2e24_1, local_t2p_l13891_e3616de68c_2, local_t2p_l13892_77c9b09606_3, local_t2p_l13893_35173c5cf7_4, local_t2p_l13894_e7f483de50_5, local_t2p_l13895_e2c310aac6_6, local_t2p_l13896_417e1590b1_7, local_t2p_l13897_43fecd63ef_8, local_t2p_l13898_46586a4588_9, local_t2p_l13899_e8efe86412_10,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_12 = local_t2p_l13889_b0031b06d5_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l13890_c15c2d2e24_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l13891_e3616de68c_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l13892_77c9b09606_3.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l13893_35173c5cf7_4.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l13894_e7f483de50_5.get()
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l13895_e2c310aac6_6.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l13896_417e1590b1_7.get()
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l13897_43fecd63ef_8.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l13898_46586a4588_9.get()
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l13899_e8efe86412_10.get()
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = _Vector([], 0)
                        local_t2p_l13900_713f773230_35 = _roots.bind(_Cell(value_35))
                    finally:
                        _roots.heap.poll()
                    value_37 = _roots.keep(local_t2p_l13900_713f773230_35)
                    value_38 = _roots.keep(value_37)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(False)
                _roots.operands[-1].append(value_40)
                value_41 = fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0(state, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_39, value_40)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7c13755920(state, local_t2p_l13901_74cb1629a0_0, local_t2p_l13902_82824f7130_1, local_t2p_l13903_ee01e28731_2, local_t2p_l13904_5e375af47c_3, local_t2p_l13905_d4e424645a_4, local_t2p_l13906_e833d8d5b6_5, local_t2p_l13907_6a7b3ae43c_6, local_t2p_l13908_66b31f4a6d_7, local_t2p_l13909_249681becd_8, local_t2p_l13910_ced7b1413d_9, local_t2p_l13911_439cc79a38_10, local_t2p_l13912_5b44858601_11, local_t2p_l13913_bee5dd1b14_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7c13755920"
    with state._heap.frame(state, (local_t2p_l13901_74cb1629a0_0, local_t2p_l13902_82824f7130_1, local_t2p_l13903_ee01e28731_2, local_t2p_l13904_5e375af47c_3, local_t2p_l13905_d4e424645a_4, local_t2p_l13906_e833d8d5b6_5, local_t2p_l13907_6a7b3ae43c_6, local_t2p_l13908_66b31f4a6d_7, local_t2p_l13909_249681becd_8, local_t2p_l13910_ced7b1413d_9, local_t2p_l13911_439cc79a38_10, local_t2p_l13912_5b44858601_11, local_t2p_l13913_bee5dd1b14_12,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13901_74cb1629a0_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l13902_82824f7130_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l13903_ee01e28731_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l13904_5e375af47c_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l13905_d4e424645a_4.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l13906_e833d8d5b6_5.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l13907_6a7b3ae43c_6.get()
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l13908_66b31f4a6d_7.get()
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l13909_249681becd_8.get()
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l13910_ced7b1413d_9.get()
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l13911_439cc79a38_10.get()
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l13912_5b44858601_11.get()
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l13914_0015d9b2a3_39 = _roots.bind(_Cell(value_39))
                    finally:
                        _roots.heap.poll()
                    value_41 = _roots.keep(local_t2p_l13914_0015d9b2a3_39)
                    value_42 = _roots.keep(value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l13913_bee5dd1b14_12.get()
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_43, value_45)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0 = False
def fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0(state, local_t2p_l13915_41038804c8_0, local_t2p_l13916_6b1d8905cf_1, local_t2p_l13917_d04b4fdaa3_2, local_t2p_l13918_b3776c44ad_3, local_t2p_l13919_63bdc196f6_4, local_t2p_l13920_b58cad3c17_5, local_t2p_l13921_c067921093_6, local_t2p_l13922_2ee32ec90c_7, local_t2p_l13923_187699ec8d_8, local_t2p_l13924_c0dd5f07e2_9, local_t2p_l13925_3f4afa16ab_10, local_t2p_l13926_df63676a82_11, local_t2p_l13927_fe77837865_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0"
    global _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0, unit_41a0f735a912, unit_edcfcb5b6843, unit_f65b274fe43f
    if not _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_f65b274fe43f
        _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9164_4a885da2e0 = True
    with state._heap.frame(state, (local_t2p_l13915_41038804c8_0, local_t2p_l13916_6b1d8905cf_1, local_t2p_l13917_d04b4fdaa3_2, local_t2p_l13918_b3776c44ad_3, local_t2p_l13919_63bdc196f6_4, local_t2p_l13920_b58cad3c17_5, local_t2p_l13921_c067921093_6, local_t2p_l13922_2ee32ec90c_7, local_t2p_l13923_187699ec8d_8, local_t2p_l13924_c0dd5f07e2_9, local_t2p_l13925_3f4afa16ab_10, local_t2p_l13926_df63676a82_11, local_t2p_l13927_fe77837865_12,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l13928_2ec4367e87_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l13928_2ec4367e87_14)
                    value_17 = _roots.keep(value_16)
                local_t2p_l13929_e0fc926fd6_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l13930_7bdb89378f_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l13930_7bdb89378f_19)
                    value_22 = _roots.keep(value_21)
                local_t2p_l13931_21b80c38e2_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_24 = _Vector([], 0)
                        local_t2p_l13932_88242b6a68_24 = _roots.bind(_Cell(value_24))
                    finally:
                        _roots.heap.poll()
                    value_26 = _roots.keep(local_t2p_l13932_88242b6a68_24)
                    value_27 = _roots.keep(value_26)
                local_t2p_l13933_d335c8f1e9_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_29 = _Vector([], 0)
                        local_t2p_l13934_b8cb1a7f4b_29 = _roots.bind(_Cell(value_29))
                    finally:
                        _roots.heap.poll()
                    value_31 = _roots.keep(local_t2p_l13934_b8cb1a7f4b_29)
                    value_32 = _roots.keep(value_31)
                local_t2p_l13935_ed1a641b6f_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l13936_94d331eb2e_34 = _roots.bind(_Cell(value_34))
                    finally:
                        _roots.heap.poll()
                    value_36 = _roots.keep(local_t2p_l13936_94d331eb2e_34)
                    value_37 = _roots.keep(value_36)
                local_t2p_l13937_d9b53e2a55_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l13923_187699ec8d_8.get()
                        value_40 = unit_f65b274fe43f.fn_t2p_rt_node_process_ts_jsNodePlatform_11_ffbdaf646d(state)
                        value_41 = local_t2p_l13933_d335c8f1e9_27.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        def value_43(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5(state, capture0, _Cell(argument1))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                return value_43(value_45)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5), (state, capture0,))
                        value_46 = _roots.keep(value_43(value_42))
                        value_47 = local_t2p_l13915_41038804c8_0.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l13935_ed1a641b6f_32.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        def value_52(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_53 = capture0.get()
                                value_54 = _storage._copy_37f69ecb266d05(value_53, True)
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _Cell(value_56)
                                return value_52(value_55, value_57)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0), (state, capture0, capture1,))
                        value_58 = _roots.keep(value_52(value_49, value_51))
                        value_59 = local_t2p_l13933_d335c8f1e9_27.get()
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        def value_61(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410(state, capture0, _Cell(argument1))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                return value_61(value_63)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410), (state, capture0,))
                        value_64 = _roots.keep(value_61(value_60))
                        def value_65():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0(state, _Cell(argument0))
                            def clone():
                                return value_65()
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0), (state, ))
                        value_66 = _roots.keep(value_65())
                        value_67 = local_t2p_l13933_d335c8f1e9_27.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        def value_69(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd(state, capture0, _Cell(argument1))
                            def clone():
                                value_70 = capture0.get()
                                value_71 = _Cell(value_70)
                                return value_69(value_71)
                            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd), (state, capture0,))
                        value_72 = _roots.keep(value_69(value_68))
                        value_73 = _roots.keep(unit_edcfcb5b6843.Type_t2p_rt_electron_main_ts_JsMainHost_2591__5c912e3f1f(value_39, value_40, value_46, value_58, value_64, value_66, value_72))
                        local_t2p_l13938_3b344b613f_73 = _roots.bind(_Cell(value_73))
                    value_75 = _roots.keep(local_t2p_l13938_3b344b613f_73)
                    value_76 = _roots.keep(value_75)
                local_t2p_l13939_3e8bdb51ce_76 = _roots.bind(_Cell(value_76))
            with _roots.heap.statement_context:
                value_78 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_80 = local_t2p_l13915_41038804c8_0.get()
                            _roots.operands[-1].append(value_80)
                            value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                            _roots.operands[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _roots.operands[-1].append(value_82)
                            value_83 = local_t2p_l13916_6b1d8905cf_1.get()
                            _roots.operands[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = local_t2p_l13924_c0dd5f07e2_9.get()
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = local_t2p_l13925_3f4afa16ab_10.get()
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = local_t2p_l13917_d04b4fdaa3_2.get()
                            _roots.operands[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _roots.operands[-1].append(value_90)
                            value_91 = local_t2p_l13918_b3776c44ad_3.get()
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = local_t2p_l13919_63bdc196f6_4.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = local_t2p_l13920_b58cad3c17_5.get()
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = local_t2p_l13921_c067921093_6.get()
                            value_98 = _Cell(value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = local_t2p_l13922_2ee32ec90c_7.get()
                            value_100 = _Cell(value_99)
                            _roots.operands[-1].append(value_100)
                            value_101 = local_t2p_l13929_e0fc926fd6_17.get()
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _roots.operands[-1].append(value_102)
                            value_103 = local_t2p_l13931_21b80c38e2_22.get()
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = local_t2p_l13933_d335c8f1e9_27.get()
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = local_t2p_l13935_ed1a641b6f_32.get()
                            _roots.operands[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = local_t2p_l13937_d9b53e2a55_37.get()
                            _roots.operands[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _roots.operands[-1].append(value_110)
                            value_111 = local_t2p_l13939_3e8bdb51ce_76.get()
                            _roots.operands[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _roots.operands[-1].append(value_112)
                            def value_113(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                                def invoke(argument12):
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                                def clone():
                                    value_114 = capture0.get()
                                    value_115 = _Cell(value_114)
                                    value_116 = capture1.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = capture2.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = capture3.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = capture4.get()
                                    value_123 = _Cell(value_122)
                                    value_124 = capture5.get()
                                    value_125 = _Cell(value_124)
                                    value_126 = capture6.get()
                                    value_127 = _Cell(value_126)
                                    value_128 = capture7.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = capture8.get()
                                    value_131 = _Cell(value_130)
                                    value_132 = capture9.get()
                                    value_133 = _Cell(value_132)
                                    value_134 = capture10.get()
                                    value_135 = _Cell(value_134)
                                    value_136 = capture11.get()
                                    value_137 = _Cell(value_136)
                                    return value_113(value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                            value_138 = _roots.keep(value_113(value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112))
                            value_139 = _Cell(value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = local_t2p_l13929_e0fc926fd6_17.get()
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _roots.operands[-1].append(value_141)
                            value_142 = local_t2p_l13935_ed1a641b6f_32.get()
                            _roots.operands[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _roots.operands[-1].append(value_143)
                            value_144 = local_t2p_l13937_d9b53e2a55_37.get()
                            _roots.operands[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _roots.operands[-1].append(value_145)
                            def value_146(capture0, capture1, capture2):
                                def invoke():
                                    return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916(state, capture0, capture1, capture2)
                                def clone():
                                    value_147 = capture0.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = capture1.get()
                                    value_150 = _Cell(value_149)
                                    value_151 = capture2.get()
                                    value_152 = _Cell(value_151)
                                    return value_146(value_148, value_150, value_152)
                                return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916), (state, capture0, capture1, capture2,))
                            value_153 = _roots.keep(value_146(value_141, value_143, value_145))
                            value_154 = _Cell(value_153)
                            _roots.operands[-1].append(value_154)
                            value_155 = local_t2p_l13926_df63676a82_11.get()
                            _roots.operands[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _roots.operands[-1].append(value_156)
                            value_157 = local_t2p_l13927_fe77837865_12.get()
                            value_158 = _Cell(value_157)
                            _roots.operands[-1].append(value_158)
                            value_159 = fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f(state, value_82, value_84, value_86, value_88, value_139, value_154, value_156, value_158)
                    except _Thrown as value_79:
                        raise
                except BaseException as value_79:
                    value_78 = value_79
                if not isinstance(value_78, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_78):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l13940_46e22a01b5_159 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_161 = local_t2p_l13940_46e22a01b5_159
                                            value_162 = local_t2p_l13931_21b80c38e2_22.get()
                                            if value_162 is None:
                                                raise PortableFault(1, None)
                                            value_163 = value_162.get()
                                            value_164 = len(value_163.cells)
                                            value_165 = int(value_164) & ((1 << 64) - 1)
                                            value_166 = float(value_165)
                                            value_167 = value_161 < value_166
                                            value_168 = value_167
                                        finally:
                                            _roots.heap.poll()
                                        if not value_168:
                                            break
                                        try:
                                            def value_169():
                                                nonlocal local_t2p_l13940_46e22a01b5_159
                                                with _roots.heap.statement_context:
                                                    value_170 = local_t2p_l13931_21b80c38e2_22.get()
                                                    _roots.operands[-1].append(value_170)
                                                    if value_170 is None:
                                                        raise PortableFault(1, None)
                                                    value_171 = value_170.get()
                                                    _roots.operands[-1].append(value_171)
                                                    value_172 = local_t2p_l13940_46e22a01b5_159
                                                    value_173 = _roots.keep(value_172)
                                                    if math.isnan(value_173):
                                                        value_173 = 0
                                                    elif math.isinf(value_173):
                                                        value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                                    else:
                                                        value_173 = int(value_173)
                                                    value_174 = int(value_173) & ((1 << 64) - 1)
                                                    if value_174 < 0 or value_174 >= len(value_171.cells):
                                                        raise PortableFault(1, None)
                                                    value_175 = value_171.cells[value_174].get()
                                                    _roots.operands[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _roots.operands[-1].append(value_176)
                                                    value_177 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_176)
                                            value_169()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_178():
                                                nonlocal local_t2p_l13940_46e22a01b5_159
                                                try:
                                                    value_179 = local_t2p_l13940_46e22a01b5_159
                                                    value_180 = value_179 + 1.0
                                                    local_t2p_l13940_46e22a01b5_159 = value_180
                                                finally:
                                                    _roots.heap.poll()
                                            value_178()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l13941_997174b3ce_180 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_182 = local_t2p_l13941_997174b3ce_180
                                            value_183 = local_t2p_l13929_e0fc926fd6_17.get()
                                            if value_183 is None:
                                                raise PortableFault(1, None)
                                            value_184 = value_183.get()
                                            value_185 = len(value_184.cells)
                                            value_186 = int(value_185) & ((1 << 64) - 1)
                                            value_187 = float(value_186)
                                            value_188 = value_182 < value_187
                                            value_189 = value_188
                                        finally:
                                            _roots.heap.poll()
                                        if not value_189:
                                            break
                                        try:
                                            def value_190():
                                                nonlocal local_t2p_l13941_997174b3ce_180
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l13929_e0fc926fd6_17.get()
                                                    _roots.operands[-1].append(value_191)
                                                    if value_191 is None:
                                                        raise PortableFault(1, None)
                                                    value_192 = value_191.get()
                                                    _roots.operands[-1].append(value_192)
                                                    value_193 = local_t2p_l13941_997174b3ce_180
                                                    value_194 = _roots.keep(value_193)
                                                    if math.isnan(value_194):
                                                        value_194 = 0
                                                    elif math.isinf(value_194):
                                                        value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                                                    else:
                                                        value_194 = int(value_194)
                                                    value_195 = int(value_194) & ((1 << 64) - 1)
                                                    if value_195 < 0 or value_195 >= len(value_192.cells):
                                                        raise PortableFault(1, None)
                                                    value_196 = value_192.cells[value_195].get()
                                                    _roots.operands[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _roots.operands[-1].append(value_197)
                                                    value_198 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainRe_46f0bcd694(state, value_197)
                                            value_190()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_199():
                                                nonlocal local_t2p_l13941_997174b3ce_180
                                                try:
                                                    value_200 = local_t2p_l13941_997174b3ce_180
                                                    value_201 = value_200 + 1.0
                                                    local_t2p_l13941_997174b3ce_180 = value_201
                                                finally:
                                                    _roots.heap.poll()
                                            value_199()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f = False
def fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f(state, local_t2p_l13942_1aaebcafd2_0, local_t2p_l13943_f1e087d449_1, local_t2p_l13944_b7dd31ae16_2, local_t2p_l13945_d0570d292f_3, local_t2p_l13946_b3be6f48d7_4, local_t2p_l13947_a9dcf51f6b_5, local_t2p_l13948_8a4eb23468_6, local_t2p_l13949_c3ba17143a_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f"
    global _linked_fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f, unit_1fd1babd2492, unit_73e301235121, unit_b534c5afe96c, unit_c5355aa02fa6, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_replay_ts_replay_13714____56bf92ee8f = True
    with state._heap.frame(state, (local_t2p_l13942_1aaebcafd2_0, local_t2p_l13943_f1e087d449_1, local_t2p_l13944_b7dd31ae16_2, local_t2p_l13945_d0570d292f_3, local_t2p_l13946_b3be6f48d7_4, local_t2p_l13947_a9dcf51f6b_5, local_t2p_l13948_8a4eb23468_6, local_t2p_l13949_c3ba17143a_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = local_t2p_l13942_1aaebcafd2_0.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell(value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l13944_b7dd31ae16_2.get()
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = local_t2p_l13946_b3be6f48d7_4.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l13948_8a4eb23468_6.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l13949_c3ba17143a_7.get()
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                def value_22(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                                    def clone():
                                        value_23 = capture0.get()
                                        value_24 = _storage._copy_37f69ecb266d05(value_23, True)
                                        value_25 = _Cell(value_24)
                                        value_26 = capture1.get()
                                        value_27 = _Cell(value_26)
                                        value_28 = capture2.get()
                                        value_29 = value_28.clone() if value_28 is not None else None
                                        value_30 = _Cell(value_29)
                                        value_31 = capture3.get()
                                        value_32 = _Cell(value_31)
                                        value_33 = capture4.get()
                                        value_34 = _Cell(value_33)
                                        return value_22(value_25, value_27, value_30, value_32, value_34)
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_35 = _roots.keep(value_22(value_13, value_15, value_17, value_19, value_21))
                                local_t2p_l13950_4514f52ffb_35 = _roots.bind(_Cell(value_35))
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l13942_1aaebcafd2_0.get()
                                _roots.operands[-1].append(value_37)
                                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = local_t2p_l13943_f1e087d449_1.get()
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = local_t2p_l13944_b7dd31ae16_2.get()
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                def value_44():
                                    def invoke(argument0):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe(state, _Cell(argument0))
                                    def clone():
                                        return value_44()
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe), (state, ))
                                value_45 = _roots.keep(value_44())
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l13945_d0570d292f_3.get()
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                def value_49(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_3687ccf9cc(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_50 = capture0.get()
                                        value_51 = _Cell(value_50)
                                        return value_49(value_51)
                                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_3687ccf9cc, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_3687ccf9cc), (state, capture0,))
                                value_52 = _roots.keep(value_49(value_48))
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = local_t2p_l13950_4514f52ffb_35.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _roots.operands[-1].append(value_55)
                                value_56 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_0d730a36e3(state, value_39, value_41, value_43, value_46, value_53, value_55)
                                _roots.operands[-1].append(value_56)
                                local_t2p_l13951_5185c5f238_56 = _roots.bind(_Cell(value_56))
                            with _roots.heap.statement_context:
                                value_58 = _roots.keep(None)
                                try:
                                    try:
                                        def value_60():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_61 = local_t2p_l13951_5185c5f238_56.get()
                                                    _roots.operands[-1].append(value_61)
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    _roots.operands[-1].append(value_62)
                                                    value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                                    _roots.operands[-1].append(value_63)
                                                    if value_63 is None:
                                                        raise PortableFault(1, None)
                                                    value_64 = value_63.get()
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = (value_64._fields[13].get() if value_64._addressed & (1 << 13) else value_64._fields[13])
                                                    _roots.operands[-1].append(value_65)
                                                    value_66 = _Cell(value_65)
                                                    _roots.operands[-1].append(value_66)
                                                    value_67 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_7efdd57287(state, value_66)
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        with _roots.heap.statement_context:
                                                            value_68 = local_t2p_l13951_5185c5f238_56.get()
                                                            _roots.operands[-1].append(value_68)
                                                            value_69 = _Cell(value_68)
                                                            _roots.operands[-1].append(value_69)
                                                            value_70 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0035f26d1(state, value_69)
                                                            value_71 = value_70
                                                        if not value_71:
                                                            break
                                                        try:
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
                                                with _roots.heap.statement_context:
                                                    value_72 = local_t2p_l13951_5185c5f238_56.get()
                                                    _roots.operands[-1].append(value_72)
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    _roots.operands[-1].append(value_73)
                                                    value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                                    _roots.operands[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _roots.operands[-1].append(value_75)
                                                    value_76 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_655b9f0c70(state, value_75)
                                                    _roots.operands[-1].append(value_76)
                                                    local_t2p_l13952_5ba1326639_76 = _roots.bind(_Cell(value_76))
                                                with _roots.heap.statement_context:
                                                    value_78 = local_t2p_l13952_5ba1326639_76.get()
                                                    _roots.operands[-1].append(value_78)
                                                    if value_78 is None:
                                                        raise PortableFault(1, None)
                                                    value_79 = value_78.invoke()
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l13947_a9dcf51f6b_5.get()
                                                    _roots.operands[-1].append(value_80)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.invoke()
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l13951_5185c5f238_56.get()
                                                    _roots.operands[-1].append(value_82)
                                                    value_83 = _Cell(value_82)
                                                    _roots.operands[-1].append(value_83)
                                                    value_84 = local_t2p_l13947_a9dcf51f6b_5.get()
                                                    _roots.operands[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = local_t2p_l13952_5ba1326639_76.get()
                                                    _roots.operands[-1].append(value_86)
                                                    value_87 = _Cell(value_86)
                                                    _roots.operands[-1].append(value_87)
                                                    value_88 = fn_t2p_rt_browser_replay_ts_documentClicks__a5dba7b7db(state, value_83, value_85, value_87)
                                                with _roots.heap.statement_context:
                                                    value_89 = _roots.keep("t2p-browser-replay: original source initialization completed; native rendering is not qualified")
                                                    sys.stdout.write(" ".join([value_89]) + "\n")
                                                with _roots.heap.statement_context:
                                                    value_90 = _roots.keep("t2p-browser-replay: document nodes")
                                                    value_91 = local_t2p_l13951_5185c5f238_56.get()
                                                    _roots.operands[-1].append(value_91)
                                                    if value_91 is None:
                                                        raise PortableFault(1, None)
                                                    value_92 = value_91.get()
                                                    _roots.operands[-1].append(value_92)
                                                    value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                                                    _roots.operands[-1].append(value_93)
                                                    if value_93 is None:
                                                        raise PortableFault(1, None)
                                                    value_94 = value_93.get()
                                                    _roots.operands[-1].append(value_94)
                                                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                    _roots.operands[-1].append(value_95)
                                                    if value_95 is None:
                                                        raise PortableFault(1, None)
                                                    value_96 = value_95.get()
                                                    _roots.operands[-1].append(value_96)
                                                    value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                                                    _roots.operands[-1].append(value_97)
                                                    if value_97 is None:
                                                        raise PortableFault(1, None)
                                                    value_98 = value_97.get()
                                                    _roots.operands[-1].append(value_98)
                                                    value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                                    _roots.operands[-1].append(value_99)
                                                    if value_99 is None:
                                                        raise PortableFault(1, None)
                                                    value_100 = value_99.get()
                                                    _roots.operands[-1].append(value_100)
                                                    value_101 = _roots.keep(len(value_100.cells))
                                                    value_102 = int(value_101) & ((1 << 64) - 1)
                                                    value_103 = float(value_102)
                                                    value_104 = _roots.keep(_t2p_float_text(value_103, 64, "Decimal"))
                                                    sys.stdout.write(" ".join([value_90, value_104]) + "\n")
                                        value_60()
                                    except _Thrown as value_59:
                                        raise
                                except BaseException as value_59:
                                    value_58 = value_59
                                if not isinstance(value_58, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_58):
                                            def value_105():
                                                with _roots.heap.statement_context:
                                                    value_106 = local_t2p_l13951_5185c5f238_56.get()
                                                    _roots.operands[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _roots.operands[-1].append(value_107)
                                                    value_108 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_7ffd9f5a41(state, value_107)
                                            value_105()
                                    except BaseException as value_59:
                                        value_58 = value_59
                                if value_58 is not None:
                                    raise value_58
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l13953_9976db1916_108 = _roots.bind(_Cell(value_10.value))
                                with _roots.heap.statement_context:
                                    value_110 = local_t2p_l13953_9976db1916_108.get()
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _roots.operands[-1].append(value_112)
                                    value_113 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_112)
                                    value_114 = "t2p: browser source exception: " + value_113
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_115)
                                    _roots.operands[-1].append(value_116)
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

def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_6caec5ba8f(state, local_t2p_l13954_4fefcec76a_0):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_6caec5ba8f"
    with state._heap.frame(state, (local_t2p_l13954_4fefcec76a_0,)) as _roots:
        try:
            try:
                value_2 = state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea.get()
                local_t2p_l13955_4a95af4b6e_2 = _roots.bind(_Cell(value_2))
            finally:
                _roots.heap.poll()
            try:
                value_4 = local_t2p_l13954_4fefcec76a_0.get()
                state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea.value = value_4
            finally:
                _roots.heap.poll()
            try:
                value_5 = local_t2p_l13955_4a95af4b6e_2.get()
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_5cf9891f55(state, local_t2p_l13956_1b0d35eba4_0, local_t2p_l13957_5971c15bf4_1, local_t2p_l13958_4c35da1611_2, local_t2p_l13959_4a4cb1b226_3) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_3_5cf9891f55"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l13956_1b0d35eba4_0, local_t2p_l13957_5971c15bf4_1, local_t2p_l13958_4c35da1611_2, local_t2p_l13959_4a4cb1b226_3, _leaf_result))

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_5_8f4e42fe48(state, local_t2p_l13960_3c7220949b_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_5_8f4e42fe48"
    with state._heap.frame(state, (local_t2p_l13960_3c7220949b_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_f96ad52611(state, local_t2p_l13961_9e3f13dd66_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_f96ad52611"
    with state._heap.frame(state, (local_t2p_l13961_9e3f13dd66_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_a1c3fd9eb6(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_a1c3fd9eb6"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_952aa9b44d(state, local_t2p_l13962_723899e78f_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_6_952aa9b44d"
    with state._heap.frame(state, (local_t2p_l13962_723899e78f_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_6444401e37(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_6444401e37"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c(state, local_t2p_l13963_02eb5ad7c6_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c = True
    with state._heap.frame(state, (local_t2p_l13963_02eb5ad7c6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13963_02eb5ad7c6_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = "t2p: Electron IPC host handler is not connected: " + value_4
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                _roots.operands[-1].append(value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e(state, local_t2p_l13964_3e92580aab_0, local_t2p_l13965_ee3b5e2e87_1, local_t2p_l13966_c8581bd813_2, local_t2p_l13967_a9d43c7a96_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e, unit_41a0f735a912, unit_59bd8e19b0fc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_65060bd97e = True
    with state._heap.frame(state, (local_t2p_l13964_3e92580aab_0, local_t2p_l13965_ee3b5e2e87_1, local_t2p_l13966_c8581bd813_2, local_t2p_l13967_a9d43c7a96_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13967_a9d43c7a96_3.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13965_ee3b5e2e87_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l13967_a9d43c7a96_3.get()
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                        value_19 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_18)
                        local_t2p_l13968_9db4c94643_19 = _roots.bind(_Cell(value_19))
                    finally:
                        _roots.heap.poll()
                    value_21 = _roots.keep(local_t2p_l13968_9db4c94643_19)
                    value_22 = _roots.keep(value_21)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_c3346d413c), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_11, value_13, value_23, value_26)
                _roots.operands[-1].append(value_27)
                local_t2p_l13969_5b95584350_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                value_29 = local_t2p_l13966_c8581bd813_2.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l13969_5b95584350_27.get()
                _roots.operands[-1].append(value_31)
                value_32 = _roots.keep(value_30.capacity)
                try:
                    value_30.cells.append(_Cell(value_31))
                    value_33 = _roots.keep(len(value_30.cells))
                    value_30.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_30.capacity != value_32:
                        value_30.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_34 = local_t2p_l13969_5b95584350_27.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l13964_3e92580aab_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_35, value_37)
            with _roots.heap.statement_context:
                value_39 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_39]) + "\n")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_2bfd5ccaed(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_2bfd5ccaed"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5(state, local_t2p_l13970_81cd8b0526_0, local_t2p_l13971_edb84c428f_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5, unit_1fd1babd2492, unit_73e301235121, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_37892ce1b5 = True
    with state._heap.frame(state, (local_t2p_l13970_81cd8b0526_0, local_t2p_l13971_edb84c428f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13971_edb84c428f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_0fb2b06b95(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l13971_edb84c428f_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("webPreferences")
                _roots.operands[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l13972_3099698f30_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l13972_3099698f30_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("nodeIntegration")
                _roots.operands[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l13973_4a778cf45c_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                value_19 = local_t2p_l13972_3099698f30_11.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("contextIsolation")
                _roots.operands[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_21, value_22)
                _roots.operands[-1].append(value_23)
                local_t2p_l13974_625f49bb60_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                value_25 = local_t2p_l13972_3099698f30_11.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("sandbox")
                _roots.operands[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l13975_084850ddc3_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l13972_3099698f30_11.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("webSecurity")
                _roots.operands[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                local_t2p_l13976_33f0f77d73_35 = _roots.bind(_Cell(value_35))
            with _roots.heap.statement_context:
                value_37 = local_t2p_l13973_4a778cf45c_17.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._read_tag_37f69ecb266d05(value_37, _roots.operands[-1])
                value_39 = value_38 != 2
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l13973_4a778cf45c_17.get()
                    _roots.operands[-1].append(value_41)
                    if value_41.tag != 2:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    value_40 = value_42
                value_43 = value_40
                if not value_40:
                    value_44 = local_t2p_l13974_625f49bb60_23.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._read_tag_37f69ecb266d05(value_44, _roots.operands[-1])
                    value_46 = value_45 != 2
                    value_43 = value_46
                value_47 = value_43
                if not value_43:
                    value_48 = local_t2p_l13974_625f49bb60_23.get()
                    _roots.operands[-1].append(value_48)
                    if value_48.tag != 2:
                        raise PortableFault(1, None)
                    value_49 = value_48._read(0)
                    value_50 = _roots.keep(not (value_49))
                    value_47 = value_50
                value_51 = value_47
                if not value_47:
                    value_52 = local_t2p_l13975_084850ddc3_29.get()
                    _roots.operands[-1].append(value_52)
                    value_53 = _storage._read_tag_37f69ecb266d05(value_52, _roots.operands[-1])
                    value_54 = value_53 != 2
                    value_51 = value_54
                value_55 = value_51
                if not value_51:
                    value_56 = local_t2p_l13975_084850ddc3_29.get()
                    _roots.operands[-1].append(value_56)
                    if value_56.tag != 2:
                        raise PortableFault(1, None)
                    value_57 = value_56._read(0)
                    value_58 = _roots.keep(not (value_57))
                    value_55 = value_58
                value_59 = value_55
                if not value_55:
                    value_60 = local_t2p_l13976_33f0f77d73_35.get()
                    _roots.operands[-1].append(value_60)
                    value_61 = _storage._read_tag_37f69ecb266d05(value_60, _roots.operands[-1])
                    value_62 = value_61 != 2
                    value_59 = value_62
                value_63 = value_59
                if not value_59:
                    value_64 = local_t2p_l13976_33f0f77d73_35.get()
                    _roots.operands[-1].append(value_64)
                    if value_64.tag != 2:
                        raise PortableFault(1, None)
                    value_65 = value_64._read(0)
                    value_66 = _roots.keep(not (value_65))
                    value_63 = value_66
                if value_63:
                    with _roots.heap.statement_context:
                        value_67 = _Cell("t2p: original main window preferences require their qualified isolation owner")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_67)
                        _roots.operands[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
                else:
                    pass
            with _roots.heap.statement_context:
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_69)
                local_t2p_l13977_65062333e8_69 = _roots.bind(_Cell(value_69))
            with _roots.heap.statement_context:
                value_71 = local_t2p_l13970_81cd8b0526_0.get()
                _roots.operands[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _roots.operands[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = local_t2p_l13977_65062333e8_69.get()
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        value_75 = local_t2p_l13971_edb84c428f_1.get()
                        value_76 = _storage._copy_37f69ecb266d05(value_75, False)
                        value_77 = Type_t2p_rt_browser_replay_ts_ReplayWindow_65_ed0f840b35(value_74, value_76, False)
                        local_t2p_l13978_3a59d1a4d8_77 = _roots.bind(_Cell(value_77))
                    finally:
                        _roots.heap.poll()
                    value_79 = _roots.keep(local_t2p_l13978_3a59d1a4d8_77)
                    value_80 = _roots.keep(value_79)
                value_81 = _roots.keep(value_72.capacity)
                try:
                    value_72.cells.append(_Cell(value_80))
                    value_82 = _roots.keep(len(value_72.cells))
                    value_72.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                    if value_72.capacity != value_81:
                        value_72.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_83 = local_t2p_l13977_65062333e8_69.get()
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0(state, local_t2p_l13979_75cbc59db3_0, local_t2p_l13980_50e500b43d_1, local_t2p_l13981_269a42cc08_2, local_t2p_l13982_2184822ea7_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0, unit_73e301235121, unit_8bbb157562b1, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_91f6498ee0 = True
    with state._heap.frame(state, (local_t2p_l13979_75cbc59db3_0, local_t2p_l13980_50e500b43d_1, local_t2p_l13981_269a42cc08_2, local_t2p_l13982_2184822ea7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13979_75cbc59db3_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("document")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("path")
                _roots.operands[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l13983_674a5999a3_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13983_674a5999a3_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                value_16 = value_15 != 4
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l13982_2184822ea7_3.get()
                    value_19 = local_t2p_l13983_674a5999a3_12.get()
                    _roots.operands[-1].append(value_19)
                    if value_19.tag != 4:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    value_21 = value_18 != value_20
                    value_17 = value_21
                if value_17:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: original main loadFile differs from the bound renderer document")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_24)
                local_t2p_l13984_d0071bea6f_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l13980_50e500b43d_1.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l13984_d0071bea6f_24.get()
                _roots.operands[-1].append(value_28)
                value_29 = _roots.keep(value_27.capacity)
                try:
                    value_27.cells.append(_Cell(value_28))
                    value_30 = _roots.keep(len(value_27.cells))
                    value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                    if value_27.capacity != value_29:
                        value_27.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_31 = local_t2p_l13984_d0071bea6f_24.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410(state, local_t2p_l13985_fe5074ec57_0, local_t2p_l13986_7aa6c755f7_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_337e7fe410 = True
    with state._heap.frame(state, (local_t2p_l13985_fe5074ec57_0, local_t2p_l13986_7aa6c755f7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = fn_t2p_rt_browser_replay_ts_clickHost_6371__8c8b41d4a5(state)
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l13985_fe5074ec57_0.get()
                    _roots.operands[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _roots.keep(len(value_6.cells))
                    value_8 = int(value_7) & ((1 << 64) - 1)
                    value_9 = float(value_8)
                    value_10 = value_9 == 1.0
                    value_4 = value_10
                value_11 = value_4
                if value_4:
                    value_12 = local_t2p_l13985_fe5074ec57_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _roots.keep(0.0)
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
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = local_t2p_l13986_7aa6c755f7_1.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _roots.operands[-1].append(value_23)
                    value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_20, value_23)
                    value_11 = value_24
                value_25 = value_11
                if value_11:
                    value_26 = local_t2p_l13985_fe5074ec57_0.get()
                    _roots.operands[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _roots.keep(0.0)
                    if math.isnan(value_28):
                        value_28 = 0
                    elif math.isinf(value_28):
                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                    else:
                        value_28 = int(value_28)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    if value_29 < 0 or value_29 >= len(value_27.cells):
                        raise PortableFault(1, None)
                    value_30 = value_27.cells[value_29].get()
                    _roots.operands[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                    value_33 = _roots.keep(not (value_32))
                    value_25 = value_33
                if value_25:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = _Cell("t2p: original main window presentation requires the native PCC-GUI owner")
                _roots.operands[-1].append(value_34)
                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_34)
                _roots.operands[-1].append(value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0(state, local_t2p_l13987_b0cad60073_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_12df191fb0 = True
    with state._heap.frame(state, (local_t2p_l13987_b0cad60073_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("t2p: original main window destruction requires the native PCC-GUI owner")
                _roots.operands[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd(state, local_t2p_l13988_b0aa7a7dd2_0, local_t2p_l13989_e26e5ea2d4_1) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd, unit_232313f05355, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef6e67f9fd = True
    with state._heap.frame(state, (local_t2p_l13988_b0aa7a7dd2_0, local_t2p_l13989_e26e5ea2d4_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13990_0cd0d5e5c1_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l13990_0cd0d5e5c1_2
                            value_5 = local_t2p_l13988_b0aa7a7dd2_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l13988_b0aa7a7dd2_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l13990_0cd0d5e5c1_2
                                value_15 = _roots.keep(value_14)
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
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                _roots.operands[-1].append(value_19)
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l13989_e26e5ea2d4_1.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_21, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l13988_b0aa7a7dd2_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = local_t2p_l13990_0cd0d5e5c1_2
                                        value_29 = value_28
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_30 >= len(value_27.cells):
                                            raise PortableFault(1, None)
                                        value_31 = value_27.cells[value_30].get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        return value_33
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l13990_0cd0d5e5c1_2
                                value_35 = value_34 + 1.0
                                local_t2p_l13990_0cd0d5e5c1_2 = value_35
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_36 = _Cell("t2p: main window handle is not owned by this replay")
                _roots.operands[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                _roots.operands[-1].append(value_37)
            try:
                return True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5(state, local_t2p_l13991_a5b4454602_0, local_t2p_l13992_9aa9b20f8c_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5 = True
    with state._heap.frame(state, (local_t2p_l13991_a5b4454602_0, local_t2p_l13992_9aa9b20f8c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f(state, local_t2p_l13993_71ee3c6e6b_0, local_t2p_l13994_b16a4c2d43_1, local_t2p_l13995_baee01c9eb_2):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f = True
    with state._heap.frame(state, (local_t2p_l13993_71ee3c6e6b_0, local_t2p_l13994_b16a4c2d43_1, local_t2p_l13995_baee01c9eb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13993_71ee3c6e6b_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13995_baee01c9eb_2.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(0.0)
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
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _roots.keep(value_5.capacity)
                try:
                    value_5.cells.append(_Cell(value_11))
                    value_13 = _roots.keep(len(value_5.cells))
                    value_5.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_5.capacity != value_12:
                        value_5.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e(state, local_t2p_l13996_09a77ca6d0_0, local_t2p_l13997_71e6ed7c4f_1, local_t2p_l13998_e1b1464997_2, local_t2p_l13999_3690ccfc4b_3, local_t2p_l14000_f45c552edd_4, local_t2p_l14001_e6473092e0_5, local_t2p_l14002_55bdbc0c4c_6):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e, unit_232313f05355, unit_51fda80c043a, unit_894a00b7c76c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e = True
    with state._heap.frame(state, (local_t2p_l13996_09a77ca6d0_0, local_t2p_l13997_71e6ed7c4f_1, local_t2p_l13998_e1b1464997_2, local_t2p_l13999_3690ccfc4b_3, local_t2p_l14000_f45c552edd_4, local_t2p_l14001_e6473092e0_5, local_t2p_l14002_55bdbc0c4c_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14002_55bdbc0c4c_6.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13997_71e6ed7c4f_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l13998_e1b1464997_2.get()
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_16], 1))
                        local_t2p_l14003_68aa9eaf79_17 = _roots.bind(_Cell(value_17))
                    value_19 = _roots.keep(local_t2p_l14003_68aa9eaf79_17)
                    value_20 = _roots.keep(value_19)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_10, value_12, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l14004_bcd9483298_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("original application operations not linked")
                _roots.operands[-1].append(value_28)
                value_29 = state.global_t2p_rt_browser_replay_ts_operationKeys_5_cae38a8986.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(False)
                _roots.operands[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_27, value_28, value_30, value_31)
                _roots.operands[-1].append(value_32)
                local_t2p_l14005_a0fd6d17ca_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                value_34 = state.global_t2p_rt_browser_replay_ts_installOperatio_6af78ff173.get()
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l14005_a0fd6d17ca_32.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[-1].append(value_36)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_37 = value_34.invoke(value_36)
            with _roots.heap.statement_context:
                value_38 = state.global_t2p_rt_browser_replay_ts_bindHostService_e60b1e40ea.get()
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l14005_a0fd6d17ca_32.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_41 = value_38.invoke(value_40)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14006_9f47459ff9_41 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_43 = local_t2p_l14006_9f47459ff9_41
                            value_44 = state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b.get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = len(value_45.cells)
                            value_47 = int(value_46) & ((1 << 64) - 1)
                            value_48 = float(value_47)
                            value_49 = value_43 < value_48
                            value_50 = value_49
                        finally:
                            _roots.heap.poll()
                        if not value_50:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l14005_a0fd6d17ca_32.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b.get()
                                _roots.operands[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = local_t2p_l14006_9f47459ff9_41
                                value_57 = _roots.keep(value_56)
                                if math.isnan(value_57):
                                    value_57 = 0
                                elif math.isinf(value_57):
                                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                else:
                                    value_57 = int(value_57)
                                value_58 = int(value_57) & ((1 << 64) - 1)
                                if value_58 < 0 or value_58 >= len(value_55.cells):
                                    raise PortableFault(1, None)
                                value_59 = value_55.cells[value_58].get()
                                _roots.operands[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_53, value_62)
                                value_64 = _roots.keep(not (value_63))
                                if value_64:
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l14000_f45c552edd_4.get()
                                        _roots.operands[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _roots.operands[-1].append(value_66)
                                        value_67 = state.global_t2p_rt_browser_replay_ts_serviceChannels_727e65aa6b.get()
                                        _roots.operands[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _roots.operands[-1].append(value_68)
                                        value_69 = local_t2p_l14006_9f47459ff9_41
                                        value_70 = _roots.keep(value_69)
                                        if math.isnan(value_70):
                                            value_70 = 0
                                        elif math.isinf(value_70):
                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                        else:
                                            value_70 = int(value_70)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                            raise PortableFault(1, None)
                                        value_72 = value_68.cells[value_71].get()
                                        _roots.operands[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _roots.operands[-1].append(value_73)
                                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                        value_75 = _roots.keep(value_66.capacity)
                                        try:
                                            value_66.cells.append(_Cell(value_74))
                                            value_76 = _roots.keep(len(value_66.cells))
                                            value_66.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                                            if value_66.capacity != value_75:
                                                value_66.owner = object()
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
                                value_77 = local_t2p_l14006_9f47459ff9_41
                                value_78 = value_77 + 1.0
                                local_t2p_l14006_9f47459ff9_41 = value_78
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_79 = local_t2p_l14001_e6473092e0_5.get()
                _roots.operands[-1].append(value_79)
                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l13996_09a77ca6d0_0.get()
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l14004_bcd9483298_22.get()
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l14005_a0fd6d17ca_32.get()
                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l14007_31f66e02ca_90 = _roots.bind(_Cell(value_90))
                    finally:
                        _roots.heap.poll()
                    value_92 = _roots.keep(local_t2p_l14007_31f66e02ca_90)
                    value_93 = _roots.keep(value_92)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_81, value_83, value_94)
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = _Cell("")
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(1.0)
                _roots.operands[-1].append(value_98)
                def value_99():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_99()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ae7904c0c5), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_97, value_98, value_101)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell("")
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(1.0)
                _roots.operands[-1].append(value_105)
                value_106 = local_t2p_l13999_3690ccfc4b_3.get()
                _roots.operands[-1].append(value_106)
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                def value_108(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_109 = capture0.get()
                        value_110 = _Cell(value_109)
                        return value_108(value_110)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_97a973e41f), (state, capture0,))
                value_111 = _roots.keep(value_108(value_107))
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_104, value_105, value_112)
                _roots.operands[-1].append(value_113)
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_96, value_103, value_114)
            with _roots.heap.statement_context:
                value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_116)
                _roots.operands[0].append(value_116)
                return value_116
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40(state, local_t2p_l14008_a8dac235d9_0, local_t2p_l14009_e18dc96cee_1, local_t2p_l14010_89e04df36e_2, local_t2p_l14011_0c3dac7ef0_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40:
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40 = True
    with state._heap.frame(state, (local_t2p_l14008_a8dac235d9_0, local_t2p_l14009_e18dc96cee_1, local_t2p_l14010_89e04df36e_2, local_t2p_l14011_0c3dac7ef0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14009_e18dc96cee_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14010_89e04df36e_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14008_a8dac235d9_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = _roots.keep(0.0)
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
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l14011_0c3dac7ef0_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainIn_f0d10bb285(state, value_6, value_8, value_16, value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2(state, local_t2p_l14012_28912c5529_0, local_t2p_l14013_7b3748e71e_1, local_t2p_l14014_231177bc32_2, local_t2p_l14015_86d515e82f_3, local_t2p_l14016_97e8544723_4, local_t2p_l14017_31d6f28354_5, local_t2p_l14018_ae147fd113_6, local_t2p_l14019_189cab5d69_7, local_t2p_l14020_a47ee304ff_8, local_t2p_l14021_02f3746b7f_9, local_t2p_l14022_5640af7287_10, local_t2p_l14023_2732669317_11, local_t2p_l14024_33faf90e33_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2, unit_41a0f735a912, unit_59bd8e19b0fc, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_edcfcb5b6843, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_f2318775e2 = True
    with state._heap.frame(state, (local_t2p_l14012_28912c5529_0, local_t2p_l14013_7b3748e71e_1, local_t2p_l14014_231177bc32_2, local_t2p_l14015_86d515e82f_3, local_t2p_l14016_97e8544723_4, local_t2p_l14017_31d6f28354_5, local_t2p_l14018_ae147fd113_6, local_t2p_l14019_189cab5d69_7, local_t2p_l14020_a47ee304ff_8, local_t2p_l14021_02f3746b7f_9, local_t2p_l14022_5640af7287_10, local_t2p_l14023_2732669317_11, local_t2p_l14024_33faf90e33_12,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14023_2732669317_11.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMain_9_bd86699cb2(state, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l14025_7a83b49c6b_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l14026_d30bc750dc_18 = _roots.bind(_Cell(value_18))
                    finally:
                        _roots.heap.poll()
                    value_20 = _roots.keep(local_t2p_l14026_d30bc750dc_18)
                    value_21 = _roots.keep(value_20)
                local_t2p_l14027_38bba5a2a6_21 = _roots.bind(_Cell(value_21))
            with _roots.heap.statement_context:
                value_23 = local_t2p_l14018_ae147fd113_6.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(value_24.capacity)
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = _roots.keep(len(value_24.cells))
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_28 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l14013_7b3748e71e_1.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1c029e5f61(state, value_29, value_31)
                _roots.operands[-1].append(value_32)
                local_t2p_l14028_25807f33b3_32 = _roots.bind(_Cell(value_32))
            with _roots.heap.statement_context:
                value_34 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l14014_231177bc32_2.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1c029e5f61(state, value_35, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l14029_b3c228cf91_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                value_40 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _roots.operands[-1].append(value_41)
                value_42 = (value_41._fields[5].get() if value_41._addressed & (1 << 5) else value_41._fields[5])
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l14015_86d515e82f_3.get()
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l14016_97e8544723_4.get()
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l14017_31d6f28354_5.get()
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l14022_5640af7287_10.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = local_t2p_l14027_38bba5a2a6_21.get()
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l14028_25807f33b3_32.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l14029_b3c228cf91_38.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _storage._copy_37f69ecb266d05(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture6.get()
                        value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                        value_77 = _Cell(value_76)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_74, value_77)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ebc1fd540e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_78 = _roots.keep(value_61(value_46, value_48, value_50, value_52, value_54, value_57, value_60))
                if value_44 is None:
                    raise PortableFault(1, None)
                value_79 = value_44.invoke(value_78)
                _roots.operands[-1].append(value_79)
            with _roots.heap.statement_context:
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l14022_5640af7287_10.get()
                _roots.operands[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _roots.operands[-1].append(value_82)
                value_83 = _roots.keep(len(value_82.cells))
                value_84 = int(value_83) & ((1 << 64) - 1)
                value_85 = float(value_84)
                value_86 = value_85 > 0.0
                if value_86:
                    with _roots.heap.statement_context:
                        value_87 = local_t2p_l14022_5640af7287_10.get()
                        _roots.operands[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _roots.keep(0.0)
                        if math.isnan(value_89):
                            value_89 = 0
                        elif math.isinf(value_89):
                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                        else:
                            value_89 = int(value_89)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        if value_90 < 0 or value_90 >= len(value_88.cells):
                            raise PortableFault(1, None)
                        value_91 = value_88.cells[value_90].get()
                        _roots.operands[-1].append(value_91)
                        value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                        _roots.operands[-1].append(value_92)
                        raise _Thrown("_exception_37f69ecb266d05", value_92, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_93 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_93)
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _roots.operands[-1].append(value_94)
                value_95 = (value_94._fields[8].get() if value_94._addressed & (1 << 8) else value_94._fields[8])
                _roots.operands[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _roots.operands[-1].append(value_96)
                value_97 = _roots.keep(len(value_96.cells))
                value_98 = int(value_97) & ((1 << 64) - 1)
                value_99 = float(value_98)
                value_100 = value_99 != 1.0
                value_101 = value_100
                if not value_100:
                    value_102 = local_t2p_l14020_a47ee304ff_8.get()
                    _roots.operands[-1].append(value_102)
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102.get()
                    _roots.operands[-1].append(value_103)
                    value_104 = _roots.keep(len(value_103.cells))
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    value_106 = float(value_105)
                    value_107 = value_106 != 1.0
                    value_101 = value_107
                value_108 = value_101
                if not value_101:
                    value_109 = local_t2p_l14021_02f3746b7f_9.get()
                    _roots.operands[-1].append(value_109)
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _roots.operands[-1].append(value_110)
                    value_111 = _roots.keep(len(value_110.cells))
                    value_112 = int(value_111) & ((1 << 64) - 1)
                    value_113 = float(value_112)
                    value_114 = value_113 != 1.0
                    value_108 = value_114
                value_115 = value_108
                if not value_108:
                    value_116 = local_t2p_l14025_7a83b49c6b_16.get()
                    _roots.operands[-1].append(value_116)
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _roots.operands[-1].append(value_117)
                    value_118 = (value_117._fields[6].get() if value_117._addressed & (1 << 6) else value_117._fields[6])
                    _roots.operands[-1].append(value_118)
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _roots.operands[-1].append(value_119)
                    value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                    _roots.operands[-1].append(value_120)
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120.get()
                    _roots.operands[-1].append(value_121)
                    value_122 = _roots.keep(len(value_121.cells))
                    value_123 = int(value_122) & ((1 << 64) - 1)
                    value_124 = float(value_123)
                    value_125 = value_124 == 0.0
                    value_115 = value_125
                if value_115:
                    with _roots.heap.statement_context:
                        value_126 = _Cell("t2p: original main did not register its window and IPC handlers")
                        _roots.operands[-1].append(value_126)
                        value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_126)
                        _roots.operands[-1].append(value_127)
                    with _roots.heap.statement_context:
                        raise _Return(None)
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14030_ee73fdfe2c_127 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_129 = local_t2p_l14030_ee73fdfe2c_127
                            value_130 = local_t2p_l14027_38bba5a2a6_21.get()
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130.get()
                            value_132 = len(value_131.cells)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            value_134 = float(value_133)
                            value_135 = value_129 < value_134
                            value_136 = value_135
                        finally:
                            _roots.heap.poll()
                        if not value_136:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_137 = local_t2p_l14025_7a83b49c6b_16.get()
                                _roots.operands[-1].append(value_137)
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                _roots.operands[-1].append(value_138)
                                value_139 = (value_138._fields[6].get() if value_138._addressed & (1 << 6) else value_138._fields[6])
                                _roots.operands[-1].append(value_139)
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139.get()
                                _roots.operands[-1].append(value_140)
                                value_141 = (value_140._fields[0].get() if value_140._addressed & (1 << 0) else value_140._fields[0])
                                _roots.operands[-1].append(value_141)
                                value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                                _roots.operands[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _roots.operands[-1].append(value_143)
                                value_144 = _Cell("removeHandler")
                                _roots.operands[-1].append(value_144)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_145 = local_t2p_l14027_38bba5a2a6_21.get()
                                        _roots.operands[-1].append(value_145)
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _roots.operands[-1].append(value_146)
                                        value_147 = local_t2p_l14030_ee73fdfe2c_127
                                        value_148 = _roots.keep(value_147)
                                        if math.isnan(value_148):
                                            value_148 = 0
                                        elif math.isinf(value_148):
                                            value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                        else:
                                            value_148 = int(value_148)
                                        value_149 = int(value_148) & ((1 << 64) - 1)
                                        if value_149 < 0 or value_149 >= len(value_146.cells):
                                            raise PortableFault(1, None)
                                        value_150 = value_146.cells[value_149].get()
                                        value_151 = _Cell(value_150)
                                        _roots.operands[-1].append(value_151)
                                        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_151)
                                        _roots.operands[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _roots.operands[-1].append(value_153)
                                        value_154 = _roots.keep(_Vector([value_153], 1))
                                        local_t2p_l14031_23e621b1bd_154 = _roots.bind(_Cell(value_154))
                                    value_156 = _roots.keep(local_t2p_l14031_23e621b1bd_154)
                                    value_157 = _roots.keep(value_156)
                                value_158 = _Cell(value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallMethod_73754____be6f5169f8(state, value_143, value_144, value_158)
                                _roots.operands[-1].append(value_159)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_160 = local_t2p_l14030_ee73fdfe2c_127
                                value_161 = value_160 + 1.0
                                local_t2p_l14030_ee73fdfe2c_127 = value_161
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_162 = local_t2p_l14025_7a83b49c6b_16.get()
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                value_164 = (value_163._fields[8].get() if value_163._addressed & (1 << 8) else value_163._fields[8])
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                value_166 = 0.0
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                if value_167 < 0 or value_167 >= len(value_165.cells):
                    raise PortableFault(1, None)
                value_168 = value_165.cells[value_167].get()
                local_t2p_l14032_1f2bc4be92_168 = _roots.bind(_Cell(value_168))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_170 = local_t2p_l14020_a47ee304ff_8.get()
                _roots.operands[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _roots.operands[-1].append(value_171)
                value_172 = _roots.keep(0.0)
                if math.isnan(value_172):
                    value_172 = 0
                elif math.isinf(value_172):
                    value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                else:
                    value_172 = int(value_172)
                value_173 = int(value_172) & ((1 << 64) - 1)
                if value_173 < 0 or value_173 >= len(value_171.cells):
                    raise PortableFault(1, None)
                value_174 = value_171.cells[value_173].get()
                _roots.operands[-1].append(value_174)
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174.get()
                _roots.operands[-1].append(value_175)
                value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                _roots.operands[-1].append(value_176)
                value_177 = _storage._copy_37f69ecb266d05(value_176, False)
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = _Cell("webPreferences")
                _roots.operands[-1].append(value_179)
                value_180 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_178, value_179)
                _roots.operands[-1].append(value_180)
                value_181 = _Cell(value_180)
                _roots.operands[-1].append(value_181)
                value_182 = _Cell("additionalArguments")
                _roots.operands[-1].append(value_182)
                value_183 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_181, value_182)
                _roots.operands[-1].append(value_183)
                local_t2p_l14033_62232919c9_183 = _roots.bind(_Cell(value_183))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_185 = _Vector([], 0)
                        local_t2p_l14034_5b2dce92b2_185 = _roots.bind(_Cell(value_185))
                    finally:
                        _roots.heap.poll()
                    value_187 = _roots.keep(local_t2p_l14034_5b2dce92b2_185)
                    value_188 = _roots.keep(value_187)
                local_t2p_l14035_570a090462_188 = _roots.bind(_Cell(value_188))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14036_990d3f0b1f_189 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_191 = local_t2p_l14036_990d3f0b1f_189
                            value_192 = local_t2p_l14033_62232919c9_183.get()
                            _roots.operands[-1].append(value_192)
                            value_193 = _storage._copy_37f69ecb266d05(value_192, False)
                            _roots.operands[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _roots.operands[-1].append(value_194)
                            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsArrayLength_52219____f98122f639(state, value_194)
                            value_196 = value_191 < value_195
                            value_197 = value_196
                        if not value_197:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_198 = local_t2p_l14033_62232919c9_183.get()
                                    _roots.operands[-1].append(value_198)
                                    value_199 = _storage._copy_37f69ecb266d05(value_198, False)
                                    _roots.operands[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _roots.operands[-1].append(value_200)
                                    value_201 = local_t2p_l14036_990d3f0b1f_189
                                    value_202 = _Cell(value_201)
                                    _roots.operands[-1].append(value_202)
                                    value_203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_200, value_202)
                                    _roots.operands[-1].append(value_203)
                                    local_t2p_l14037_f451428ccc_203 = _roots.bind(_Cell(value_203))
                                with _roots.heap.statement_context:
                                    value_205 = local_t2p_l14037_f451428ccc_203.get()
                                    _roots.operands[-1].append(value_205)
                                    value_206 = _storage._read_tag_37f69ecb266d05(value_205, _roots.operands[-1])
                                    value_207 = value_206 != 4
                                    if value_207:
                                        def value_208():
                                            nonlocal local_t2p_l14036_990d3f0b1f_189
                                            with _roots.heap.statement_context:
                                                value_209 = _Cell("t2p: original preload argument is not a string")
                                                _roots.operands[-1].append(value_209)
                                                value_210 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_209)
                                                _roots.operands[-1].append(value_210)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_208()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_211 = local_t2p_l14035_570a090462_188.get()
                                    _roots.operands[-1].append(value_211)
                                    if value_211 is None:
                                        raise PortableFault(1, None)
                                    value_212 = value_211.get()
                                    _roots.operands[-1].append(value_212)
                                    value_213 = local_t2p_l14037_f451428ccc_203.get()
                                    _roots.operands[-1].append(value_213)
                                    if value_213.tag != 4:
                                        raise PortableFault(1, None)
                                    value_214 = value_213._read(0)
                                    value_215 = _roots.keep(value_212.capacity)
                                    try:
                                        value_212.cells.append(_Cell(value_214))
                                        value_216 = _roots.keep(len(value_212.cells))
                                        value_212.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                                        if value_212.capacity != value_215:
                                            value_212.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_217 = local_t2p_l14036_990d3f0b1f_189
                                value_218 = value_217 + 1.0
                                local_t2p_l14036_990d3f0b1f_189 = value_218
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_219 = local_t2p_l14024_33faf90e33_12.get()
                _roots.operands[-1].append(value_219)
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                _roots.operands[-1].append(value_220)
                value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                _roots.operands[-1].append(value_221)
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221.get()
                _roots.operands[-1].append(value_222)
                value_223 = (value_222._fields[0].get() if value_222._addressed & (1 << 0) else value_222._fields[0])
                _roots.operands[-1].append(value_223)
                value_224 = _storage._copy_37f69ecb266d05(value_223, False)
                _roots.operands[-1].append(value_224)
                value_225 = _Cell(value_224)
                _roots.operands[-1].append(value_225)
                value_226 = local_t2p_l14035_570a090462_188.get()
                _roots.operands[-1].append(value_226)
                value_227 = _Cell(value_226)
                _roots.operands[-1].append(value_227)
                with _roots.heap.scope_context:
                    try:
                        value_228 = local_t2p_l14024_33faf90e33_12.get()
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228.get()
                        value_230 = (value_229._fields[3].get() if value_229._addressed & (1 << 3) else value_229._fields[3])
                        if value_230 is None:
                            raise PortableFault(1, None)
                        value_231 = value_230.get()
                        value_232 = (value_231._fields[6].get() if value_231._addressed & (1 << 6) else value_231._fields[6])
                        value_233 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_232)
                        local_t2p_l14038_1427da80e3_233 = _roots.bind(_Cell(value_233))
                    finally:
                        _roots.heap.poll()
                    value_235 = _roots.keep(local_t2p_l14038_1427da80e3_233)
                    value_236 = _roots.keep(value_235)
                value_237 = _Cell(value_236)
                _roots.operands[-1].append(value_237)
                value_238 = local_t2p_l14019_189cab5d69_7.get()
                _roots.operands[-1].append(value_238)
                value_239 = _Cell(value_238)
                _roots.operands[-1].append(value_239)
                value_240 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_240)
                value_241 = _Cell(value_240)
                _roots.operands[-1].append(value_241)
                value_242 = local_t2p_l14032_1f2bc4be92_168.get()
                _roots.operands[-1].append(value_242)
                value_243 = _Cell(value_242)
                _roots.operands[-1].append(value_243)
                def value_244(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_245 = capture0.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture1.get()
                        value_248 = _Cell(value_247)
                        value_249 = capture2.get()
                        value_250 = _Cell(value_249)
                        return value_244(value_246, value_248, value_250)
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_d349093f40), (state, capture0, capture1, capture2,))
                value_251 = _roots.keep(value_244(value_239, value_241, value_243))
                value_252 = _Cell(value_251)
                _roots.operands[-1].append(value_252)
                value_253 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_225, value_227, value_237, value_252)
                _roots.operands[-1].append(value_253)
                local_t2p_l14039_22b5471aff_253 = _roots.bind(_Cell(value_253))
            with _roots.heap.statement_context:
                value_255 = local_t2p_l14019_189cab5d69_7.get()
                _roots.operands[-1].append(value_255)
                if value_255 is None:
                    raise PortableFault(1, None)
                value_256 = value_255.get()
                _roots.operands[-1].append(value_256)
                value_257 = local_t2p_l14039_22b5471aff_253.get()
                _roots.operands[-1].append(value_257)
                value_258 = _roots.keep(value_256.capacity)
                try:
                    value_256.cells.append(_Cell(value_257))
                    value_259 = _roots.keep(len(value_256.cells))
                    value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
                    if value_256.capacity != value_258:
                        value_256.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_260 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_260)
                value_261 = _Cell(value_260)
                _roots.operands[-1].append(value_261)
                value_262 = local_t2p_l14032_1f2bc4be92_168.get()
                _roots.operands[-1].append(value_262)
                value_263 = _Cell(value_262)
                _roots.operands[-1].append(value_263)
                value_264 = local_t2p_l14039_22b5471aff_253.get()
                _roots.operands[-1].append(value_264)
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264.get()
                _roots.operands[-1].append(value_265)
                value_266 = (value_265._fields[3].get() if value_265._addressed & (1 << 3) else value_265._fields[3])
                _roots.operands[-1].append(value_266)
                value_267 = _Cell(value_266)
                _roots.operands[-1].append(value_267)
                value_268 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainAt_5ec9a9ed58(state, value_261, value_263, value_267)
            with _roots.heap.statement_context:
                value_269 = local_t2p_l14039_22b5471aff_253.get()
                _roots.operands[-1].append(value_269)
                value_270 = _Cell(value_269)
                _roots.operands[-1].append(value_270)
                value_271 = local_t2p_l14012_28912c5529_0.get()
                _roots.operands[-1].append(value_271)
                value_272 = _Cell(value_271)
                _roots.operands[-1].append(value_272)
                value_273 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_270, value_272)
            with _roots.heap.statement_context:
                value_274 = _roots.keep("t2p-browser-replay: original main IPC handlers installed")
                value_275 = local_t2p_l14025_7a83b49c6b_16.get()
                _roots.operands[-1].append(value_275)
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275.get()
                _roots.operands[-1].append(value_276)
                value_277 = (value_276._fields[6].get() if value_276._addressed & (1 << 6) else value_276._fields[6])
                _roots.operands[-1].append(value_277)
                if value_277 is None:
                    raise PortableFault(1, None)
                value_278 = value_277.get()
                _roots.operands[-1].append(value_278)
                value_279 = (value_278._fields[2].get() if value_278._addressed & (1 << 2) else value_278._fields[2])
                _roots.operands[-1].append(value_279)
                if value_279 is None:
                    raise PortableFault(1, None)
                value_280 = value_279.get()
                _roots.operands[-1].append(value_280)
                value_281 = _roots.keep(len(value_280.cells))
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = float(value_282)
                value_284 = _roots.keep(_t2p_float_text(value_283, 64, "Decimal"))
                sys.stdout.write(" ".join([value_274, value_284]) + "\n")
            with _roots.heap.statement_context:
                value_285 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_285]) + "\n")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916(state, local_t2p_l14040_17d30d3129_0, local_t2p_l14041_48fc686236_1, local_t2p_l14042_44f3613247_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916, unit_8bbb157562b1, unit_978244ecfe9e, unit_c790a5ee1f15
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_95026b9916 = True
    with state._heap.frame(state, (local_t2p_l14040_17d30d3129_0, local_t2p_l14041_48fc686236_1, local_t2p_l14042_44f3613247_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14040_17d30d3129_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 > 0.0
                if value_9:
                    with _roots.heap.statement_context:
                        while True:
                            with _roots.heap.statement_context:
                                value_10 = local_t2p_l14040_17d30d3129_0.get()
                                _roots.operands[-1].append(value_10)
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                _roots.operands[-1].append(value_11)
                                value_12 = _roots.keep(0.0)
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
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, value_17)
                                value_19 = value_18
                            if not value_19:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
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
                while True:
                    try:
                        value_21 = local_t2p_l14041_48fc686236_1.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = len(value_22.cells)
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = float(value_24)
                        value_26 = value_25 > 0.0
                        value_27 = value_26
                    finally:
                        _roots.heap.poll()
                    if not value_27:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l14041_48fc686236_1.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l14041_48fc686236_1.get()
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
                                local_t2p_l14043_5d146a4721_38 = _roots.bind(_Cell(value_38))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_40 = local_t2p_l14041_48fc686236_1.get()
                                _roots.operands[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _roots.operands[-1].append(value_41)
                                value_42 = _roots.keep(len(value_41.cells))
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                value_44 = value_43 > 0
                                if value_44:
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l14041_48fc686236_1.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = local_t2p_l14041_48fc686236_1.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _roots.keep(len(value_47.cells))
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = value_49 - 1
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_45.get()
                                        _roots.operands[-1].append(value_52)
                                        if value_51 < 0 or value_51 > len(value_52.cells):
                                            raise PortableFault(1, None)
                                        for value_53 in value_52.cells[value_51:]:
                                            value_53.clear()
                                        del value_52.cells[value_51:]
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l14043_5d146a4721_38.get()
                                _roots.operands[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                _roots.operands[-1].append(value_56)
                                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _roots.operands[-1].append(value_60)
                                with _roots.heap.scope_context:
                                    try:
                                        value_61 = _Vector([], 0)
                                        local_t2p_l14044_ca822ef100_61 = _roots.bind(_Cell(value_61))
                                    finally:
                                        _roots.heap.poll()
                                    value_63 = _roots.keep(local_t2p_l14044_ca822ef100_61)
                                    value_64 = _roots.keep(value_63)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_58, value_60, value_65)
                                _roots.operands[-1].append(value_66)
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
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
            with _roots.heap.statement_context:
                value_68 = local_t2p_l14042_44f3613247_2.get()
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = _roots.keep(len(value_69.cells))
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 > 0.0
                if value_73:
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l14042_44f3613247_2.get()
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
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        raise _Thrown("_exception_37f69ecb266d05", value_79, True)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e(state, local_t2p_l14045_475792a0ed_0, local_t2p_l14046_857067e898_1, local_t2p_l14047_2bbd1544f8_2, local_t2p_l14048_687fef287f_3, local_t2p_l14049_8cfc6ba82d_4, local_t2p_l14050_ea48b85061_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e, unit_73e301235121, unit_79b938eedb28, unit_a5780ddeb5b5, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source import browser_css_document_442e0bce56 as unit_a5780ddeb5b5
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5a79c7452e = True
    with state._heap.frame(state, (local_t2p_l14045_475792a0ed_0, local_t2p_l14046_857067e898_1, local_t2p_l14047_2bbd1544f8_2, local_t2p_l14048_687fef287f_3, local_t2p_l14049_8cfc6ba82d_4, local_t2p_l14050_ea48b85061_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14048_687fef287f_3.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 > 1.0
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: a document requires one ordered stylesheet catalog")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l14048_687fef287f_3.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(len(value_16.cells))
                value_18 = int(value_17) & ((1 << 64) - 1)
                value_19 = float(value_18)
                value_20 = value_19 == 1.0
                if value_20:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_21 = local_t2p_l14046_857067e898_1.get()
                                    value_22 = local_t2p_l14049_8cfc6ba82d_4.get()
                                    value_23 = -(1.0)
                                    value_24 = -(1.0)
                                    value_25 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_21, value_22, value_23, value_24)
                                    local_t2p_l14051_bbc1ab53ff_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    _roots.heap.poll()
                                value_27 = _roots.keep(local_t2p_l14051_bbc1ab53ff_25)
                                value_28 = _roots.keep(value_27)
                            local_t2p_l14052_775b1d56e6_28 = _roots.bind(_Cell(value_28))
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l14050_ea48b85061_5.get()
                            _roots.operands[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = (value_31._fields[12].get() if value_31._addressed & (1 << 12) else value_31._fields[12])
                            _roots.operands[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l14050_ea48b85061_5.get()
                            _roots.operands[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = (value_35._fields[11].get() if value_35._addressed & (1 << 11) else value_35._fields[11])
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = local_t2p_l14045_475792a0ed_0.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l14048_687fef287f_3.get()
                            _roots.operands[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _roots.keep(0.0)
                            if math.isnan(value_43):
                                value_43 = 0
                            elif math.isinf(value_43):
                                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                            else:
                                value_43 = int(value_43)
                            value_44 = int(value_43) & ((1 << 64) - 1)
                            if value_44 < 0 or value_44 >= len(value_42.cells):
                                raise PortableFault(1, None)
                            value_45 = value_42.cells[value_44].get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = local_t2p_l14052_775b1d56e6_28.get()
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_a5780ddeb5b5.fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, value_37, value_40, value_46, value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _roots.keep(value_33.capacity)
                            try:
                                value_33.cells.append(_Cell(value_49))
                                value_51 = _roots.keep(len(value_33.cells))
                                value_33.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                if value_33.capacity != value_50:
                                    value_33.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l14050_ea48b85061_5.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[13].get() if value_53._addressed & (1 << 13) else value_53._fields[13])
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1(state, value_55)
            with _roots.heap.statement_context:
                value_57 = local_t2p_l14047_2bbd1544f8_2.get()
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l14050_ea48b85061_5.get()
                _roots.operands[-1].append(value_58)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_59 = value_57.invoke(value_58)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe(state, local_t2p_l14053_6b406f8340_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe, unit_73e301235121, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1bd3cad5fe = True
    with state._heap.frame(state, (local_t2p_l14053_6b406f8340_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14053_6b406f8340_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_4)
                value_6 = "t2p: browser callback: " + value_5
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_3687ccf9cc(state, local_t2p_l14054_3137f38446_0, local_t2p_l14055_c8f56dbb48_1, local_t2p_l14056_f385305026_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_3687ccf9cc"
    with state._heap.frame(state, (local_t2p_l14054_3137f38446_0, local_t2p_l14055_c8f56dbb48_1, local_t2p_l14056_f385305026_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14054_3137f38446_0.get()
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _roots.keep("t2p-browser-error:")
                        value_6 = local_t2p_l14055_c8f56dbb48_1.get()
                        value_7 = _roots.keep(value_6)
                        value_8 = local_t2p_l14056_f385305026_2.get()
                        value_9 = _roots.keep(value_8)
                        sys.stdout.write(" ".join([value_5, value_7, value_9]) + "\n")
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_588b14bc35(state, local_t2p_l14057_ee9ace8852_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_588b14bc35"
    with state._heap.frame(state, (local_t2p_l14057_ee9ace8852_0,)) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_installOperatio_8d1c25495d(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_installOperatio_8d1c25495d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_5_8f4e42fe48(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_5_8f4e42fe48, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_5_8f4e42fe48), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_operationKeys_5_eef3990c0f(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_operationKeys_5_eef3990c0f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45845_2468692a83_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45845_2468692a83_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_serviceChannels_ba3afa5dde(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_serviceChannels_ba3afa5dde"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45846_d8ff303e01_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45846_d8ff303e01_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_bindHostService_c37a6b80f5(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_bindHostService_c37a6b80f5"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                def value_1():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_588b14bc35(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_588b14bc35, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_588b14bc35), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_07a01dcc74(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_07a01dcc74"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_replay_ts_installOperatio_8d1c25495d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_2a35bb7f05(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_2a35bb7f05"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_replay_ts_operationKeys_5_eef3990c0f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_1606875bce(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_1606875bce"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_replay_ts_serviceChannels_ba3afa5dde(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_30afc311d4(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_30afc311d4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_replay_ts_bindHostService_c37a6b80f5(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
