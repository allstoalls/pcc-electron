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
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
                                local_t2p_l10270_6ffe55cd10_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10270_6ffe55cd10_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
                                local_t2p_l10271_d9fedba818_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10271_d9fedba818_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createEmpty", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10272_200e8e5542_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10272_200e8e5542_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromPath", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10273_f52e6ea105_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10273_f52e6ea105_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBitmap", 2.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10274_f12d0fb8ed_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10274_f12d0fb8ed_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBuffer", 3.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10275_6d4dbfd0ac_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10275_6d4dbfd0ac_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromDataURL", 4.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10276_6843cbd0e0_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10276_6843cbd0e0_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromNamedImage", 5.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10277_39f2deb561_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10277_39f2deb561_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createMenuSymbol", 6.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10278_3bda31d8d8_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10278_3bda31d8d8_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createThumbnailFromPath", 7.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10279_d9484b39e6_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10279_d9484b39e6_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toPNG", 8.0, "toPNG", 0.0, "function toPNG() { [native code] }", False)
                                local_t2p_l10280_8e61c4e315_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10280_8e61c4e315_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toJPEG", 9.0, "toJPEG", 0.0, "function toJPEG() { [native code] }", False)
                                local_t2p_l10281_9cebd4b151_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10281_9cebd4b151_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toBitmap", 10.0, "toBitmap", 0.0, "function toBitmap() { [native code] }", False)
                                local_t2p_l10282_87dc824b34_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10282_87dc824b34_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getBitmap", 11.0, "getBitmap", 0.0, "function getBitmap() { [native code] }", False)
                                local_t2p_l10283_dba020ff73_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10283_dba020ff73_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getScaleFactors", 12.0, "getScaleFactors", 0.0, "function getScaleFactors() { [native code] }", False)
                                local_t2p_l10284_2869f1db73_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10284_2869f1db73_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getNativeHandle", 13.0, "getNativeHandle", 0.0, "function getNativeHandle() { [native code] }", False)
                                local_t2p_l10285_11075989e7_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10285_11075989e7_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toDataURL", 14.0, "toDataURL", 0.0, "function toDataURL() { [native code] }", False)
                                local_t2p_l10286_35dc6e48ed_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10286_35dc6e48ed_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isEmpty", 15.0, "isEmpty", 0.0, "function isEmpty() { [native code] }", False)
                                local_t2p_l10287_38caeff0c5_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10287_38caeff0c5_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getSize", 16.0, "getSize", 0.0, "function getSize() { [native code] }", False)
                                local_t2p_l10288_c683d17f3e_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10288_c683d17f3e_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.setTemplateImage", 17.0, "setTemplateImage", 0.0, "function setTemplateImage() { [native code] }", False)
                                local_t2p_l10289_88ad8c99d7_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10289_88ad8c99d7_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isTemplateImage", 18.0, "isTemplateImage", 0.0, "function isTemplateImage() { [native code] }", False)
                                local_t2p_l10290_d6819144bf_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10290_d6819144bf_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.get", 19.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10291_426511cc06_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10291_426511cc06_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.set", 20.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10292_1cd8e53b54_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10292_1cd8e53b54_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.resize", 21.0, "resize", 0.0, "function resize() { [native code] }", False)
                                local_t2p_l10293_5bd766310c_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10293_5bd766310c_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.crop", 22.0, "crop", 0.0, "function crop() { [native code] }", False)
                                local_t2p_l10294_108fdf5491_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10294_108fdf5491_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getAspectRatio", 23.0, "getAspectRatio", 0.0, "function getAspectRatio() { [native code] }", False)
                                local_t2p_l10295_40428a0502_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10295_40428a0502_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.addRepresentation", 24.0, "addRepresentation", 0.0, "function addRepresentation() { [native code] }", False)
                                local_t2p_l10296_2c309400d0_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10296_2c309400d0_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.prototype.constructor", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
                                local_t2p_l10297_4d9e08b6ec_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10297_4d9e08b6ec_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.destroy", 27.0, "destroy", 0.0, "function destroy() { [native code] }", False)
                                local_t2p_l10298_3dd625a881_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10298_3dd625a881_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.isDestroyed", 28.0, "isDestroyed", 0.0, "function isDestroyed() { [native code] }", False)
                                local_t2p_l10299_c0b636c9a0_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10299_c0b636c9a0_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setImage", 29.0, "setImage", 0.0, "function setImage() { [native code] }", False)
                                local_t2p_l10300_102c7fb772_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10300_102c7fb772_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setPressedImage", 30.0, "setPressedImage", 0.0, "function setPressedImage() { [native code] }", False)
                                local_t2p_l10301_bad2f6cad0_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10301_bad2f6cad0_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setToolTip", 31.0, "setToolTip", 0.0, "function setToolTip() { [native code] }", False)
                                local_t2p_l10302_4c658258e6_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l10302_4c658258e6_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setTitle", 32.0, "setTitle", 0.0, "function setTitle() { [native code] }", False)
                                local_t2p_l10303_2048f9c5b3_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l10303_2048f9c5b3_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getTitle", 33.0, "getTitle", 0.0, "function getTitle() { [native code] }", False)
                                local_t2p_l10304_47dd1635a4_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l10304_47dd1635a4_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setIgnoreDoubleClickEvents", 34.0, "setIgnoreDoubleClickEvents", 0.0, "function setIgnoreDoubleClickEvents() { [native code] }", False)
                                local_t2p_l10305_5260920e1f_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l10305_5260920e1f_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getIgnoreDoubleClickEvents", 35.0, "getIgnoreDoubleClickEvents", 0.0, "function getIgnoreDoubleClickEvents() { [native code] }", False)
                                local_t2p_l10306_0452c610c3_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l10306_0452c610c3_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.displayBalloon", 36.0, "displayBalloon", 0.0, "function displayBalloon() { [native code] }", False)
                                local_t2p_l10307_beb7d74b20_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l10307_beb7d74b20_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.removeBalloon", 37.0, "removeBalloon", 0.0, "function removeBalloon() { [native code] }", False)
                                local_t2p_l10308_536db9b243_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l10308_536db9b243_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.focus", 38.0, "focus", 0.0, "function focus() { [native code] }", False)
                                local_t2p_l10309_9fde724776_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l10309_9fde724776_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.popUpContextMenu", 39.0, "popUpContextMenu", 0.0, "function popUpContextMenu() { [native code] }", False)
                                local_t2p_l10310_0aecc101fe_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l10310_0aecc101fe_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.closeContextMenu", 40.0, "closeContextMenu", 0.0, "function closeContextMenu() { [native code] }", False)
                                local_t2p_l10311_15174a0c83_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l10311_15174a0c83_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setContextMenu", 41.0, "setContextMenu", 0.0, "function setContextMenu() { [native code] }", False)
                                local_t2p_l10312_6fa9649048_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l10312_6fa9649048_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getBounds", 42.0, "getBounds", 0.0, "function getBounds() { [native code] }", False)
                                local_t2p_l10313_4467832a38_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l10313_4467832a38_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getGUID", 43.0, "getGUID", 0.0, "function getGUID() { [native code] }", False)
                                local_t2p_l10314_52d66a6acb_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l10314_52d66a6acb_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.constructor", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
                                local_t2p_l10315_23e31edc4b_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l10315_23e31edc4b_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeEventEmitter.prototype.constructor", 44.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10316_e014a62ff8_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l10316_e014a62ff8_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        value_236 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235], 47))
                        local_t2p_l10317_ee14dadcb5_236 = _roots.bind(_Cell(value_236))
                    value_238 = _roots.keep(local_t2p_l10317_ee14dadcb5_236)
                    value_239 = _roots.keep(value_238)
                _roots.operands[0].append(value_239)
                return value_239
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state):
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createEmpty", True, True, True, False)
                                local_t2p_l10318_a40cc606d6_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10318_a40cc606d6_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromPath", True, True, True, False)
                                local_t2p_l10319_d8aa1b2c93_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10319_d8aa1b2c93_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBitmap", True, True, True, False)
                                local_t2p_l10320_723a821aff_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10320_723a821aff_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBuffer", True, True, True, False)
                                local_t2p_l10321_34d233b779_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10321_34d233b779_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromDataURL", True, True, True, False)
                                local_t2p_l10322_c5470bf3cb_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10322_c5470bf3cb_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromNamedImage", True, True, True, False)
                                local_t2p_l10323_b190c2aa4a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10323_b190c2aa4a_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createMenuSymbol", True, True, True, False)
                                local_t2p_l10324_66df733f87_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10324_66df733f87_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createThumbnailFromPath", True, True, True, False)
                                local_t2p_l10325_c8d82e2917_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10325_c8d82e2917_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toPNG", True, True, True, False)
                                local_t2p_l10326_88cc9910df_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10326_88cc9910df_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toJPEG", True, True, True, False)
                                local_t2p_l10327_34f577bd1e_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10327_34f577bd1e_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toBitmap", True, True, True, False)
                                local_t2p_l10328_7a0913c5f2_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10328_7a0913c5f2_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getBitmap", True, True, True, False)
                                local_t2p_l10329_15c42c5ef7_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10329_15c42c5ef7_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getScaleFactors", True, True, True, False)
                                local_t2p_l10330_109bf4a32f_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10330_109bf4a32f_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getNativeHandle", True, True, True, False)
                                local_t2p_l10331_74767459bd_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10331_74767459bd_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toDataURL", True, True, True, False)
                                local_t2p_l10332_9da63603bf_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10332_9da63603bf_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isEmpty", True, True, True, False)
                                local_t2p_l10333_4d0ef49727_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10333_4d0ef49727_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getSize", True, True, True, False)
                                local_t2p_l10334_c99d2857a2_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10334_c99d2857a2_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "setTemplateImage", True, True, True, False)
                                local_t2p_l10335_2818e3be8e_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10335_2818e3be8e_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isTemplateImage", True, True, True, False)
                                local_t2p_l10336_268df3c2cc_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10336_268df3c2cc_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isMacTemplateImage", True, True, False, True)
                                local_t2p_l10337_0879cbe4af_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10337_0879cbe4af_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "resize", True, True, True, False)
                                local_t2p_l10338_30e761df34_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10338_30e761df34_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "crop", True, True, True, False)
                                local_t2p_l10339_f99d48cce0_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10339_f99d48cce0_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getAspectRatio", True, True, True, False)
                                local_t2p_l10340_fc12f51408_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10340_fc12f51408_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "addRepresentation", True, True, True, False)
                                local_t2p_l10341_b908cb912e_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10341_b908cb912e_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.prototype", "constructor", False, True, True, False)
                                local_t2p_l10342_c92833b950_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10342_c92833b950_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "length", False, True, False, False)
                                local_t2p_l10343_5b3c59b0dc_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10343_5b3c59b0dc_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "name", False, True, False, False)
                                local_t2p_l10344_4c8bc5a8b9_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10344_4c8bc5a8b9_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "prototype", False, False, True, False)
                                local_t2p_l10345_38901f589e_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10345_38901f589e_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "length", False, True, False, False)
                                local_t2p_l10346_f5ec9054fc_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10346_f5ec9054fc_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "name", False, True, False, False)
                                local_t2p_l10347_8e0f3a3af0_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10347_8e0f3a3af0_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "prototype", False, False, True, False)
                                local_t2p_l10348_d115d6b0a6_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10348_d115d6b0a6_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "destroy", True, True, True, False)
                                local_t2p_l10349_bc8eea4eae_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10349_bc8eea4eae_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "isDestroyed", True, True, True, False)
                                local_t2p_l10350_5206cee900_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l10350_5206cee900_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setImage", True, True, True, False)
                                local_t2p_l10351_ea4357e3b4_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l10351_ea4357e3b4_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setPressedImage", True, True, True, False)
                                local_t2p_l10352_98c3829717_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l10352_98c3829717_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setToolTip", True, True, True, False)
                                local_t2p_l10353_fca45a4a25_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l10353_fca45a4a25_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setTitle", True, True, True, False)
                                local_t2p_l10354_a3042a4e90_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l10354_a3042a4e90_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getTitle", True, True, True, False)
                                local_t2p_l10355_6ed1326749_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l10355_6ed1326749_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setIgnoreDoubleClickEvents", True, True, True, False)
                                local_t2p_l10356_08ef337d27_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l10356_08ef337d27_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getIgnoreDoubleClickEvents", True, True, True, False)
                                local_t2p_l10357_a9bafc0046_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l10357_a9bafc0046_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "displayBalloon", True, True, True, False)
                                local_t2p_l10358_e10aae27db_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l10358_e10aae27db_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "removeBalloon", True, True, True, False)
                                local_t2p_l10359_3920e7f4b2_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l10359_3920e7f4b2_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "focus", True, True, True, False)
                                local_t2p_l10360_d0d9ca0eb9_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l10360_d0d9ca0eb9_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "popUpContextMenu", True, True, True, False)
                                local_t2p_l10361_7a357dcb35_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l10361_7a357dcb35_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "closeContextMenu", True, True, True, False)
                                local_t2p_l10362_dde7c035fc_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l10362_dde7c035fc_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setContextMenu", True, True, True, False)
                                local_t2p_l10363_38217d978e_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l10363_38217d978e_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getBounds", True, True, True, False)
                                local_t2p_l10364_6470bd4245_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l10364_6470bd4245_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getGUID", True, True, True, False)
                                local_t2p_l10365_3bc07635c6_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l10365_3bc07635c6_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "constructor", False, True, True, False)
                                local_t2p_l10366_f1d3219cd8_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l10366_f1d3219cd8_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeEventEmitter.prototype", "constructor", False, True, True, False)
                                local_t2p_l10367_e26ae2a3ab_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l10367_e26ae2a3ab_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        value_251 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50))
                        local_t2p_l10368_ebdccdb847_251 = _roots.bind(_Cell(value_251))
                    value_253 = _roots.keep(local_t2p_l10368_ebdccdb847_251)
                    value_254 = _roots.keep(value_253)
                _roots.operands[0].append(value_254)
                return value_254
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322(state) -> None:
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
