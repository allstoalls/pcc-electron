# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_theme_browser_ts_JsTheme_d638a2d8af(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637343638363536643635356636323732366637373733363537323566373437335f73346137333534363836353664363534323732366637373733363537323566333333393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_theme_3cb8201e7f(self):
        return self._cell(0)

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5 = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5(state, local_t2p_l14216_525c04fad6_0, local_t2p_l14217_0091c54c07_1, local_t2p_l14218_5cb67881fe_2, local_t2p_l14219_d49a81e4e2_3):
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5"
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5, unit_0b3ca18efdac, unit_73e301235121, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5:
        from pcc_electron.runtime.units.runtime_source import electron_theme_376882be75 as unit_0b3ca18efdac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_ba084c4df5 = True
    with state._heap.frame(state, (local_t2p_l14216_525c04fad6_0, local_t2p_l14217_0091c54c07_1, local_t2p_l14218_5cb67881fe_2, local_t2p_l14219_d49a81e4e2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14216_525c04fad6_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
                value_8 = _roots.keep(not (value_7))
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: appearance owner has retired")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14216_525c04fad6_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_0b3ca18efdac.fn_t2p_rt_electron_theme_ts_jsElectronTheme_f2f8c012fa(state, value_12)
                local_t2p_l14220_abd19b1643_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l14217_0091c54c07_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l14218_5cb67881fe_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l14220_abd19b1643_13
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l14219_d49a81e4e2_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_d0885b59c5(state, value_17, value_19, value_21, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l14221_bf41a99e80_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_26 = local_t2p_l14216_525c04fad6_0.get()
                        value_27 = local_t2p_l14221_bf41a99e80_24.get()
                        value_28 = Type_t2p_rt_electron_theme_browser_ts_JsTheme_d638a2d8af(value_26, value_27, True)
                        local_t2p_l14222_1be8972f82_28 = _roots.bind(_Cell(value_28))
                    finally:
                        _roots.heap.poll()
                    value_30 = _roots.keep(local_t2p_l14222_1be8972f82_28)
                    value_31 = _roots.keep(value_30)
                _roots.operands[0].append(value_31)
                return value_31
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f(state, local_t2p_l14223_8aad30726a_0, local_t2p_l14224_23a0b55f35_1) -> None:
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f"
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f:
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_903a5b895f = True
    with state._heap.frame(state, (local_t2p_l14223_8aad30726a_0, local_t2p_l14224_23a0b55f35_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14223_8aad30726a_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l14223_8aad30726a_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
                    value_6 = value_11
                if value_6:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l14223_8aad30726a_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l14224_23a0b55f35_1.get()
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_8bf1407eda(state, value_15, value_17)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b = False
def fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b(state, local_t2p_l14225_e536bb3e14_0) -> None:
    "Generated function: fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b"
    global _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b, unit_b534c5afe96c
    if not _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b:
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        _linked_fn_t2p_rt_electron_theme_browser_ts_jsTheme_466d444a6b = True
    with state._heap.frame(state, (local_t2p_l14225_e536bb3e14_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14225_e536bb3e14_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = _roots.keep(not (value_4))
                if value_5:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_6 = None
                try:
                    value_8 = local_t2p_l14225_e536bb3e14_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(2).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14225_e536bb3e14_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_7ffd9f5a41(state, value_14)
            return None
        except _Return as returned:
            return returned.value
