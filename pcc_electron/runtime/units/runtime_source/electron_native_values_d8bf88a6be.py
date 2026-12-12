# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636653631373436393736363535663736363136633735363537333566373437335f73346137333435366336353633373437323666366534353736363536653734353236353631366336643566333533303330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(0)

    @property
    def _slot_nativePrototype_e909247de8(self):
        return self._cell(1)

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, local_t2p_l10736_6ac989e29a_0, local_t2p_l10737_b83c0bc0d5_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b = True
    with state._heap.frame(state, (local_t2p_l10736_6ac989e29a_0, local_t2p_l10737_b83c0bc0d5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10736_6ac989e29a_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10736_6ac989e29a_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l10736_6ac989e29a_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10736_6ac989e29a_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l10737_b83c0bc0d5_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_18, value_19, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, local_t2p_l10738_d87e4b5fbf_0, local_t2p_l10739_60da35d86d_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8, unit_73e301235121, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8 = True
    with state._heap.frame(state, (local_t2p_l10738_d87e4b5fbf_0, local_t2p_l10739_60da35d86d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l10740_0221521e2f_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10741_922b9315ba_4 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l10741_922b9315ba_4
                            value_7 = local_t2p_l10740_0221521e2f_3.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l10740_0221521e2f_3.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = local_t2p_l10741_922b9315ba_4
                                    value_17 = value_16
                                    if math.isnan(value_17):
                                        value_17 = 0
                                    elif math.isinf(value_17):
                                        value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                    else:
                                        value_17 = int(value_17)
                                    value_18 = int(value_17) & ((1 << 64) - 1)
                                    if value_18 < 0 or value_18 >= len(value_15.cells):
                                        raise PortableFault(1, None)
                                    value_19 = value_15.cells[value_18].get()
                                    local_t2p_l10742_cc9b6aa8a7_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_21 = local_t2p_l10742_cc9b6aa8a7_19.get()
                                    _roots.operands[-1].append(value_21)
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    _roots.operands[-1].append(value_22)
                                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                    value_24 = local_t2p_l10738_d87e4b5fbf_0.get()
                                    value_25 = value_23 == value_24
                                    if value_25:
                                        def value_26():
                                            nonlocal local_t2p_l10741_922b9315ba_4
                                            with _roots.heap.statement_context:
                                                value_27 = local_t2p_l10742_cc9b6aa8a7_19.get()
                                                _roots.operands[-1].append(value_27)
                                                value_28 = _Cell(value_27)
                                                _roots.operands[-1].append(value_28)
                                                value_29 = local_t2p_l10739_60da35d86d_1.get()
                                                _roots.operands[-1].append(value_29)
                                                value_30 = _Cell(value_29)
                                                _roots.operands[-1].append(value_30)
                                                value_31 = fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_28, value_30)
                                                _roots.operands[-1].append(value_31)
                                                raise _Return(value_31)
                                        value_26()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l10741_922b9315ba_4
                                value_33 = value_32 + 1.0
                                local_t2p_l10741_922b9315ba_4 = value_33
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_34 = local_t2p_l10738_d87e4b5fbf_0.get()
                value_35 = "t2p: native desktop callable metadata is absent: " + value_34
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, local_t2p_l10743_ee38c30d3e_0, local_t2p_l10744_0613a5f5fb_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b"
    with state._heap.frame(state, (local_t2p_l10743_ee38c30d3e_0, local_t2p_l10744_0613a5f5fb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10743_ee38c30d3e_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l10744_0613a5f5fb_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = value_8.clone() if value_8 is not None else None
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_native_values_ts_jsDeskt_d0ce3931b8(state, value_4, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, local_t2p_l10745_78fe6b9a28_0, local_t2p_l10746_8ddc11acf0_1, local_t2p_l10747_13ae8d6777_2, local_t2p_l10748_5d09ca57f5_3, local_t2p_l10749_3868760dec_4, local_t2p_l10750_6199acb93d_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2 = True
    with state._heap.frame(state, (local_t2p_l10745_78fe6b9a28_0, local_t2p_l10746_8ddc11acf0_1, local_t2p_l10747_13ae8d6777_2, local_t2p_l10748_5d09ca57f5_3, local_t2p_l10749_3868760dec_4, local_t2p_l10750_6199acb93d_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l10745_78fe6b9a28_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 == 6
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l10745_78fe6b9a28_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10.tag != 6:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l10746_8ddc11acf0_1.get()
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l10747_13ae8d6777_2.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l10748_5d09ca57f5_3.get()
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l10749_3868760dec_4.get()
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l10750_6199acb93d_5.get()
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_12, value_14, value_17, value_19, value_21, value_23)
                else:
                    with _roots.heap.statement_context:
                        value_25 = _Cell("t2p: native desktop data owner is not an object")
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_25)
                        _roots.operands[-1].append(value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, local_t2p_l10751_22664ada47_0, local_t2p_l10752_608bd9c759_1, local_t2p_l10753_858fe49ddf_2, local_t2p_l10754_32638fb3bb_3, local_t2p_l10755_77fee1bd43_4, local_t2p_l10756_3a850b2112_5) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79 = True
    with state._heap.frame(state, (local_t2p_l10751_22664ada47_0, local_t2p_l10752_608bd9c759_1, local_t2p_l10753_858fe49ddf_2, local_t2p_l10754_32638fb3bb_3, local_t2p_l10755_77fee1bd43_4, local_t2p_l10756_3a850b2112_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l10751_22664ada47_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 6
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: native accessor owner is not an object")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10751_22664ada47_0.get()
                _roots.operands[-1].append(value_12)
                if value_12.tag != 6:
                    raise PortableFault(1, None)
                value_13 = value_12._read(0)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l10752_608bd9c759_1.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l10753_858fe49ddf_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l10754_32638fb3bb_3.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l10755_77fee1bd43_4.get()
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_14, value_16, value_19, value_22, value_24)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10757_ae4fd3b999_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l10757_ae4fd3b999_25
                            value_28 = local_t2p_l10751_22664ada47_0.get()
                            if value_28.tag != 6:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_27 < value_35
                            value_37 = value_36
                        finally:
                            _roots.heap.poll()
                        if not value_37:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_38 = local_t2p_l10751_22664ada47_0.get()
                                    if value_38.tag != 6:
                                        raise PortableFault(1, None)
                                    value_39 = value_38._read(0)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = local_t2p_l10757_ae4fd3b999_25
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
                                    local_t2p_l10758_a00cc79720_46 = _roots.bind(_Cell(value_46))
                                finally:
                                    _roots.heap.poll()
                                try:
                                    value_48 = local_t2p_l10758_a00cc79720_46.get()
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                    local_t2p_l10759_aa668dc8b8_51 = _roots.bind(_Cell(value_51))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_53 = local_t2p_l10759_aa668dc8b8_51.get()
                                    _roots.operands[-1].append(value_53)
                                    value_54 = _storage._read_tag_37f69ecb266d05(value_53, _roots.operands[-1])
                                    value_55 = value_54 == 4
                                    value_56 = value_55
                                    if value_55:
                                        value_57 = local_t2p_l10759_aa668dc8b8_51.get()
                                        _roots.operands[-1].append(value_57)
                                        if value_57.tag != 4:
                                            raise PortableFault(1, None)
                                        value_58 = value_57._read(0)
                                        value_59 = local_t2p_l10752_608bd9c759_1.get()
                                        value_60 = value_58 == value_59
                                        value_56 = value_60
                                    if value_56:
                                        def value_61():
                                            nonlocal local_t2p_l10757_ae4fd3b999_25
                                            try:
                                                value_62 = None
                                                try:
                                                    value_64 = local_t2p_l10758_a00cc79720_46.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_63 = value_65
                                                except PortableFault as value_66:
                                                    value_62 = value_66
                                                    value_63 = None
                                                value_67 = local_t2p_l10756_3a850b2112_5.get()
                                                if value_62 is not None:
                                                    raise value_62
                                                value_63._cell(7).value = value_67
                                            finally:
                                                _roots.heap.poll()
                                        value_61()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_68 = local_t2p_l10757_ae4fd3b999_25
                                value_69 = value_68 + 1.0
                                local_t2p_l10757_ae4fd3b999_25 = value_69
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, local_t2p_l10760_81f518b55a_0, local_t2p_l10761_f606c87af8_1, local_t2p_l10762_fef73e512c_2) -> None:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272 = True
    with state._heap.frame(state, (local_t2p_l10760_81f518b55a_0, local_t2p_l10761_f606c87af8_1, local_t2p_l10762_fef73e512c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_c1a906dfc78e.fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state)
                _roots.operands[-1].append(value_4)
                local_t2p_l10763_74d2ef7dad_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l10764_9578d75ab8_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l10764_9578d75ab8_5
                            value_8 = local_t2p_l10763_74d2ef7dad_4.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l10763_74d2ef7dad_4.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l10764_9578d75ab8_5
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
                                    local_t2p_l10765_ad07df4782_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l10765_ad07df4782_20.get()
                                    _roots.operands[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _roots.operands[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l10761_f606c87af8_1.get()
                                    value_26 = value_24 == value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l10764_9578d75ab8_5
                                            with _roots.heap.statement_context:
                                                value_28 = local_t2p_l10765_ad07df4782_20.get()
                                                _roots.operands[-1].append(value_28)
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                _roots.operands[-1].append(value_29)
                                                value_30 = (value_29._fields[5].get() if value_29._addressed & (1 << 5) else value_29._fields[5])
                                                if value_30:
                                                    with _roots.heap.statement_context:
                                                        value_31 = local_t2p_l10760_81f518b55a_0.get()
                                                        _roots.operands[-1].append(value_31)
                                                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                                        _roots.operands[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _roots.operands[-1].append(value_33)
                                                        value_34 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_34)
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        _roots.operands[-1].append(value_35)
                                                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                                        value_37 = _Cell(value_36)
                                                        _roots.operands[-1].append(value_37)
                                                        value_38 = local_t2p_l10762_fef73e512c_2.get()
                                                        _roots.operands[-1].append(value_38)
                                                        value_39 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_39)
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        _roots.operands[-1].append(value_40)
                                                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                                                        value_42 = value_41 + ".get"
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_43 = value_38.invoke(value_42)
                                                        _roots.operands[-1].append(value_43)
                                                        value_44 = _Cell(value_43)
                                                        _roots.operands[-1].append(value_44)
                                                        value_45 = local_t2p_l10762_fef73e512c_2.get()
                                                        _roots.operands[-1].append(value_45)
                                                        value_46 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_46)
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        _roots.operands[-1].append(value_47)
                                                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                                        value_49 = value_48 + ".set"
                                                        if value_45 is None:
                                                            raise PortableFault(1, None)
                                                        value_50 = value_45.invoke(value_49)
                                                        _roots.operands[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _roots.operands[-1].append(value_51)
                                                        value_52 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_52)
                                                        if value_52 is None:
                                                            raise PortableFault(1, None)
                                                        value_53 = value_52.get()
                                                        _roots.operands[-1].append(value_53)
                                                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                                        value_55 = _Cell(value_54)
                                                        _roots.operands[-1].append(value_55)
                                                        value_56 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_56)
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        _roots.operands[-1].append(value_57)
                                                        value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                                        value_59 = _Cell(value_58)
                                                        _roots.operands[-1].append(value_59)
                                                        value_60 = fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_33, value_37, value_44, value_51, value_55, value_59)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l10760_81f518b55a_0.get()
                                                        _roots.operands[-1].append(value_61)
                                                        value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                                        _roots.operands[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _roots.operands[-1].append(value_63)
                                                        value_64 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_64)
                                                        if value_64 is None:
                                                            raise PortableFault(1, None)
                                                        value_65 = value_64.get()
                                                        _roots.operands[-1].append(value_65)
                                                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                        value_67 = _Cell(value_66)
                                                        _roots.operands[-1].append(value_67)
                                                        value_68 = local_t2p_l10762_fef73e512c_2.get()
                                                        _roots.operands[-1].append(value_68)
                                                        value_69 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_69)
                                                        if value_69 is None:
                                                            raise PortableFault(1, None)
                                                        value_70 = value_69.get()
                                                        _roots.operands[-1].append(value_70)
                                                        value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_72 = value_68.invoke(value_71)
                                                        _roots.operands[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _roots.operands[-1].append(value_73)
                                                        value_74 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_74)
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        _roots.operands[-1].append(value_75)
                                                        value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                                                        value_77 = _Cell(value_76)
                                                        _roots.operands[-1].append(value_77)
                                                        value_78 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_78)
                                                        if value_78 is None:
                                                            raise PortableFault(1, None)
                                                        value_79 = value_78.get()
                                                        _roots.operands[-1].append(value_79)
                                                        value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                                                        value_81 = _Cell(value_80)
                                                        _roots.operands[-1].append(value_81)
                                                        value_82 = local_t2p_l10765_ad07df4782_20.get()
                                                        _roots.operands[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                                        value_85 = _Cell(value_84)
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_63, value_67, value_73, value_77, value_81, value_85)
                                        value_27()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_87 = local_t2p_l10764_9578d75ab8_5
                                value_88 = value_87 + 1.0
                                local_t2p_l10764_9578d75ab8_5 = value_88
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, local_t2p_l10766_df372de366_0, local_t2p_l10767_ff701160bf_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc = True
    with state._heap.frame(state, (local_t2p_l10766_df372de366_0, local_t2p_l10767_ff701160bf_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10767_ff701160bf_1.get()
                value_4 = local_t2p_l10766_df372de366_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_3 >= value_8
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("Insufficient number of arguments.")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_10)
                        _roots.operands[-1].append(value_11)
                        _roots.operands[0].append(value_11)
                        return value_11
                else:
                    pass
            try:
                value_12 = local_t2p_l10766_df372de366_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = local_t2p_l10767_ff701160bf_1.get()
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
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[0].append(value_18)
                return value_18
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, local_t2p_l10768_c433d0fe7d_0, local_t2p_l10769_7a9f0e8f3e_1) -> str:
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97 = True
    with state._heap.frame(state, (local_t2p_l10768_c433d0fe7d_0, local_t2p_l10769_7a9f0e8f3e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10768_c433d0fe7d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    try:
                        value_6 = local_t2p_l10768_c433d0fe7d_0.get()
                        if value_6.tag != 4:
                            raise PortableFault(1, None)
                        value_7 = value_6._read(0)
                        return value_7
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l10769_7a9f0e8f3e_1.get()
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l10768_c433d0fe7d_0.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 1
                    value_9 = value_12
                if value_9:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l10768_c433d0fe7d_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    value_16 = "undefined"
                else:
                    value_17 = local_t2p_l10768_c433d0fe7d_0.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                    value_19 = value_18 == 1
                    if value_19:
                        value_20 = "null"
                    else:
                        value_20 = ""
                    value_16 = value_20
                local_t2p_l10770_6f019e1595_20 = value_16
            with _roots.heap.statement_context:
                value_22 = local_t2p_l10770_6f019e1595_20
                value_23 = "Error processing argument at index 0, conversion failure from " + value_22
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_24)
                _roots.operands[-1].append(value_25)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf = False
def fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf(state):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf, unit_1d8e9e05779f, unit_232313f05355, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_2 as unit_1d8e9e05779f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_native_values_ts_jsElect_09d600dcdf = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_1d8e9e05779f.fn_t2p_rt_node24_events_ts_jsNode24Emitter__3c2d13eb79(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l10771_4016515032_1 = _roots.bind(_Cell(value_1))
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10771_4016515032_1.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l10772_45b1b63d31_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = _Cell("NativeEventEmitter.prototype.constructor")
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, invoke, clone, state._function_code(fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_14, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l10773_01a4b27905_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l10772_45b1b63d31_12.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("constructor")
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l10773_01a4b27905_18.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(False)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_22, value_23, value_26, value_27, value_28, value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l10773_01a4b27905_18.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._read_tag_37f69ecb266d05(value_31, _roots.operands[-1])
                value_33 = value_32 == 6
                if value_33:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l10774_40d9553c2e_33 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_35 = local_t2p_l10774_40d9553c2e_33
                                    value_36 = local_t2p_l10773_01a4b27905_18.get()
                                    if value_36.tag != 6:
                                        raise PortableFault(1, None)
                                    value_37 = value_36._read(0)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = len(value_40.cells)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    value_43 = float(value_42)
                                    value_44 = value_35 < value_43
                                    value_45 = value_44
                                finally:
                                    _roots.heap.poll()
                                if not value_45:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = local_t2p_l10773_01a4b27905_18.get()
                                            if value_46.tag != 6:
                                                raise PortableFault(1, None)
                                            value_47 = value_46._read(0)
                                            if value_47 is None:
                                                raise PortableFault(1, None)
                                            value_48 = value_47.get()
                                            value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = local_t2p_l10774_40d9553c2e_33
                                            value_52 = value_51
                                            if math.isnan(value_52):
                                                value_52 = 0
                                            elif math.isinf(value_52):
                                                value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                            else:
                                                value_52 = int(value_52)
                                            value_53 = int(value_52) & ((1 << 64) - 1)
                                            if value_53 < 0 or value_53 >= len(value_50.cells):
                                                raise PortableFault(1, None)
                                            value_54 = value_50.cells[value_53].get()
                                            local_t2p_l10775_dd5f1204df_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            _roots.heap.poll()
                                        try:
                                            value_56 = local_t2p_l10775_dd5f1204df_54.get()
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                            value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                            local_t2p_l10776_48a07032d1_59 = _roots.bind(_Cell(value_59))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l10776_48a07032d1_59.get()
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _storage._read_tag_37f69ecb266d05(value_61, _roots.operands[-1])
                                            value_63 = value_62 == 4
                                            value_64 = value_63
                                            if value_63:
                                                value_65 = local_t2p_l10776_48a07032d1_59.get()
                                                _roots.operands[-1].append(value_65)
                                                if value_65.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_66 = value_65._read(0)
                                                value_67 = value_66 == "prototype"
                                                value_64 = value_67
                                            if value_64:
                                                def value_68():
                                                    nonlocal local_t2p_l10774_40d9553c2e_33
                                                    try:
                                                        value_69 = None
                                                        try:
                                                            value_71 = local_t2p_l10775_dd5f1204df_54.get()
                                                            if value_71 is None:
                                                                raise PortableFault(1, None)
                                                            value_72 = value_71.get()
                                                            value_70 = value_72
                                                        except PortableFault as value_73:
                                                            value_69 = value_73
                                                            value_70 = None
                                                        if value_69 is not None:
                                                            raise value_69
                                                        value_70._cell(8).value = "native EventEmitter constructor prototype needs its native template protocol"
                                                    finally:
                                                        _roots.heap.poll()
                                                value_68()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_74 = local_t2p_l10774_40d9553c2e_33
                                        value_75 = value_74 + 1.0
                                        local_t2p_l10774_40d9553c2e_33 = value_75
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_76 = local_t2p_l10771_4016515032_1.get()
                        value_77 = local_t2p_l10772_45b1b63d31_12.get()
                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                        value_79 = Type_t2p_rt_electron_native_values_ts_JsElect_70c04487e2(value_76, value_78)
                        local_t2p_l10777_592c8dc5a7_79 = _roots.bind(_Cell(value_79))
                    finally:
                        _roots.heap.poll()
                    value_81 = _roots.keep(local_t2p_l10777_592c8dc5a7_79)
                    value_82 = _roots.keep(value_81)
                _roots.operands[0].append(value_82)
                return value_82
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = False
def fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95(state, local_t2p_l10778_270d93572f_0, local_t2p_l10779_8fcf16ac7b_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95"
    global _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_native_values_ts_jsDeskt_5069c76b95 = True
    with state._heap.frame(state, (local_t2p_l10778_270d93572f_0, local_t2p_l10779_8fcf16ac7b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l10778_270d93572f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l10778_270d93572f_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l10779_8fcf16ac7b_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l10778_270d93572f_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                value_14 = value_13 == 6
                if value_14:
                    try:
                        value_15 = local_t2p_l10778_270d93572f_0.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[0].append(value_16)
                        return value_16
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l10778_270d93572f_0.get()
                        value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l10780_4b91b67868_24 = _roots.bind(_Cell(value_24))
                    finally:
                        _roots.heap.poll()
                    value_26 = _roots.keep(local_t2p_l10780_4b91b67868_24)
                    value_27 = _roots.keep(value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_18, value_20, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282(state, local_t2p_l10781_52b0c1115a_0, local_t2p_l10782_4a8d474ebf_1, local_t2p_l10783_a1a31b948b_2, local_t2p_l10784_f33c81c9c6_3, local_t2p_l10785_35a3b1d854_4):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_3e42aff282"
    with state._heap.frame(state, (local_t2p_l10781_52b0c1115a_0, local_t2p_l10782_4a8d474ebf_1, local_t2p_l10783_a1a31b948b_2, local_t2p_l10784_f33c81c9c6_3, local_t2p_l10785_35a3b1d854_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l10781_52b0c1115a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l10784_f33c81c9c6_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l10785_35a3b1d854_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = False
def fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb(state, local_t2p_l10786_536e31e9b5_0, local_t2p_l10787_709d752822_1):
    "Generated function: fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb"
    global _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_native_values_ts_t2p_sta_f38e5306eb = True
    with state._heap.frame(state, (local_t2p_l10786_536e31e9b5_0, local_t2p_l10787_709d752822_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: native EventEmitter constructor allocation needs its native template protocol")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
