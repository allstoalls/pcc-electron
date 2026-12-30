# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636393664363136373635356637343732363137393566366436353734363136343631373436313566373437335f73346137333434363537333662373436663730346536313734363937363635346436353734363836663634356633393338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_identity_689f6a6273(self):
        return self._cell(1)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(2)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(3)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(4)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(5)

class Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356636393664363136373635356637343732363137393566366436353734363136343631373436313566373437335f733461373334343635373336623734366637303465363137343639373636353530373236663730363537323734373935663337333433363334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(3)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

def fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1(state):
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_j_e68fa6f4a1"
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
                                value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
                                local_t2p_l21834_e36fa19688_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l21834_e36fa19688_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
                                local_t2p_l21835_8fc60b53d0_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l21835_8fc60b53d0_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createEmpty", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21836_a15f950509_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l21836_a15f950509_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromPath", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21837_7cbc3a1bfb_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l21837_7cbc3a1bfb_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBitmap", 2.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21838_0cf9bdf9cd_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l21838_0cf9bdf9cd_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBuffer", 3.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21839_667a2e6ae3_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l21839_667a2e6ae3_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromDataURL", 4.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21840_70db0c920d_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l21840_70db0c920d_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromNamedImage", 5.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21841_9cf165aac6_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l21841_9cf165aac6_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createMenuSymbol", 6.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21842_f855a9f497_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l21842_f855a9f497_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createThumbnailFromPath", 7.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21843_af28398906_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l21843_af28398906_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toPNG", 8.0, "toPNG", 0.0, "function toPNG() { [native code] }", False)
                                local_t2p_l21844_83b160ca43_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l21844_83b160ca43_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toJPEG", 9.0, "toJPEG", 0.0, "function toJPEG() { [native code] }", False)
                                local_t2p_l21845_0533e078e8_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l21845_0533e078e8_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toBitmap", 10.0, "toBitmap", 0.0, "function toBitmap() { [native code] }", False)
                                local_t2p_l21846_2440d744b9_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l21846_2440d744b9_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getBitmap", 11.0, "getBitmap", 0.0, "function getBitmap() { [native code] }", False)
                                local_t2p_l21847_e602cad672_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l21847_e602cad672_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getScaleFactors", 12.0, "getScaleFactors", 0.0, "function getScaleFactors() { [native code] }", False)
                                local_t2p_l21848_2a6498bf9f_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l21848_2a6498bf9f_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getNativeHandle", 13.0, "getNativeHandle", 0.0, "function getNativeHandle() { [native code] }", False)
                                local_t2p_l21849_fc1998c584_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l21849_fc1998c584_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toDataURL", 14.0, "toDataURL", 0.0, "function toDataURL() { [native code] }", False)
                                local_t2p_l21850_49d93a5990_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l21850_49d93a5990_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isEmpty", 15.0, "isEmpty", 0.0, "function isEmpty() { [native code] }", False)
                                local_t2p_l21851_064a99c722_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l21851_064a99c722_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getSize", 16.0, "getSize", 0.0, "function getSize() { [native code] }", False)
                                local_t2p_l21852_19dcefcee6_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l21852_19dcefcee6_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.setTemplateImage", 17.0, "setTemplateImage", 0.0, "function setTemplateImage() { [native code] }", False)
                                local_t2p_l21853_956f1980ba_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l21853_956f1980ba_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isTemplateImage", 18.0, "isTemplateImage", 0.0, "function isTemplateImage() { [native code] }", False)
                                local_t2p_l21854_617e0006bf_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l21854_617e0006bf_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.get", 19.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l21855_03f26d5f96_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l21855_03f26d5f96_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.set", 20.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l21856_aef239513c_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l21856_aef239513c_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.resize", 21.0, "resize", 0.0, "function resize() { [native code] }", False)
                                local_t2p_l21857_5343283e8b_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l21857_5343283e8b_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.crop", 22.0, "crop", 0.0, "function crop() { [native code] }", False)
                                local_t2p_l21858_06a73c5026_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l21858_06a73c5026_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getAspectRatio", 23.0, "getAspectRatio", 0.0, "function getAspectRatio() { [native code] }", False)
                                local_t2p_l21859_87f009026f_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l21859_87f009026f_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.addRepresentation", 24.0, "addRepresentation", 0.0, "function addRepresentation() { [native code] }", False)
                                local_t2p_l21860_e617c61e1c_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l21860_e617c61e1c_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.prototype.constructor", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
                                local_t2p_l21861_5ef99ae3be_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l21861_5ef99ae3be_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.destroy", 27.0, "destroy", 0.0, "function destroy() { [native code] }", False)
                                local_t2p_l21862_dc42f58131_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l21862_dc42f58131_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.isDestroyed", 28.0, "isDestroyed", 0.0, "function isDestroyed() { [native code] }", False)
                                local_t2p_l21863_4730f3f58d_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l21863_4730f3f58d_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setImage", 29.0, "setImage", 0.0, "function setImage() { [native code] }", False)
                                local_t2p_l21864_5ea59bdb8d_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l21864_5ea59bdb8d_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setPressedImage", 30.0, "setPressedImage", 0.0, "function setPressedImage() { [native code] }", False)
                                local_t2p_l21865_aedba0cbb3_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l21865_aedba0cbb3_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setToolTip", 31.0, "setToolTip", 0.0, "function setToolTip() { [native code] }", False)
                                local_t2p_l21866_3b5b58680a_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l21866_3b5b58680a_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setTitle", 32.0, "setTitle", 0.0, "function setTitle() { [native code] }", False)
                                local_t2p_l21867_fc322d4c6d_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l21867_fc322d4c6d_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getTitle", 33.0, "getTitle", 0.0, "function getTitle() { [native code] }", False)
                                local_t2p_l21868_a2c5f957d4_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l21868_a2c5f957d4_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setIgnoreDoubleClickEvents", 34.0, "setIgnoreDoubleClickEvents", 0.0, "function setIgnoreDoubleClickEvents() { [native code] }", False)
                                local_t2p_l21869_6def70f1c9_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l21869_6def70f1c9_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getIgnoreDoubleClickEvents", 35.0, "getIgnoreDoubleClickEvents", 0.0, "function getIgnoreDoubleClickEvents() { [native code] }", False)
                                local_t2p_l21870_8ea436df25_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l21870_8ea436df25_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.displayBalloon", 36.0, "displayBalloon", 0.0, "function displayBalloon() { [native code] }", False)
                                local_t2p_l21871_f2da53128c_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l21871_f2da53128c_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.removeBalloon", 37.0, "removeBalloon", 0.0, "function removeBalloon() { [native code] }", False)
                                local_t2p_l21872_56bfa5c81c_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l21872_56bfa5c81c_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.focus", 38.0, "focus", 0.0, "function focus() { [native code] }", False)
                                local_t2p_l21873_b0674e9669_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l21873_b0674e9669_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.popUpContextMenu", 39.0, "popUpContextMenu", 0.0, "function popUpContextMenu() { [native code] }", False)
                                local_t2p_l21874_7b240761c3_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l21874_7b240761c3_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.closeContextMenu", 40.0, "closeContextMenu", 0.0, "function closeContextMenu() { [native code] }", False)
                                local_t2p_l21875_06ec03cb1b_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l21875_06ec03cb1b_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setContextMenu", 41.0, "setContextMenu", 0.0, "function setContextMenu() { [native code] }", False)
                                local_t2p_l21876_bc59ff72ce_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l21876_bc59ff72ce_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getBounds", 42.0, "getBounds", 0.0, "function getBounds() { [native code] }", False)
                                local_t2p_l21877_275b7b1977_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l21877_275b7b1977_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getGUID", 43.0, "getGUID", 0.0, "function getGUID() { [native code] }", False)
                                local_t2p_l21878_cf0b6c2221_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l21878_cf0b6c2221_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.constructor", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
                                local_t2p_l21879_97d358d15c_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l21879_97d358d15c_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeEventEmitter.prototype.constructor", 44.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l21880_89664bf8ff_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l21880_89664bf8ff_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235], 47))
                        local_t2p_l21881_aaebb5d930_236 = _roots.bind(_Cell(value_236))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_238 = _roots.keep(local_t2p_l21881_aaebb5d930_236)
                    value_239 = value_238
                _roots.operands[0].append(value_239)
                return value_239
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state):
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135"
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
                                value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createEmpty", True, True, True, False)
                                local_t2p_l21882_889f58050f_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l21882_889f58050f_1)
                            value_4 = value_3
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromPath", True, True, True, False)
                                local_t2p_l21883_94d76c6409_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l21883_94d76c6409_6)
                            value_9 = value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBitmap", True, True, True, False)
                                local_t2p_l21884_64954cba41_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l21884_64954cba41_11)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBuffer", True, True, True, False)
                                local_t2p_l21885_e67e82d121_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l21885_e67e82d121_16)
                            value_19 = value_18
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromDataURL", True, True, True, False)
                                local_t2p_l21886_2b7744363b_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l21886_2b7744363b_21)
                            value_24 = value_23
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromNamedImage", True, True, True, False)
                                local_t2p_l21887_d9466fe98a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l21887_d9466fe98a_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createMenuSymbol", True, True, True, False)
                                local_t2p_l21888_4a4e50efe2_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l21888_4a4e50efe2_31)
                            value_34 = value_33
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createThumbnailFromPath", True, True, True, False)
                                local_t2p_l21889_1a8ecf7e6b_36 = _roots.bind(_Cell(value_36))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = _roots.keep(local_t2p_l21889_1a8ecf7e6b_36)
                            value_39 = value_38
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toPNG", True, True, True, False)
                                local_t2p_l21890_ee5c624310_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l21890_ee5c624310_41)
                            value_44 = value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toJPEG", True, True, True, False)
                                local_t2p_l21891_db214b344d_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l21891_db214b344d_46)
                            value_49 = value_48
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toBitmap", True, True, True, False)
                                local_t2p_l21892_292888e678_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l21892_292888e678_51)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getBitmap", True, True, True, False)
                                local_t2p_l21893_5a35accf55_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l21893_5a35accf55_56)
                            value_59 = value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getScaleFactors", True, True, True, False)
                                local_t2p_l21894_96f2bfe644_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l21894_96f2bfe644_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getNativeHandle", True, True, True, False)
                                local_t2p_l21895_a8b76c7d5f_66 = _roots.bind(_Cell(value_66))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = _roots.keep(local_t2p_l21895_a8b76c7d5f_66)
                            value_69 = value_68
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toDataURL", True, True, True, False)
                                local_t2p_l21896_fa070cf107_71 = _roots.bind(_Cell(value_71))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = _roots.keep(local_t2p_l21896_fa070cf107_71)
                            value_74 = value_73
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isEmpty", True, True, True, False)
                                local_t2p_l21897_58c6b366c7_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l21897_58c6b366c7_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getSize", True, True, True, False)
                                local_t2p_l21898_e5589f1758_81 = _roots.bind(_Cell(value_81))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_83 = _roots.keep(local_t2p_l21898_e5589f1758_81)
                            value_84 = value_83
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "setTemplateImage", True, True, True, False)
                                local_t2p_l21899_a393d8c97b_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l21899_a393d8c97b_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isTemplateImage", True, True, True, False)
                                local_t2p_l21900_1af6893de3_91 = _roots.bind(_Cell(value_91))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l21900_1af6893de3_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isMacTemplateImage", True, True, False, True)
                                local_t2p_l21901_2b06e6877c_96 = _roots.bind(_Cell(value_96))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l21901_2b06e6877c_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "resize", True, True, True, False)
                                local_t2p_l21902_da0c11050f_101 = _roots.bind(_Cell(value_101))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_103 = _roots.keep(local_t2p_l21902_da0c11050f_101)
                            value_104 = value_103
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "crop", True, True, True, False)
                                local_t2p_l21903_caedb7be9a_106 = _roots.bind(_Cell(value_106))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = _roots.keep(local_t2p_l21903_caedb7be9a_106)
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getAspectRatio", True, True, True, False)
                                local_t2p_l21904_814030fdae_111 = _roots.bind(_Cell(value_111))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_113 = _roots.keep(local_t2p_l21904_814030fdae_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "addRepresentation", True, True, True, False)
                                local_t2p_l21905_d1ee85b165_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l21905_d1ee85b165_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.prototype", "constructor", False, True, True, False)
                                local_t2p_l21906_73f449bab9_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l21906_73f449bab9_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "length", False, True, False, False)
                                local_t2p_l21907_8797e4debd_126 = _roots.bind(_Cell(value_126))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_128 = _roots.keep(local_t2p_l21907_8797e4debd_126)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "name", False, True, False, False)
                                local_t2p_l21908_9f6b8c1a35_131 = _roots.bind(_Cell(value_131))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_133 = _roots.keep(local_t2p_l21908_9f6b8c1a35_131)
                            value_134 = value_133
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "prototype", False, False, True, False)
                                local_t2p_l21909_42d28a1488_136 = _roots.bind(_Cell(value_136))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l21909_42d28a1488_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "length", False, True, False, False)
                                local_t2p_l21910_d08f99ae6d_141 = _roots.bind(_Cell(value_141))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_143 = _roots.keep(local_t2p_l21910_d08f99ae6d_141)
                            value_144 = value_143
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "name", False, True, False, False)
                                local_t2p_l21911_d5d3daa625_146 = _roots.bind(_Cell(value_146))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_148 = _roots.keep(local_t2p_l21911_d5d3daa625_146)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "prototype", False, False, True, False)
                                local_t2p_l21912_5f45614d99_151 = _roots.bind(_Cell(value_151))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_153 = _roots.keep(local_t2p_l21912_5f45614d99_151)
                            value_154 = value_153
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "destroy", True, True, True, False)
                                local_t2p_l21913_e0cbc05c6f_156 = _roots.bind(_Cell(value_156))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_158 = _roots.keep(local_t2p_l21913_e0cbc05c6f_156)
                            value_159 = value_158
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "isDestroyed", True, True, True, False)
                                local_t2p_l21914_0513a93019_161 = _roots.bind(_Cell(value_161))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_163 = _roots.keep(local_t2p_l21914_0513a93019_161)
                            value_164 = value_163
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setImage", True, True, True, False)
                                local_t2p_l21915_536ffd2b56_166 = _roots.bind(_Cell(value_166))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_168 = _roots.keep(local_t2p_l21915_536ffd2b56_166)
                            value_169 = value_168
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setPressedImage", True, True, True, False)
                                local_t2p_l21916_08c8983335_171 = _roots.bind(_Cell(value_171))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l21916_08c8983335_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setToolTip", True, True, True, False)
                                local_t2p_l21917_0b9b8bd62a_176 = _roots.bind(_Cell(value_176))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = _roots.keep(local_t2p_l21917_0b9b8bd62a_176)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setTitle", True, True, True, False)
                                local_t2p_l21918_357626f476_181 = _roots.bind(_Cell(value_181))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = _roots.keep(local_t2p_l21918_357626f476_181)
                            value_184 = value_183
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getTitle", True, True, True, False)
                                local_t2p_l21919_d4d32fa0d3_186 = _roots.bind(_Cell(value_186))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_188 = _roots.keep(local_t2p_l21919_d4d32fa0d3_186)
                            value_189 = value_188
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setIgnoreDoubleClickEvents", True, True, True, False)
                                local_t2p_l21920_9c6f903f2f_191 = _roots.bind(_Cell(value_191))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = _roots.keep(local_t2p_l21920_9c6f903f2f_191)
                            value_194 = value_193
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getIgnoreDoubleClickEvents", True, True, True, False)
                                local_t2p_l21921_060b7329d5_196 = _roots.bind(_Cell(value_196))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = _roots.keep(local_t2p_l21921_060b7329d5_196)
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "displayBalloon", True, True, True, False)
                                local_t2p_l21922_d4e4e93b22_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l21922_d4e4e93b22_201)
                            value_204 = value_203
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "removeBalloon", True, True, True, False)
                                local_t2p_l21923_b8c526e3e2_206 = _roots.bind(_Cell(value_206))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = _roots.keep(local_t2p_l21923_b8c526e3e2_206)
                            value_209 = value_208
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "focus", True, True, True, False)
                                local_t2p_l21924_8ec303d0f9_211 = _roots.bind(_Cell(value_211))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_213 = _roots.keep(local_t2p_l21924_8ec303d0f9_211)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "popUpContextMenu", True, True, True, False)
                                local_t2p_l21925_8030af8e27_216 = _roots.bind(_Cell(value_216))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = _roots.keep(local_t2p_l21925_8030af8e27_216)
                            value_219 = value_218
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "closeContextMenu", True, True, True, False)
                                local_t2p_l21926_17667bf8b2_221 = _roots.bind(_Cell(value_221))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_223 = _roots.keep(local_t2p_l21926_17667bf8b2_221)
                            value_224 = value_223
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setContextMenu", True, True, True, False)
                                local_t2p_l21927_3e6c4fd662_226 = _roots.bind(_Cell(value_226))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_228 = _roots.keep(local_t2p_l21927_3e6c4fd662_226)
                            value_229 = value_228
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getBounds", True, True, True, False)
                                local_t2p_l21928_dfcdd1008c_231 = _roots.bind(_Cell(value_231))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_233 = _roots.keep(local_t2p_l21928_dfcdd1008c_231)
                            value_234 = value_233
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getGUID", True, True, True, False)
                                local_t2p_l21929_d1668dbab9_236 = _roots.bind(_Cell(value_236))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = _roots.keep(local_t2p_l21929_d1668dbab9_236)
                            value_239 = value_238
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "constructor", False, True, True, False)
                                local_t2p_l21930_bbf13013fb_241 = _roots.bind(_Cell(value_241))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_243 = _roots.keep(local_t2p_l21930_bbf13013fb_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeEventEmitter.prototype", "constructor", False, True, True, False)
                                local_t2p_l21931_21d19f24ac_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l21931_21d19f24ac_246)
                            value_249 = value_248
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l21932_c973ed57eb_251 = _roots.bind(_Cell(value_251))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_253 = _roots.keep(local_t2p_l21932_c973ed57eb_251)
                    value_254 = value_253
                _roots.operands[0].append(value_254)
                return value_254
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322(state) -> None:
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
