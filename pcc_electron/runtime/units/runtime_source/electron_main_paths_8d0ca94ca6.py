# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_main_paths_ts_JsMainPath_48ba1864e3(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636643631363936653566373036313734363837333566373437335f733461373334643631363936653530363137343638373335663331333033323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_URL_e7a241deba(self):
        return self._cell(0)

    @property
    def _slot_join_5839321603(self):
        return self._cell(1)

    @property
    def _slot_resolve_fdf09cdfc2(self):
        return self._cell(2)

    @property
    def _slot_extname_2427603ace(self):
        return self._cell(3)

    @property
    def _slot_sep_c19588ee9c(self):
        return self._cell(4)

    @property
    def _slot_fileURLToPath_4e38778ed4(self):
        return self._cell(5)

    @property
    def _slot_urls_2c195230de(self):
        return self._cell(6)

def fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, local_t2p_l11218_b27c850fe6_0, local_t2p_l11219_b9f907e43d_1, local_t2p_l11220_f150840550_2) -> str:
    "Generated function: fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb"
    with state._heap.frame(state, (local_t2p_l11218_b27c850fe6_0, local_t2p_l11219_b9f907e43d_1, local_t2p_l11220_f150840550_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l11218_b27c850fe6_0.get()
                        value_5 = value_4.encode('utf-16-le')
                        def value_6(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_7 = value_6(value_5)
                        local_t2p_l11221_a35301c566_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l11221_a35301c566_7)
                    value_10 = _roots.keep(value_9)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l11219_b9f907e43d_1.get()
                value_13 = _roots.keep(value_12)
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = local_t2p_l11220_f150840550_2.get()
                value_16 = _roots.keep(value_15)
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_14 < 0 or value_17 < value_14 or value_17 > len(value_11.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_18 = _roots.keep(bytearray())
                for value_19 in range(value_14, value_17):
                    value_20 = _roots.keep(value_11.cells[value_19].get())
                    if not (0 <= value_20 <= 65535) or int(value_20) != value_20:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_21 = _roots.keep(int(value_20))
                    value_18.append(value_21 & 255)
                    value_18.append(value_21 >> 8)
                try:
                    value_22 = value_18.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9 = False
def fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9(state, local_t2p_l11222_f317f1cb62_0) -> float:
    "Generated function: fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9"
    global _linked_fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9 = True
    with state._heap.frame(state, (local_t2p_l11222_f317f1cb62_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11222_f317f1cb62_0.get()
                value_3 = value_2 >= 48.0
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l11222_f317f1cb62_0.get()
                    value_6 = value_5 <= 57.0
                    value_4 = value_6
                if value_4:
                    try:
                        value_7 = local_t2p_l11222_f317f1cb62_0.get()
                        value_8 = value_7 - 48.0
                        return value_8
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l11222_f317f1cb62_0.get()
                value_10 = value_9 >= 65.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l11222_f317f1cb62_0.get()
                    value_13 = value_12 <= 70.0
                    value_11 = value_13
                if value_11:
                    try:
                        value_14 = local_t2p_l11222_f317f1cb62_0.get()
                        value_15 = value_14 - 55.0
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l11222_f317f1cb62_0.get()
                value_17 = value_16 >= 97.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l11222_f317f1cb62_0.get()
                    value_20 = value_19 <= 102.0
                    value_18 = value_20
                if value_18:
                    try:
                        value_21 = local_t2p_l11222_f317f1cb62_0.get()
                        value_22 = value_21 - 87.0
                        return value_22
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = _Cell("t2p: malformed file URL encoding needs its native diagnostic")
                _roots.operands[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_23)
                _roots.operands[-1].append(value_24)
            try:
                return 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688 = False
def fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688(state, local_t2p_l11223_e0c947f1b8_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688"
    global _linked_fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688 = True
    with state._heap.frame(state, (local_t2p_l11223_e0c947f1b8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l11223_e0c947f1b8_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l11224_1e70684af5_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l11224_1e70684af5_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l11225_231db68336_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11226_b76039bc93_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l11226_b76039bc93_9
                            value_12 = local_t2p_l11225_231db68336_8.get()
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
                                value_19 = local_t2p_l11225_231db68336_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l11226_b76039bc93_9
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
                                    value_27 = local_t2p_l11225_231db68336_8.get()
                                    _roots.operands[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l11226_b76039bc93_9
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
                                    value_35 = local_t2p_l11225_231db68336_8.get()
                                    _roots.operands[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = local_t2p_l11226_b76039bc93_9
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
                                        value_42 = _Cell("t2p: file URL profile requires ASCII paths without control/backslash characters")
                                        _roots.operands[-1].append(value_42)
                                        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_42)
                                        _roots.operands[-1].append(value_43)
                                    with _roots.heap.statement_context:
                                        def value_44():
                                            nonlocal local_t2p_l11226_b76039bc93_9
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_45 = _Vector([], 0)
                                                    local_t2p_l11227_2f9c93da7a_45 = _roots.bind(_Cell(value_45))
                                                finally:
                                                    _roots.heap.poll()
                                                value_47 = _roots.keep(local_t2p_l11227_2f9c93da7a_45)
                                                value_48 = _roots.keep(value_47)
                                            return value_48
                                        value_49 = _roots.keep(value_44())
                                        _roots.operands[0].append(value_49)
                                        return value_49
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l11226_b76039bc93_9
                                value_51 = value_50 + 1.0
                                local_t2p_l11226_b76039bc93_9 = value_51
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_52 = local_t2p_l11225_231db68336_8.get()
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198 = False
def fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198(state, local_t2p_l11228_a87cdae8e8_0) -> str:
    "Generated function: fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198"
    global _linked_fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198 = True
    with state._heap.frame(state, (local_t2p_l11228_a87cdae8e8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11228_a87cdae8e8_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11229_98389e0409_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l11230_04b4c98b4e_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    value_8 = _roots.keep(local_t2p_l11230_04b4c98b4e_6)
                    value_9 = _roots.keep(value_8)
                local_t2p_l11231_c533f3058c_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11232_6cf8540aa9_10 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l11232_6cf8540aa9_10
                            value_13 = local_t2p_l11229_98389e0409_4.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l11229_98389e0409_4.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l11232_6cf8540aa9_10
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                value_26 = value_25 == 35.0
                                value_27 = value_26
                                if not value_26:
                                    value_28 = local_t2p_l11229_98389e0409_4.get()
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = local_t2p_l11232_6cf8540aa9_10
                                    value_31 = _roots.keep(value_30)
                                    if math.isnan(value_31):
                                        value_31 = 0
                                    elif math.isinf(value_31):
                                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                    else:
                                        value_31 = int(value_31)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    if value_32 < 0 or value_32 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_33 = value_29.cells[value_32].get()
                                    value_34 = value_33 == 63.0
                                    value_27 = value_34
                                if value_27:
                                    with _roots.heap.statement_context:
                                        value_35 = _Cell("t2p: file URL queries/fragments need independent source admission")
                                        _roots.operands[-1].append(value_35)
                                        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_35)
                                        _roots.operands[-1].append(value_36)
                                    try:
                                        return ""
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_37 = local_t2p_l11229_98389e0409_4.get()
                                _roots.operands[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l11232_6cf8540aa9_10
                                value_40 = _roots.keep(value_39)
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
                                value_43 = value_42 != 37.0
                                if value_43:
                                    with _roots.heap.statement_context:
                                        value_44 = local_t2p_l11231_c533f3058c_9.get()
                                        _roots.operands[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _roots.operands[-1].append(value_45)
                                        value_46 = local_t2p_l11229_98389e0409_4.get()
                                        _roots.operands[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = local_t2p_l11232_6cf8540aa9_10
                                        value_49 = _roots.keep(value_48)
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        value_52 = _roots.keep(value_45.capacity)
                                        try:
                                            value_45.cells.append(_Cell(value_51))
                                            value_53 = _roots.keep(len(value_45.cells))
                                            value_45.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_45.capacity != value_52:
                                                value_45.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l11232_6cf8540aa9_10
                                value_55 = value_54 + 2.0
                                value_56 = local_t2p_l11229_98389e0409_4.get()
                                _roots.operands[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = _roots.keep(len(value_57.cells))
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                value_60 = float(value_59)
                                value_61 = value_55 >= value_60
                                if value_61:
                                    with _roots.heap.statement_context:
                                        value_62 = _Cell("t2p: incomplete file URL escape")
                                        _roots.operands[-1].append(value_62)
                                        value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_62)
                                        _roots.operands[-1].append(value_63)
                                    try:
                                        return ""
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_64 = local_t2p_l11229_98389e0409_4.get()
                                _roots.operands[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _roots.operands[-1].append(value_65)
                                value_66 = local_t2p_l11232_6cf8540aa9_10
                                value_67 = value_66 + 1.0
                                value_68 = _roots.keep(value_67)
                                if math.isnan(value_68):
                                    value_68 = 0
                                elif math.isinf(value_68):
                                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                else:
                                    value_68 = int(value_68)
                                value_69 = int(value_68) & ((1 << 64) - 1)
                                if value_69 < 0 or value_69 >= len(value_65.cells):
                                    raise PortableFault(1, None)
                                value_70 = value_65.cells[value_69].get()
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                value_72 = fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9(state, value_71)
                                value_73 = value_72 * 16.0
                                value_74 = local_t2p_l11229_98389e0409_4.get()
                                _roots.operands[-1].append(value_74)
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                _roots.operands[-1].append(value_75)
                                value_76 = local_t2p_l11232_6cf8540aa9_10
                                value_77 = value_76 + 2.0
                                value_78 = _roots.keep(value_77)
                                if math.isnan(value_78):
                                    value_78 = 0
                                elif math.isinf(value_78):
                                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                else:
                                    value_78 = int(value_78)
                                value_79 = int(value_78) & ((1 << 64) - 1)
                                if value_79 < 0 or value_79 >= len(value_75.cells):
                                    raise PortableFault(1, None)
                                value_80 = value_75.cells[value_79].get()
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = fn_t2p_rt_electron_main_paths_ts_digit_1278_e6438f0fb9(state, value_81)
                                value_83 = value_73 + value_82
                                local_t2p_l11233_c5964b24ec_83 = value_83
                            try:
                                value_85 = local_t2p_l11232_6cf8540aa9_10
                                value_86 = value_85 + 2.0
                                local_t2p_l11232_6cf8540aa9_10 = value_86
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_87 = local_t2p_l11233_c5964b24ec_83
                                value_88 = value_87 > 127.0
                                value_89 = value_88
                                if not value_88:
                                    value_90 = local_t2p_l11233_c5964b24ec_83
                                    value_91 = value_90 == 47.0
                                    value_89 = value_91
                                value_92 = value_89
                                if not value_89:
                                    value_93 = local_t2p_l11233_c5964b24ec_83
                                    value_94 = value_93 == 92.0
                                    value_92 = value_94
                                value_95 = value_92
                                if not value_92:
                                    value_96 = local_t2p_l11233_c5964b24ec_83
                                    value_97 = value_96 == 0.0
                                    value_95 = value_97
                                if value_95:
                                    with _roots.heap.statement_context:
                                        value_98 = _Cell("t2p: this encoded file URL needs its original conversion profile")
                                        _roots.operands[-1].append(value_98)
                                        value_99 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_98)
                                        _roots.operands[-1].append(value_99)
                                    try:
                                        return ""
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_100 = local_t2p_l11231_c533f3058c_9.get()
                                _roots.operands[-1].append(value_100)
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100.get()
                                _roots.operands[-1].append(value_101)
                                value_102 = local_t2p_l11233_c5964b24ec_83
                                value_103 = _roots.keep(value_101.capacity)
                                try:
                                    value_101.cells.append(_Cell(value_102))
                                    value_104 = _roots.keep(len(value_101.cells))
                                    value_101.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                    if value_101.capacity != value_103:
                                        value_101.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_105 = local_t2p_l11232_6cf8540aa9_10
                                value_106 = value_105 + 1.0
                                local_t2p_l11232_6cf8540aa9_10 = value_106
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_107 = local_t2p_l11231_c533f3058c_9.get()
                _roots.operands[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _roots.operands[-1].append(value_108)
                value_109 = _roots.keep(0.0)
                if math.isnan(value_109):
                    value_109 = 0
                elif math.isinf(value_109):
                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                else:
                    value_109 = int(value_109)
                value_110 = int(value_109) & ((1 << 64) - 1)
                value_111 = local_t2p_l11231_c533f3058c_9.get()
                _roots.operands[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _roots.operands[-1].append(value_112)
                value_113 = _roots.keep(len(value_112.cells))
                value_114 = int(value_113) & ((1 << 64) - 1)
                value_115 = float(value_114)
                value_116 = _roots.keep(value_115)
                if math.isnan(value_116):
                    value_116 = 0
                elif math.isinf(value_116):
                    value_116 = ((1 << 64) - 1) if value_116 > 0 else 0
                else:
                    value_116 = int(value_116)
                value_117 = int(value_116) & ((1 << 64) - 1)
                if value_110 < 0 or value_117 < value_110 or value_117 > len(value_108.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_118 = _roots.keep(bytearray())
                for value_119 in range(value_110, value_117):
                    value_120 = _roots.keep(value_108.cells[value_119].get())
                    if not (0 <= value_120 <= 65535) or int(value_120) != value_120:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_121 = _roots.keep(int(value_120))
                    value_118.append(value_121 & 255)
                    value_118.append(value_121 >> 8)
                try:
                    value_122 = value_118.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_122
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b = False
def fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b(state, local_t2p_l11234_f5d42100fa_0) -> str:
    "Generated function: fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b"
    global _linked_fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b = True
    with state._heap.frame(state, (local_t2p_l11234_f5d42100fa_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11234_f5d42100fa_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688(state, value_3)
                _roots.operands[-1].append(value_4)
                local_t2p_l11235_ae01d340dc_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11235_ae01d340dc_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(len(value_7.cells))
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 < 8.0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l11234_f5d42100fa_0.get()
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell(0.0)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(8.0)
                    _roots.operands[-1].append(value_16)
                    value_17 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_14, value_15, value_16)
                    value_18 = value_17 != "file:///"
                    value_12 = value_18
                if value_12:
                    with _roots.heap.statement_context:
                        value_19 = _Cell("t2p: URL requires the selected local file protocol")
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_19)
                        _roots.operands[-1].append(value_20)
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l11234_f5d42100fa_0.get()
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(7.0)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l11235_ae01d340dc_4.get()
                _roots.operands[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(len(value_25.cells))
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_22, value_23, value_29)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198(state, value_31)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a = False
def fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a(state, local_t2p_l11236_740cb51544_0, local_t2p_l11237_50dae9f5d5_1) -> str:
    "Generated function: fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a"
    global _linked_fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a, unit_3617b08e3fdb, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_3617b08e3fdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a = True
    with state._heap.frame(state, (local_t2p_l11236_740cb51544_0, local_t2p_l11237_50dae9f5d5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l11236_740cb51544_0.get()
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_main_paths_ts_ascii_1514_e427821688(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l11238_a4860ed5b4_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11238_a4860ed5b4_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = _roots.keep(len(value_8.cells))
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 >= 8.0
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l11236_740cb51544_0.get()
                    value_15 = _Cell(value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(0.0)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(8.0)
                    _roots.operands[-1].append(value_17)
                    value_18 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_15, value_16, value_17)
                    value_19 = value_18 == "file:///"
                    value_13 = value_19
                if value_13:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l11236_740cb51544_0.get()
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b(state, value_21)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_23)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11239_1876e26a67_24 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l11239_1876e26a67_24
                            value_27 = local_t2p_l11238_a4860ed5b4_5.get()
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            _roots.heap.poll()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l11238_a4860ed5b4_5.get()
                                _roots.operands[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l11239_1876e26a67_24
                                value_37 = _roots.keep(value_36)
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                value_40 = value_39 == 58.0
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = _Cell("t2p: non-file URL protocols need their original owner")
                                        _roots.operands[-1].append(value_41)
                                        value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_41)
                                        _roots.operands[-1].append(value_42)
                                    try:
                                        return ""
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
                                value_43 = local_t2p_l11239_1876e26a67_24
                                value_44 = value_43 + 1.0
                                local_t2p_l11239_1876e26a67_24 = value_44
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_45 = local_t2p_l11236_740cb51544_0.get()
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = fn_t2p_rt_electron_main_paths_ts_decode_178_10dcc6e198(state, value_46)
                local_t2p_l11240_69d4f114ed_47 = value_47
            with _roots.heap.statement_context:
                value_49 = local_t2p_l11237_50dae9f5d5_1.get()
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b(state, value_50)
                local_t2p_l11241_ce56b1f3dc_51 = value_51
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_53 = local_t2p_l11241_ce56b1f3dc_51
                        value_54 = value_53.encode('utf-16-le')
                        def value_55(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_56 = value_55(value_54)
                        local_t2p_l11242_8c38a144ba_56 = _roots.bind(_Cell(value_56))
                    finally:
                        _roots.heap.poll()
                    value_58 = _roots.keep(local_t2p_l11242_8c38a144ba_56)
                    value_59 = _roots.keep(value_58)
                local_t2p_l11243_8c3a80f04e_59 = _roots.bind(_Cell(value_59))
            with _roots.heap.statement_context:
                value_61 = local_t2p_l11238_a4860ed5b4_5.get()
                _roots.operands[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _roots.operands[-1].append(value_62)
                value_63 = _roots.keep(len(value_62.cells))
                value_64 = int(value_63) & ((1 << 64) - 1)
                value_65 = float(value_64)
                value_66 = value_65 > 0.0
                value_67 = value_66
                if value_66:
                    value_68 = local_t2p_l11238_a4860ed5b4_5.get()
                    _roots.operands[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _roots.operands[-1].append(value_69)
                    value_70 = _roots.keep(0.0)
                    if math.isnan(value_70):
                        value_70 = 0
                    elif math.isinf(value_70):
                        value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                    else:
                        value_70 = int(value_70)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_71 < 0 or value_71 >= len(value_69.cells):
                        raise PortableFault(1, None)
                    value_72 = value_69.cells[value_71].get()
                    value_73 = value_72 == 47.0
                    value_67 = value_73
                if value_67:
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l11240_69d4f114ed_47
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_75)
                        return value_76
                else:
                    pass
            try:
                value_77 = -(1.0)
                local_t2p_l11244_34002c261c_77 = value_77
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11245_528671b705_78 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_80 = local_t2p_l11245_528671b705_78
                            value_81 = local_t2p_l11243_8c3a80f04e_59.get()
                            if value_81 is None:
                                raise PortableFault(1, None)
                            value_82 = value_81.get()
                            value_83 = len(value_82.cells)
                            value_84 = int(value_83) & ((1 << 64) - 1)
                            value_85 = float(value_84)
                            value_86 = value_80 < value_85
                            value_87 = value_86
                        finally:
                            _roots.heap.poll()
                        if not value_87:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_88 = local_t2p_l11243_8c3a80f04e_59.get()
                                _roots.operands[-1].append(value_88)
                                if value_88 is None:
                                    raise PortableFault(1, None)
                                value_89 = value_88.get()
                                _roots.operands[-1].append(value_89)
                                value_90 = local_t2p_l11245_528671b705_78
                                value_91 = _roots.keep(value_90)
                                if math.isnan(value_91):
                                    value_91 = 0
                                elif math.isinf(value_91):
                                    value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                else:
                                    value_91 = int(value_91)
                                value_92 = int(value_91) & ((1 << 64) - 1)
                                if value_92 < 0 or value_92 >= len(value_89.cells):
                                    raise PortableFault(1, None)
                                value_93 = value_89.cells[value_92].get()
                                value_94 = value_93 == 47.0
                                if value_94:
                                    try:
                                        value_95 = local_t2p_l11245_528671b705_78
                                        local_t2p_l11244_34002c261c_77 = value_95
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
                                value_96 = local_t2p_l11245_528671b705_78
                                value_97 = value_96 + 1.0
                                local_t2p_l11245_528671b705_78 = value_97
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_98 = local_t2p_l11241_ce56b1f3dc_51
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(0.0)
                _roots.operands[-1].append(value_100)
                value_101 = local_t2p_l11244_34002c261c_77
                value_102 = value_101 + 1.0
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_99, value_100, value_103)
                value_105 = local_t2p_l11240_69d4f114ed_47
                value_106 = value_104 + value_105
                value_107 = _Cell(value_106)
                _roots.operands[-1].append(value_107)
                value_108 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixNormalize_239__234799d257(state, value_107)
                return value_108
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49 = False
def fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49(state, local_t2p_l11246_c00cb5d2d0_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49"
    global _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49, unit_3617b08e3fdb, unit_73e301235121, unit_a3f5c78ce292, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_3617b08e3fdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49 = True
    with state._heap.frame(state, (local_t2p_l11246_c00cb5d2d0_0,)) as _roots:
        try:
            try:
                local_t2p_l11247_d80a1fc36a_1 = ""
            finally:
                _roots.heap.poll()
            try:
                local_t2p_l11248_e20fff5caa_2 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    value_4 = local_t2p_l11246_c00cb5d2d0_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_6 = len(value_5.cells)
                    value_7 = int(value_6) & ((1 << 64) - 1)
                    value_8 = float(value_7)
                    value_9 = value_8 - 1.0
                    local_t2p_l11249_bc80ec4f6b_9 = value_9
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l11249_bc80ec4f6b_9
                            value_12 = value_11 >= 0.0
                            value_13 = value_12
                            if value_12:
                                value_14 = local_t2p_l11248_e20fff5caa_2
                                value_15 = not (value_14)
                                value_13 = value_15
                            value_16 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l11246_c00cb5d2d0_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l11249_bc80ec4f6b_9
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                    local_t2p_l11250_2b167ee5e0_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l11250_2b167ee5e0_23.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                                    value_27 = value_26 != 4
                                    if value_27:
                                        def value_28():
                                            nonlocal local_t2p_l11247_d80a1fc36a_1, local_t2p_l11248_e20fff5caa_2, local_t2p_l11249_bc80ec4f6b_9
                                            with _roots.heap.statement_context:
                                                value_29 = _Cell("t2p: path.resolve needs its non-string argument diagnostic")
                                                _roots.operands[-1].append(value_29)
                                                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                                                _roots.operands[-1].append(value_30)
                                                raise _Return(value_30)
                                        value_28()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_31 = local_t2p_l11250_2b167ee5e0_23.get()
                                            if value_31.tag != 4:
                                                raise PortableFault(1, None)
                                            value_32 = value_31._read(0)
                                            value_33 = value_32.encode('utf-16-le')
                                            def value_34(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_35 = value_34(value_33)
                                            local_t2p_l11251_034eb6382c_35 = _roots.bind(_Cell(value_35))
                                        finally:
                                            _roots.heap.poll()
                                        value_37 = _roots.keep(local_t2p_l11251_034eb6382c_35)
                                        value_38 = _roots.keep(value_37)
                                    local_t2p_l11252_b742e9b8f3_38 = _roots.bind(_Cell(value_38))
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l11252_b742e9b8f3_38.get()
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _roots.keep(len(value_41.cells))
                                    value_43 = int(value_42) & ((1 << 64) - 1)
                                    value_44 = float(value_43)
                                    value_45 = value_44 > 0.0
                                    if value_45:
                                        def value_46():
                                            nonlocal local_t2p_l11247_d80a1fc36a_1, local_t2p_l11248_e20fff5caa_2, local_t2p_l11249_bc80ec4f6b_9
                                            try:
                                                value_47 = local_t2p_l11250_2b167ee5e0_23.get()
                                                if value_47.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_48 = value_47._read(0)
                                                value_49 = value_48 + "/"
                                                value_50 = local_t2p_l11247_d80a1fc36a_1
                                                value_51 = value_49 + value_50
                                                local_t2p_l11247_d80a1fc36a_1 = value_51
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_52 = local_t2p_l11252_b742e9b8f3_38.get()
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                value_54 = 0.0
                                                if math.isnan(value_54):
                                                    value_54 = 0
                                                elif math.isinf(value_54):
                                                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                else:
                                                    value_54 = int(value_54)
                                                value_55 = int(value_54) & ((1 << 64) - 1)
                                                if value_55 < 0 or value_55 >= len(value_53.cells):
                                                    raise PortableFault(1, None)
                                                value_56 = value_53.cells[value_55].get()
                                                value_57 = value_56 == 47.0
                                                local_t2p_l11248_e20fff5caa_2 = value_57
                                            finally:
                                                _roots.heap.poll()
                                        value_46()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l11249_bc80ec4f6b_9
                                value_59 = value_58 - 1.0
                                local_t2p_l11249_bc80ec4f6b_9 = value_59
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_60 = local_t2p_l11248_e20fff5caa_2
                value_61 = _roots.keep(not (value_60))
                if value_61:
                    with _roots.heap.statement_context:
                        value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessWorkin_3018eeaac2(state)
                        value_63 = value_62 + "/"
                        value_64 = local_t2p_l11247_d80a1fc36a_1
                        value_65 = value_63 + value_64
                        local_t2p_l11247_d80a1fc36a_1 = value_65
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l11247_d80a1fc36a_1
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixResolvedPath_1_89d3c8fbba(state, value_67)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_69)
                _roots.operands[-1].append(value_70)
                _roots.operands[0].append(value_70)
                return value_70
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591 = False
def fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591(state, local_t2p_l11253_696b91baf1_0):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591"
    global _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591, unit_3617b08e3fdb, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_3617b08e3fdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591 = True
    with state._heap.frame(state, (local_t2p_l11253_696b91baf1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l11253_696b91baf1_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = _roots.keep(len(value_3.cells))
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l11253_696b91baf1_0.get()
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
                    value_14 = _storage._read_tag_37f69ecb266d05(value_13, _roots.operands[-1])
                    value_15 = value_14 != 4
                    value_8 = value_15
                if value_8:
                    with _roots.heap.statement_context:
                        value_16 = _Cell("t2p: path.extname needs its non-string argument diagnostic")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_16)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            try:
                value_18 = local_t2p_l11253_696b91baf1_0.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = 0.0
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_22 = value_19.cells[value_21].get()
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                local_t2p_l11254_93d805b7cc_23 = _roots.bind(_Cell(value_23))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_25 = local_t2p_l11254_93d805b7cc_23.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                value_27 = value_26 != 4
                if value_27:
                    with _roots.heap.statement_context:
                        value_28 = _Cell("t2p: path.extname requires string input")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_28)
                        _roots.operands[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l11254_93d805b7cc_23.get()
                _roots.operands[-1].append(value_30)
                if value_30.tag != 4:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixExtname_1462___092c563143(state, value_32)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_34)
                _roots.operands[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64 = False
def fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64(state):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64"
    global _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64, unit_124f83b4607b, unit_14928ca5c28c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c790a5ee1f15, unit_d79bc5f7d0bd, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64:
        from pcc_electron.runtime.units.runtime_source import electron_url_authority_2add285b38 as unit_124f83b4607b
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_main_paths_ts_jsMainPath_c41fa67d64 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("/")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_4e441c5848(state)
                        _roots.operands[-1].append(value_8)
                        value_9 = _roots.keep(Type_t2p_rt_electron_main_paths_ts_JsMainPath_48ba1864e3(value_1, value_2, value_3, value_4, value_6, value_7, value_8))
                        local_t2p_l11255_f7e51760dc_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l11255_f7e51760dc_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l11256_e2021c914b_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_14 = [_Cell(item) for item in ("protocol", "host", "hostname", "origin", "href",)]
                        value_15 = _Vector(value_14, 5)
                        local_t2p_l11257_a37ce9aaac_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l11257_a37ce9aaac_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l11258_65cb27368a_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("URL.prototype")
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l11258_65cb27368a_18.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(False)
                _roots.operands[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_23, value_24, value_26, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l11259_a405f3ce27_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = _Cell("URL")
                _roots.operands[-1].append(value_30)
                value_31 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, value_30)
                _roots.operands[-1].append(value_31)
                local_t2p_l11260_fcd23e9822_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l11259_a405f3ce27_28.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l11256_e2021c914b_12.get()
                _roots.operands[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _roots.operands[-1].append(value_37)
                value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_01ae44abf7(state, value_35, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l11260_fcd23e9822_31.get()
                _roots.operands[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _roots.operands[-1].append(value_42)
                value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l11260_fcd23e9822_31.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_49()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba), (state, ))
                value_50 = _roots.keep(value_49())
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l11256_e2021c914b_12.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l11258_65cb27368a_18.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l11259_a405f3ce27_28.get()
                _roots.operands[-1].append(value_56)
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[-1].append(value_57)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                def value_59(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _storage._copy_37f69ecb266d05(value_64, True)
                        value_66 = _Cell(value_65)
                        return value_59(value_61, value_63, value_66)
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d), (state, capture0, capture1, capture2,))
                value_67 = _roots.keep(value_59(value_53, value_55, value_58))
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l11260_fcd23e9822_31.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_44, value_48, value_51, value_68, value_72)
                _roots.operands[-1].append(value_73)
                local_t2p_l11261_b5170cb0ca_73 = _roots.bind(_Cell(value_73))
            with _roots.heap.statement_context:
                value_75 = local_t2p_l11261_b5170cb0ca_73.get()
                _roots.operands[-1].append(value_75)
                value_76 = _storage._read_tag_37f69ecb266d05(value_75, _roots.operands[-1])
                value_77 = value_76 == 6
                if value_77:
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l11261_b5170cb0ca_73.get()
                        _roots.operands[-1].append(value_78)
                        if value_78.tag != 6:
                            raise PortableFault(1, None)
                        value_79 = value_78._read(0)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell("prototype")
                        _roots.operands[-1].append(value_81)
                        value_82 = local_t2p_l11259_a405f3ce27_28.get()
                        _roots.operands[-1].append(value_82)
                        value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell(False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(False)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell(False)
                        _roots.operands[-1].append(value_87)
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_80, value_81, value_84, value_85, value_86, value_87)
                else:
                    pass
            try:
                value_89 = None
                try:
                    value_91 = local_t2p_l11256_e2021c914b_12.get()
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91.get()
                    value_90 = value_92
                except PortableFault as value_93:
                    value_89 = value_93
                    value_90 = None
                value_94 = local_t2p_l11261_b5170cb0ca_73.get()
                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                if value_89 is not None:
                    raise value_89
                value_90._cell(0).value = _storage._store_37f69ecb266d05(value_90._cell(0).value, value_95)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_96 = _roots.keep(None)
                try:
                    value_98 = local_t2p_l11256_e2021c914b_12.get()
                    _roots.operands[-1].append(value_98)
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98.get()
                    _roots.operands[-1].append(value_99)
                    value_97 = value_99
                except PortableFault as value_100:
                    value_96 = value_100
                    value_97 = None
                value_101 = _Cell("join")
                _roots.operands[-1].append(value_101)
                def value_102():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_102()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c), (state, ))
                value_103 = _roots.keep(value_102())
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_101, value_104)
                _roots.operands[-1].append(value_105)
                if value_96 is not None:
                    raise value_96
                value_97._cell(1).value = _storage._store_37f69ecb266d05(value_97._cell(1).value, value_105)
            with _roots.heap.statement_context:
                value_106 = _roots.keep(None)
                try:
                    value_108 = local_t2p_l11256_e2021c914b_12.get()
                    _roots.operands[-1].append(value_108)
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    _roots.operands[-1].append(value_109)
                    value_107 = value_109
                except PortableFault as value_110:
                    value_106 = value_110
                    value_107 = None
                value_111 = _Cell("Path.posix.resolve")
                _roots.operands[-1].append(value_111)
                def value_112():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_4772b9336a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_112()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_4772b9336a, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_4772b9336a), (state, ))
                value_113 = _roots.keep(value_112())
                value_114 = _Cell(value_113)
                _roots.operands[-1].append(value_114)
                value_115 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_111, value_114)
                _roots.operands[-1].append(value_115)
                if value_106 is not None:
                    raise value_106
                value_107._cell(2).value = _storage._store_37f69ecb266d05(value_107._cell(2).value, value_115)
            with _roots.heap.statement_context:
                value_116 = _roots.keep(None)
                try:
                    value_118 = local_t2p_l11256_e2021c914b_12.get()
                    _roots.operands[-1].append(value_118)
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _roots.operands[-1].append(value_119)
                    value_117 = value_119
                except PortableFault as value_120:
                    value_116 = value_120
                    value_117 = None
                value_121 = _Cell("Path.posix.extname")
                _roots.operands[-1].append(value_121)
                def value_122():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_ea66ce81bb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_122()
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_ea66ce81bb, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_ea66ce81bb), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_121, value_124)
                _roots.operands[-1].append(value_125)
                if value_116 is not None:
                    raise value_116
                value_117._cell(3).value = _storage._store_37f69ecb266d05(value_117._cell(3).value, value_125)
            with _roots.heap.statement_context:
                value_126 = _roots.keep(None)
                try:
                    value_128 = local_t2p_l11256_e2021c914b_12.get()
                    _roots.operands[-1].append(value_128)
                    if value_128 is None:
                        raise PortableFault(1, None)
                    value_129 = value_128.get()
                    _roots.operands[-1].append(value_129)
                    value_127 = value_129
                except PortableFault as value_130:
                    value_126 = value_130
                    value_127 = None
                value_131 = _Cell("fileURLToPath")
                _roots.operands[-1].append(value_131)
                value_132 = local_t2p_l11256_e2021c914b_12.get()
                _roots.operands[-1].append(value_132)
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                def value_134(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_135 = capture0.get()
                        value_136 = _Cell(value_135)
                        return value_134(value_136)
                    return _Function(fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49, invoke, clone, state._function_code(fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49), (state, capture0,))
                value_137 = _roots.keep(value_134(value_133))
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsMainNative_0cbbd42baf(state, value_131, value_138)
                _roots.operands[-1].append(value_139)
                if value_126 is not None:
                    raise value_126
                value_127._cell(5).value = _storage._store_37f69ecb266d05(value_127._cell(5).value, value_139)
            try:
                value_140 = local_t2p_l11256_e2021c914b_12.get()
                _roots.operands[0].append(value_140)
                return value_140
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba = False
def fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba(state, local_t2p_l11262_a74da7bf0c_0, local_t2p_l11263_2e00e15b48_1):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba"
    global _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_867ec72cba = True
    with state._heap.frame(state, (local_t2p_l11262_a74da7bf0c_0, local_t2p_l11263_2e00e15b48_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: URL function calls need the native constructor diagnostic")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d = False
def fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d(state, local_t2p_l11264_12a8ce88e0_0, local_t2p_l11265_de0f9b0f3c_1, local_t2p_l11266_fca5411fe8_2, local_t2p_l11267_14fdad0ebb_3, local_t2p_l11268_2477662d20_4):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d"
    global _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d, unit_124f83b4607b, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d:
        from pcc_electron.runtime.units.runtime_source import electron_url_authority_2add285b38 as unit_124f83b4607b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_5223f6048d = True
    with state._heap.frame(state, (local_t2p_l11264_12a8ce88e0_0, local_t2p_l11265_de0f9b0f3c_1, local_t2p_l11266_fca5411fe8_2, local_t2p_l11267_14fdad0ebb_3, local_t2p_l11268_2477662d20_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l11268_2477662d20_4.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(len(value_7.cells))
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 == 0.0
                if value_11:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("The \"url\" argument must be specified")
                            _roots.operands[-1].append(value_14)
                            value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_13, value_14)
                            _roots.operands[-1].append(value_15)
                            local_t2p_l11269_9685cff30a_15 = _roots.bind(_Cell(value_15))
                        with _roots.heap.statement_context:
                            value_17 = local_t2p_l11269_9685cff30a_15.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell("code")
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell("ERR_MISSING_ARGS")
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_19, value_20, value_23)
                        with _roots.heap.statement_context:
                            value_25 = local_t2p_l11269_9685cff30a_15.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_27)
                            _roots.operands[-1].append(value_28)
                            _roots.operands[0].append(value_28)
                            return value_28
                else:
                    pass
            with _roots.heap.statement_context:
                value_29 = local_t2p_l11268_2477662d20_4.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = _roots.keep(0.0)
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_35)
                local_t2p_l11270_588752fd64_36 = value_36
            try:
                value_38 = local_t2p_l11268_2477662d20_4.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_42 > 1.0
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l11268_2477662d20_4.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_47 = 1.0
                    if math.isnan(value_47):
                        value_47 = 0
                    elif math.isinf(value_47):
                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                    else:
                        value_47 = int(value_47)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    if value_48 < 0 or value_48 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_49 = value_46.cells[value_48].get()
                    value_50 = _storage._read_tag_37f69ecb266d05(value_49, None)
                    value_51 = value_50 != 0
                    value_44 = value_51
                local_t2p_l11271_d27ca19e89_51 = value_44
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_53 = local_t2p_l11271_d27ca19e89_51
                if value_53:
                    value_55 = local_t2p_l11268_2477662d20_4.get()
                    _roots.operands[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _roots.operands[-1].append(value_56)
                    value_57 = _roots.keep(1.0)
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_59 = value_56.cells[value_58].get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_61)
                    value_54 = value_62
                else:
                    value_54 = ""
                local_t2p_l11272_eb3f91e622_62 = value_54
            with _roots.heap.statement_context:
                value_64 = local_t2p_l11271_d27ca19e89_51
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l11272_eb3f91e622_62
                    value_67 = value_66 == ""
                    value_65 = value_67
                if value_65:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                            _roots.operands[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell("Invalid URL")
                            _roots.operands[-1].append(value_70)
                            value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_69, value_70)
                            _roots.operands[-1].append(value_71)
                            local_t2p_l11273_408898725e_71 = _roots.bind(_Cell(value_71))
                        with _roots.heap.statement_context:
                            value_73 = local_t2p_l11273_408898725e_71.get()
                            _roots.operands[-1].append(value_73)
                            value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                            _roots.operands[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _roots.operands[-1].append(value_75)
                            value_76 = _Cell("code")
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell("ERR_INVALID_URL")
                            _roots.operands[-1].append(value_77)
                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_75, value_76, value_79)
                        with _roots.heap.statement_context:
                            value_81 = local_t2p_l11273_408898725e_71.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                            _roots.operands[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _roots.operands[-1].append(value_83)
                            value_84 = _Cell("input")
                            _roots.operands[-1].append(value_84)
                            value_85 = local_t2p_l11270_588752fd64_36
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_83, value_84, value_88)
                        with _roots.heap.statement_context:
                            value_90 = local_t2p_l11273_408898725e_71.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = _Cell("base")
                            _roots.operands[-1].append(value_93)
                            value_94 = local_t2p_l11272_eb3f91e622_62
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_92, value_93, value_97)
                        with _roots.heap.statement_context:
                            value_99 = local_t2p_l11273_408898725e_71.get()
                            _roots.operands[-1].append(value_99)
                            value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_101)
                            _roots.operands[-1].append(value_102)
                            _roots.operands[0].append(value_102)
                            return value_102
                else:
                    pass
            with _roots.heap.statement_context:
                value_103 = local_t2p_l11266_fca5411fe8_2.get()
                _roots.operands[-1].append(value_103)
                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                _roots.operands[-1].append(value_104)
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = _Cell("URL")
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l11265_de0f9b0f3c_1.get()
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                value_109 = _Cell(False)
                _roots.operands[-1].append(value_109)
                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsHostObject_17886____2b803c377c(state, value_105, value_106, value_108, value_109)
                _roots.operands[-1].append(value_110)
                local_t2p_l11274_7e47ccbcbc_110 = _roots.bind(_Cell(value_110))
            with _roots.heap.statement_context:
                value_112 = local_t2p_l11272_eb3f91e622_62
                value_113 = value_112 == ""
                value_114 = value_113
                if value_113:
                    with _roots.heap.scope_context:
                        try:
                            value_115 = local_t2p_l11270_588752fd64_36
                            value_116 = value_115.encode('utf-16-le')
                            def value_117(raw):
                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                            value_118 = value_117(value_116)
                            local_t2p_l11275_b044c08e33_118 = _roots.bind(_Cell(value_118))
                        finally:
                            _roots.heap.poll()
                        value_120 = _roots.keep(local_t2p_l11275_b044c08e33_118)
                        value_121 = _roots.keep(value_120)
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121.get()
                    _roots.operands[-1].append(value_122)
                    value_123 = _roots.keep(len(value_122.cells))
                    value_124 = int(value_123) & ((1 << 64) - 1)
                    value_125 = float(value_124)
                    value_126 = value_125 < 5.0
                    value_127 = value_126
                    if not value_126:
                        value_128 = local_t2p_l11270_588752fd64_36
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(0.0)
                        _roots.operands[-1].append(value_130)
                        value_131 = _Cell(5.0)
                        _roots.operands[-1].append(value_131)
                        value_132 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_129, value_130, value_131)
                        value_133 = value_132 != "file:"
                        value_127 = value_133
                    value_114 = value_127
                if value_114:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_134 = local_t2p_l11270_588752fd64_36
                            value_135 = _Cell(value_134)
                            _roots.operands[-1].append(value_135)
                            value_136 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_135)
                            _roots.operands[-1].append(value_136)
                            local_t2p_l11276_66f723b015_136 = _roots.bind(_Cell(value_136))
                        with _roots.heap.statement_context:
                            value_138 = local_t2p_l11264_12a8ce88e0_0.get()
                            _roots.operands[-1].append(value_138)
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            _roots.operands[-1].append(value_139)
                            value_140 = (value_139._fields[6].get() if value_139._addressed & (1 << 6) else value_139._fields[6])
                            _roots.operands[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _roots.operands[-1].append(value_141)
                            value_142 = local_t2p_l11274_7e47ccbcbc_110.get()
                            _roots.operands[-1].append(value_142)
                            value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                            _roots.operands[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _roots.operands[-1].append(value_144)
                            with _roots.heap.scope_context:
                                try:
                                    value_145 = local_t2p_l11276_66f723b015_136.get()
                                    value_146 = unit_124f83b4607b.Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1("", "", False, value_145)
                                    local_t2p_l11277_c915392560_146 = _roots.bind(_Cell(value_146))
                                finally:
                                    _roots.heap.poll()
                                value_148 = _roots.keep(local_t2p_l11277_c915392560_146)
                                value_149 = _roots.keep(value_148)
                            value_150 = _Cell(value_149)
                            _roots.operands[-1].append(value_150)
                            value_151 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, value_141, value_144, value_150)
                else:
                    with _roots.heap.statement_context:
                        value_152 = local_t2p_l11271_d27ca19e89_51
                        value_153 = value_152
                        if value_152:
                            with _roots.heap.scope_context:
                                try:
                                    value_154 = local_t2p_l11272_eb3f91e622_62
                                    value_155 = value_154.encode('utf-16-le')
                                    def value_156(raw):
                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                    value_157 = value_156(value_155)
                                    local_t2p_l11278_bd9cbeb927_157 = _roots.bind(_Cell(value_157))
                                finally:
                                    _roots.heap.poll()
                                value_159 = _roots.keep(local_t2p_l11278_bd9cbeb927_157)
                                value_160 = _roots.keep(value_159)
                            if value_160 is None:
                                raise PortableFault(1, None)
                            value_161 = value_160.get()
                            _roots.operands[-1].append(value_161)
                            value_162 = _roots.keep(len(value_161.cells))
                            value_163 = int(value_162) & ((1 << 64) - 1)
                            value_164 = float(value_163)
                            value_165 = value_164 >= 7.0
                            value_166 = value_165
                            if value_165:
                                value_167 = local_t2p_l11272_eb3f91e622_62
                                value_168 = _Cell(value_167)
                                _roots.operands[-1].append(value_168)
                                value_169 = _Cell(0.0)
                                _roots.operands[-1].append(value_169)
                                value_170 = _Cell(7.0)
                                _roots.operands[-1].append(value_170)
                                value_171 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_168, value_169, value_170)
                                value_172 = value_171 == "http://"
                                value_166 = value_172
                            value_173 = value_166
                            if not value_166:
                                with _roots.heap.scope_context:
                                    try:
                                        value_174 = local_t2p_l11272_eb3f91e622_62
                                        value_175 = value_174.encode('utf-16-le')
                                        def value_176(raw):
                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                        value_177 = value_176(value_175)
                                        local_t2p_l11279_d352437ee1_177 = _roots.bind(_Cell(value_177))
                                    finally:
                                        _roots.heap.poll()
                                    value_179 = _roots.keep(local_t2p_l11279_d352437ee1_177)
                                    value_180 = _roots.keep(value_179)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _roots.operands[-1].append(value_181)
                                value_182 = _roots.keep(len(value_181.cells))
                                value_183 = int(value_182) & ((1 << 64) - 1)
                                value_184 = float(value_183)
                                value_185 = value_184 >= 8.0
                                value_186 = value_185
                                if value_185:
                                    value_187 = local_t2p_l11272_eb3f91e622_62
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = _Cell(0.0)
                                    _roots.operands[-1].append(value_189)
                                    value_190 = _Cell(8.0)
                                    _roots.operands[-1].append(value_190)
                                    value_191 = fn_t2p_rt_electron_main_paths_ts_cut_1156___f0a9deb4cb(state, value_188, value_189, value_190)
                                    value_192 = value_191 == "https://"
                                    value_186 = value_192
                                value_173 = value_186
                            value_153 = value_173
                        if value_153:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_193 = local_t2p_l11272_eb3f91e622_62
                                    value_194 = _Cell(value_193)
                                    _roots.operands[-1].append(value_194)
                                    value_195 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_194)
                                    _roots.operands[-1].append(value_195)
                                    local_t2p_l11280_8c9be22dac_195 = _roots.bind(_Cell(value_195))
                                with _roots.heap.statement_context:
                                    value_197 = local_t2p_l11270_588752fd64_36
                                    value_198 = _Cell(value_197)
                                    _roots.operands[-1].append(value_198)
                                    value_199 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainR_75ebea6c3a(state, value_198)
                                    value_200 = _roots.keep(not (value_199))
                                    if value_200:
                                        def value_201():
                                            nonlocal local_t2p_l11270_588752fd64_36, local_t2p_l11271_d27ca19e89_51, local_t2p_l11272_eb3f91e622_62
                                            with _roots.heap.statement_context:
                                                value_202 = _Cell("t2p: HTTP relative URL needs its wider path protocol")
                                                _roots.operands[-1].append(value_202)
                                                value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_202)
                                                _roots.operands[-1].append(value_203)
                                                raise _Return(value_203)
                                        value_201()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_204 = local_t2p_l11264_12a8ce88e0_0.get()
                                    _roots.operands[-1].append(value_204)
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    _roots.operands[-1].append(value_205)
                                    value_206 = (value_205._fields[6].get() if value_205._addressed & (1 << 6) else value_205._fields[6])
                                    _roots.operands[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _roots.operands[-1].append(value_207)
                                    value_208 = local_t2p_l11274_7e47ccbcbc_110.get()
                                    _roots.operands[-1].append(value_208)
                                    value_209 = _storage._copy_37f69ecb266d05(value_208, False)
                                    _roots.operands[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _roots.operands[-1].append(value_210)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_211 = local_t2p_l11280_8c9be22dac_195.get()
                                            if value_211 is None:
                                                raise PortableFault(1, None)
                                            value_212 = value_211.get()
                                            value_213 = (value_212._fields[3].get() if value_212._addressed & (1 << 3) else value_212._fields[3])
                                            value_214 = local_t2p_l11270_588752fd64_36
                                            value_215 = value_213 + value_214
                                            value_216 = local_t2p_l11270_588752fd64_36
                                            value_217 = local_t2p_l11280_8c9be22dac_195.get()
                                            value_218 = unit_124f83b4607b.Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1(value_215, value_216, False, value_217)
                                            local_t2p_l11281_04c432e27d_218 = _roots.bind(_Cell(value_218))
                                        finally:
                                            _roots.heap.poll()
                                        value_220 = _roots.keep(local_t2p_l11281_04c432e27d_218)
                                        value_221 = _roots.keep(value_220)
                                    value_222 = _Cell(value_221)
                                    _roots.operands[-1].append(value_222)
                                    value_223 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, value_207, value_210, value_222)
                        else:
                            with _roots.heap.statement_context:
                                value_224 = local_t2p_l11270_588752fd64_36
                                value_225 = _Cell(value_224)
                                _roots.operands[-1].append(value_225)
                                value_226 = local_t2p_l11272_eb3f91e622_62
                                value_227 = _Cell(value_226)
                                _roots.operands[-1].append(value_227)
                                value_228 = fn_t2p_rt_electron_main_paths_ts_resolve_26_cc949fdc1a(state, value_225, value_227)
                                local_t2p_l11282_31b4bd4203_228 = value_228
                            with _roots.heap.statement_context:
                                value_230 = local_t2p_l11264_12a8ce88e0_0.get()
                                _roots.operands[-1].append(value_230)
                                if value_230 is None:
                                    raise PortableFault(1, None)
                                value_231 = value_230.get()
                                _roots.operands[-1].append(value_231)
                                value_232 = (value_231._fields[6].get() if value_231._addressed & (1 << 6) else value_231._fields[6])
                                _roots.operands[-1].append(value_232)
                                value_233 = _Cell(value_232)
                                _roots.operands[-1].append(value_233)
                                value_234 = local_t2p_l11274_7e47ccbcbc_110.get()
                                _roots.operands[-1].append(value_234)
                                value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                                _roots.operands[-1].append(value_235)
                                value_236 = _Cell(value_235)
                                _roots.operands[-1].append(value_236)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_237 = local_t2p_l11282_31b4bd4203_228
                                        def value_238():
                                            nonlocal local_t2p_l11270_588752fd64_36, local_t2p_l11271_d27ca19e89_51, local_t2p_l11272_eb3f91e622_62, local_t2p_l11282_31b4bd4203_228
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_239 = unit_124f83b4607b.Type_t2p_rt_electron_url_authority_ts_JsAutho_e0d69dbbd8("file:", "", "", "null")
                                                    local_t2p_l11283_7220dec6f7_239 = _roots.bind(_Cell(value_239))
                                                finally:
                                                    _roots.heap.poll()
                                                value_241 = _roots.keep(local_t2p_l11283_7220dec6f7_239)
                                                value_242 = _roots.keep(value_241)
                                            return value_242
                                        value_243 = _roots.keep(value_238())
                                        value_244 = _roots.keep(unit_124f83b4607b.Type_t2p_rt_electron_url_authority_ts_JsMainU_8909e510e1("", value_237, True, value_243))
                                        local_t2p_l11284_4254a5945a_244 = _roots.bind(_Cell(value_244))
                                    value_246 = _roots.keep(local_t2p_l11284_4254a5945a_244)
                                    value_247 = _roots.keep(value_246)
                                value_248 = _Cell(value_247)
                                _roots.operands[-1].append(value_248)
                                value_249 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_4785e9d282(state, value_233, value_236, value_248)
            try:
                value_250 = local_t2p_l11274_7e47ccbcbc_110.get()
                value_251 = _storage._copy_37f69ecb266d05(value_250, False)
                _roots.operands[0].append(value_251)
                return value_251
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c = False
def fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c(state, local_t2p_l11285_12c6967836_0, local_t2p_l11286_bc90296495_1):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c"
    global _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c, unit_3617b08e3fdb, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c:
        from pcc_node_runtime.runtime.units.runtime_source import posix_path_e706ac62e8 as unit_3617b08e3fdb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_abe17a6e6c = True
    with state._heap.frame(state, (local_t2p_l11285_12c6967836_0, local_t2p_l11286_bc90296495_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l11287_6352ce5633_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l11287_6352ce5633_3)
                    value_6 = _roots.keep(value_5)
                local_t2p_l11288_6c55b37d50_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11289_014e0ef734_7 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l11289_014e0ef734_7
                            value_10 = local_t2p_l11286_bc90296495_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            _roots.heap.poll()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l11286_bc90296495_1.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l11289_014e0ef734_7
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                    local_t2p_l11290_2348a1205f_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l11290_2348a1205f_23.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._read_tag_37f69ecb266d05(value_25, _roots.operands[-1])
                                    value_27 = value_26 != 4
                                    if value_27:
                                        def value_28():
                                            nonlocal local_t2p_l11289_014e0ef734_7
                                            with _roots.heap.statement_context:
                                                value_29 = _Cell("t2p: non-string path.join arguments need native diagnostics")
                                                _roots.operands[-1].append(value_29)
                                                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                                                _roots.operands[-1].append(value_30)
                                                raise _Return(value_30)
                                        value_28()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l11288_6c55b37d50_6.get()
                                    _roots.operands[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = local_t2p_l11290_2348a1205f_23.get()
                                    _roots.operands[-1].append(value_33)
                                    if value_33.tag != 4:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    value_35 = _roots.keep(value_32.capacity)
                                    try:
                                        value_32.cells.append(_Cell(value_34))
                                        value_36 = _roots.keep(len(value_32.cells))
                                        value_32.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                                        if value_32.capacity != value_35:
                                            value_32.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_37 = local_t2p_l11289_014e0ef734_7
                                value_38 = value_37 + 1.0
                                local_t2p_l11289_014e0ef734_7 = value_38
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_39 = local_t2p_l11288_6c55b37d50_6.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_3617b08e3fdb.fn_t2p_rt_posix_path_ts_posixJoin_913____78f1cbabce(state, value_40)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_42)
                _roots.operands[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_paths_ts_t2p_static_4772b9336a(state, local_t2p_l11291_ef75367132_0, local_t2p_l11292_4d329fb47f_1, local_t2p_l11293_f8060cc944_2, local_t2p_l11294_34a05e1223_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_4772b9336a"
    with state._heap.frame(state, (local_t2p_l11291_ef75367132_0, local_t2p_l11292_4d329fb47f_1, local_t2p_l11293_f8060cc944_2, local_t2p_l11294_34a05e1223_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11294_34a05e1223_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_paths_ts_posixResol_d10a597c49(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_main_paths_ts_t2p_static_ea66ce81bb(state, local_t2p_l11295_ce006c1563_0, local_t2p_l11296_7e618e5fb6_1, local_t2p_l11297_99da22f137_2, local_t2p_l11298_d44f95e8ec_3):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_ea66ce81bb"
    with state._heap.frame(state, (local_t2p_l11295_ce006c1563_0, local_t2p_l11296_7e618e5fb6_1, local_t2p_l11297_99da22f137_2, local_t2p_l11298_d44f95e8ec_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l11298_d44f95e8ec_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_main_paths_ts_mainExtnam_21726d2591(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49 = False
def fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49(state, local_t2p_l11299_f0d0df5516_0, local_t2p_l11300_14b7f81ad3_1, local_t2p_l11301_5db87a4d73_2):
    "Generated function: fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49"
    global _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49, unit_124f83b4607b, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49:
        from pcc_electron.runtime.units.runtime_source import electron_url_authority_2add285b38 as unit_124f83b4607b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_main_paths_ts_t2p_static_dfa6ee2b49 = True
    with state._heap.frame(state, (local_t2p_l11299_f0d0df5516_0, local_t2p_l11300_14b7f81ad3_1, local_t2p_l11301_5db87a4d73_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l11301_5db87a4d73_2.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 != 1.0
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: fileURLToPath options require their native profile")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                        _roots.operands[0].append(value_11)
                        return value_11
                else:
                    pass
            try:
                value_12 = local_t2p_l11301_5db87a4d73_2.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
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
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                local_t2p_l11302_39aef5fbb8_17 = _roots.bind(_Cell(value_17))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_19 = local_t2p_l11302_39aef5fbb8_17.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 == 4
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l11302_39aef5fbb8_17.get()
                        _roots.operands[-1].append(value_22)
                        if value_22.tag != 4:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = fn_t2p_rt_electron_main_paths_ts_filePath_2_d15159762b(state, value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_26)
                        _roots.operands[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l11299_f0d0df5516_0.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l11302_39aef5fbb8_17.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_3bad1c70ba(state, value_31, value_34)
                value_36 = _roots.keep(not (value_35))
                if value_36:
                    with _roots.heap.statement_context:
                        value_37 = _Cell("t2p: fileURLToPath needs its original same-owner URL value")
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_37)
                        _roots.operands[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = local_t2p_l11299_f0d0df5516_0.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l11302_39aef5fbb8_17.get()
                _roots.operands[-1].append(value_43)
                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainU_5a15c59b60(state, value_42, value_45)
                _roots.operands[-1].append(value_46)
                local_t2p_l11303_045e9e3b7c_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l11303_045e9e3b7c_46.get()
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                value_51 = _roots.keep(not (value_50))
                if value_51:
                    with _roots.heap.statement_context:
                        value_52 = _Cell("t2p: non-file URL conversion needs its native diagnostic")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_52)
                        _roots.operands[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l11303_045e9e3b7c_46.get()
                _roots.operands[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _roots.operands[-1].append(value_55)
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_57)
                _roots.operands[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
