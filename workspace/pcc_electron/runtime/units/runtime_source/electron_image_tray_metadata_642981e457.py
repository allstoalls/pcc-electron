# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f696d6167655f747261795f6d657461646174615f7473_s4a734465736b746f704e61746976654d6574686f645f3938"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f696d6167655f747261795f6d657461646174615f7473_s4a734465736b746f704e617469766550726f70657274795f37343634"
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
    try:
        value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
        local_t2p_l1_135d58562b_6 = _Cell(value_6)
        value_8 = local_t2p_l1_135d58562b_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createEmpty", 0.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromPath", 1.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBitmap", 2.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l4_683efe3e44_21 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromBuffer", 3.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromDataURL", 4.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l6_67104717c4_31 = _Cell(value_31)
        value_33 = local_t2p_l6_67104717c4_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createFromNamedImage", 5.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l7_cf2c831fd4_36 = _Cell(value_36)
        value_38 = local_t2p_l7_cf2c831fd4_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createMenuSymbol", 6.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l8_73d7c64049_41 = _Cell(value_41)
        value_43 = local_t2p_l8_73d7c64049_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("nativeImage.createThumbnailFromPath", 7.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l9_48b1474cb7_46 = _Cell(value_46)
        value_48 = local_t2p_l9_48b1474cb7_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toPNG", 8.0, "toPNG", 0.0, "function toPNG() { [native code] }", False)
        local_t2p_l10_bfb1783f2d_51 = _Cell(value_51)
        value_53 = local_t2p_l10_bfb1783f2d_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toJPEG", 9.0, "toJPEG", 0.0, "function toJPEG() { [native code] }", False)
        local_t2p_l11_3de17e38ad_56 = _Cell(value_56)
        value_58 = local_t2p_l11_3de17e38ad_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toBitmap", 10.0, "toBitmap", 0.0, "function toBitmap() { [native code] }", False)
        local_t2p_l12_ce5cecb714_61 = _Cell(value_61)
        value_63 = local_t2p_l12_ce5cecb714_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getBitmap", 11.0, "getBitmap", 0.0, "function getBitmap() { [native code] }", False)
        local_t2p_l13_7c5e0b83ce_66 = _Cell(value_66)
        value_68 = local_t2p_l13_7c5e0b83ce_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getScaleFactors", 12.0, "getScaleFactors", 0.0, "function getScaleFactors() { [native code] }", False)
        local_t2p_l14_1e0578a88a_71 = _Cell(value_71)
        value_73 = local_t2p_l14_1e0578a88a_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getNativeHandle", 13.0, "getNativeHandle", 0.0, "function getNativeHandle() { [native code] }", False)
        local_t2p_l15_c11a0aeb31_76 = _Cell(value_76)
        value_78 = local_t2p_l15_c11a0aeb31_76
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.toDataURL", 14.0, "toDataURL", 0.0, "function toDataURL() { [native code] }", False)
        local_t2p_l16_0ee134e0ea_81 = _Cell(value_81)
        value_83 = local_t2p_l16_0ee134e0ea_81
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isEmpty", 15.0, "isEmpty", 0.0, "function isEmpty() { [native code] }", False)
        local_t2p_l17_abcbcd630c_86 = _Cell(value_86)
        value_88 = local_t2p_l17_abcbcd630c_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getSize", 16.0, "getSize", 0.0, "function getSize() { [native code] }", False)
        local_t2p_l18_8601e4b9fd_91 = _Cell(value_91)
        value_93 = local_t2p_l18_8601e4b9fd_91
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.setTemplateImage", 17.0, "setTemplateImage", 0.0, "function setTemplateImage() { [native code] }", False)
        local_t2p_l19_4c1a73dcb3_96 = _Cell(value_96)
        value_98 = local_t2p_l19_4c1a73dcb3_96
        value_99 = value_98
        value_100 = _Cell(value_99)
        value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isTemplateImage", 18.0, "isTemplateImage", 0.0, "function isTemplateImage() { [native code] }", False)
        local_t2p_l20_414de710bd_101 = _Cell(value_101)
        value_103 = local_t2p_l20_414de710bd_101
        value_104 = value_103
        value_105 = _Cell(value_104)
        value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.get", 19.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l21_5df930dc86_106 = _Cell(value_106)
        value_108 = local_t2p_l21_5df930dc86_106
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.isMacTemplateImage.set", 20.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l22_ac72df1520_111 = _Cell(value_111)
        value_113 = local_t2p_l22_ac72df1520_111
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.resize", 21.0, "resize", 0.0, "function resize() { [native code] }", False)
        local_t2p_l23_70c7383ef8_116 = _Cell(value_116)
        value_118 = local_t2p_l23_70c7383ef8_116
        value_119 = value_118
        value_120 = _Cell(value_119)
        value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.crop", 22.0, "crop", 0.0, "function crop() { [native code] }", False)
        local_t2p_l24_80c640f929_121 = _Cell(value_121)
        value_123 = local_t2p_l24_80c640f929_121
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.getAspectRatio", 23.0, "getAspectRatio", 0.0, "function getAspectRatio() { [native code] }", False)
        local_t2p_l25_e68f9c066f_126 = _Cell(value_126)
        value_128 = local_t2p_l25_e68f9c066f_126
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.instance.addRepresentation", 24.0, "addRepresentation", 0.0, "function addRepresentation() { [native code] }", False)
        local_t2p_l26_3953cfda15_131 = _Cell(value_131)
        value_133 = local_t2p_l26_3953cfda15_131
        value_134 = value_133
        value_135 = _Cell(value_134)
        value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeImage.prototype.constructor", 25.0, "NativeImage", 0.0, "function NativeImage() { [native code] }", True)
        local_t2p_l27_bbe1d21ecf_136 = _Cell(value_136)
        value_138 = local_t2p_l27_bbe1d21ecf_136
        value_139 = value_138
        value_140 = _Cell(value_139)
        value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.destroy", 27.0, "destroy", 0.0, "function destroy() { [native code] }", False)
        local_t2p_l28_fa5f01525c_141 = _Cell(value_141)
        value_143 = local_t2p_l28_fa5f01525c_141
        value_144 = value_143
        value_145 = _Cell(value_144)
        value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.isDestroyed", 28.0, "isDestroyed", 0.0, "function isDestroyed() { [native code] }", False)
        local_t2p_l29_4c5d1997b2_146 = _Cell(value_146)
        value_148 = local_t2p_l29_4c5d1997b2_146
        value_149 = value_148
        value_150 = _Cell(value_149)
        value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setImage", 29.0, "setImage", 0.0, "function setImage() { [native code] }", False)
        local_t2p_l30_f4b3324412_151 = _Cell(value_151)
        value_153 = local_t2p_l30_f4b3324412_151
        value_154 = value_153
        value_155 = _Cell(value_154)
        value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setPressedImage", 30.0, "setPressedImage", 0.0, "function setPressedImage() { [native code] }", False)
        local_t2p_l31_c45a39a612_156 = _Cell(value_156)
        value_158 = local_t2p_l31_c45a39a612_156
        value_159 = value_158
        value_160 = _Cell(value_159)
        value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setToolTip", 31.0, "setToolTip", 0.0, "function setToolTip() { [native code] }", False)
        local_t2p_l32_adacdc6612_161 = _Cell(value_161)
        value_163 = local_t2p_l32_adacdc6612_161
        value_164 = value_163
        value_165 = _Cell(value_164)
        value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setTitle", 32.0, "setTitle", 0.0, "function setTitle() { [native code] }", False)
        local_t2p_l33_2273933e52_166 = _Cell(value_166)
        value_168 = local_t2p_l33_2273933e52_166
        value_169 = value_168
        value_170 = _Cell(value_169)
        value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getTitle", 33.0, "getTitle", 0.0, "function getTitle() { [native code] }", False)
        local_t2p_l34_ff37ecc8ca_171 = _Cell(value_171)
        value_173 = local_t2p_l34_ff37ecc8ca_171
        value_174 = value_173
        value_175 = _Cell(value_174)
        value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setIgnoreDoubleClickEvents", 34.0, "setIgnoreDoubleClickEvents", 0.0, "function setIgnoreDoubleClickEvents() { [native code] }", False)
        local_t2p_l35_b2aa569bbd_176 = _Cell(value_176)
        value_178 = local_t2p_l35_b2aa569bbd_176
        value_179 = value_178
        value_180 = _Cell(value_179)
        value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getIgnoreDoubleClickEvents", 35.0, "getIgnoreDoubleClickEvents", 0.0, "function getIgnoreDoubleClickEvents() { [native code] }", False)
        local_t2p_l36_817f2a98e4_181 = _Cell(value_181)
        value_183 = local_t2p_l36_817f2a98e4_181
        value_184 = value_183
        value_185 = _Cell(value_184)
        value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.displayBalloon", 36.0, "displayBalloon", 0.0, "function displayBalloon() { [native code] }", False)
        local_t2p_l37_91a9f6584d_186 = _Cell(value_186)
        value_188 = local_t2p_l37_91a9f6584d_186
        value_189 = value_188
        value_190 = _Cell(value_189)
        value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.removeBalloon", 37.0, "removeBalloon", 0.0, "function removeBalloon() { [native code] }", False)
        local_t2p_l38_1ba6fabe56_191 = _Cell(value_191)
        value_193 = local_t2p_l38_1ba6fabe56_191
        value_194 = value_193
        value_195 = _Cell(value_194)
        value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.focus", 38.0, "focus", 0.0, "function focus() { [native code] }", False)
        local_t2p_l39_f5e4bdac94_196 = _Cell(value_196)
        value_198 = local_t2p_l39_f5e4bdac94_196
        value_199 = value_198
        value_200 = _Cell(value_199)
        value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.popUpContextMenu", 39.0, "popUpContextMenu", 0.0, "function popUpContextMenu() { [native code] }", False)
        local_t2p_l40_8779ef86a9_201 = _Cell(value_201)
        value_203 = local_t2p_l40_8779ef86a9_201
        value_204 = value_203
        value_205 = _Cell(value_204)
        value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.closeContextMenu", 40.0, "closeContextMenu", 0.0, "function closeContextMenu() { [native code] }", False)
        local_t2p_l41_2e65edf862_206 = _Cell(value_206)
        value_208 = local_t2p_l41_2e65edf862_206
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.setContextMenu", 41.0, "setContextMenu", 0.0, "function setContextMenu() { [native code] }", False)
        local_t2p_l42_cf6373f4d7_211 = _Cell(value_211)
        value_213 = local_t2p_l42_cf6373f4d7_211
        value_214 = value_213
        value_215 = _Cell(value_214)
        value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getBounds", 42.0, "getBounds", 0.0, "function getBounds() { [native code] }", False)
        local_t2p_l43_afdf41e8b9_216 = _Cell(value_216)
        value_218 = local_t2p_l43_afdf41e8b9_216
        value_219 = value_218
        value_220 = _Cell(value_219)
        value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.getGUID", 43.0, "getGUID", 0.0, "function getGUID() { [native code] }", False)
        local_t2p_l44_98e87f3811_221 = _Cell(value_221)
        value_223 = local_t2p_l44_98e87f3811_221
        value_224 = value_223
        value_225 = _Cell(value_224)
        value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Tray.prototype.constructor", 26.0, "Tray", 0.0, "function Tray() { [native code] }", True)
        local_t2p_l45_43479e4ff3_226 = _Cell(value_226)
        value_228 = local_t2p_l45_43479e4ff3_226
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeEventEmitter.prototype.constructor", 44.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l46_1d7e83e9bb_231 = _Cell(value_231)
        value_233 = local_t2p_l46_1d7e83e9bb_231
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235], 47)
        local_t2p_l47_e24738c294_236 = _Cell(value_236)
        value_238 = local_t2p_l47_e24738c294_236
        value_239 = value_238
        return value_239
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135(state):
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_j_a9af105135"
    try:
        value_1 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createEmpty", True, True, True, False)
        local_t2p_l48_6e13c3f6c3_1 = _Cell(value_1)
        value_3 = local_t2p_l48_6e13c3f6c3_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromPath", True, True, True, False)
        local_t2p_l49_dfa465f779_6 = _Cell(value_6)
        value_8 = local_t2p_l49_dfa465f779_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBitmap", True, True, True, False)
        local_t2p_l50_a93244f920_11 = _Cell(value_11)
        value_13 = local_t2p_l50_a93244f920_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromBuffer", True, True, True, False)
        local_t2p_l51_495981ac44_16 = _Cell(value_16)
        value_18 = local_t2p_l51_495981ac44_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromDataURL", True, True, True, False)
        local_t2p_l52_4223434bf1_21 = _Cell(value_21)
        value_23 = local_t2p_l52_4223434bf1_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createFromNamedImage", True, True, True, False)
        local_t2p_l53_5fc9cb59f5_26 = _Cell(value_26)
        value_28 = local_t2p_l53_5fc9cb59f5_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createMenuSymbol", True, True, True, False)
        local_t2p_l54_0591951947_31 = _Cell(value_31)
        value_33 = local_t2p_l54_0591951947_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("nativeImage", "createThumbnailFromPath", True, True, True, False)
        local_t2p_l55_88de113ff7_36 = _Cell(value_36)
        value_38 = local_t2p_l55_88de113ff7_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toPNG", True, True, True, False)
        local_t2p_l56_3eec12e389_41 = _Cell(value_41)
        value_43 = local_t2p_l56_3eec12e389_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toJPEG", True, True, True, False)
        local_t2p_l57_b6d032597d_46 = _Cell(value_46)
        value_48 = local_t2p_l57_b6d032597d_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toBitmap", True, True, True, False)
        local_t2p_l58_6c79e4146d_51 = _Cell(value_51)
        value_53 = local_t2p_l58_6c79e4146d_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getBitmap", True, True, True, False)
        local_t2p_l59_1390630493_56 = _Cell(value_56)
        value_58 = local_t2p_l59_1390630493_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getScaleFactors", True, True, True, False)
        local_t2p_l60_9f8a8b22eb_61 = _Cell(value_61)
        value_63 = local_t2p_l60_9f8a8b22eb_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getNativeHandle", True, True, True, False)
        local_t2p_l61_2f58a2b6a6_66 = _Cell(value_66)
        value_68 = local_t2p_l61_2f58a2b6a6_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "toDataURL", True, True, True, False)
        local_t2p_l62_b3013a9588_71 = _Cell(value_71)
        value_73 = local_t2p_l62_b3013a9588_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isEmpty", True, True, True, False)
        local_t2p_l63_db453540ac_76 = _Cell(value_76)
        value_78 = local_t2p_l63_db453540ac_76
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getSize", True, True, True, False)
        local_t2p_l64_adcd6ff785_81 = _Cell(value_81)
        value_83 = local_t2p_l64_adcd6ff785_81
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "setTemplateImage", True, True, True, False)
        local_t2p_l65_f9c133897b_86 = _Cell(value_86)
        value_88 = local_t2p_l65_f9c133897b_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isTemplateImage", True, True, True, False)
        local_t2p_l66_5e235f308e_91 = _Cell(value_91)
        value_93 = local_t2p_l66_5e235f308e_91
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "isMacTemplateImage", True, True, False, True)
        local_t2p_l67_c324e1f797_96 = _Cell(value_96)
        value_98 = local_t2p_l67_c324e1f797_96
        value_99 = value_98
        value_100 = _Cell(value_99)
        value_101 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "resize", True, True, True, False)
        local_t2p_l68_7c1e8a52bd_101 = _Cell(value_101)
        value_103 = local_t2p_l68_7c1e8a52bd_101
        value_104 = value_103
        value_105 = _Cell(value_104)
        value_106 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "crop", True, True, True, False)
        local_t2p_l69_b7c6e616fa_106 = _Cell(value_106)
        value_108 = local_t2p_l69_b7c6e616fa_106
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "getAspectRatio", True, True, True, False)
        local_t2p_l70_df915044d4_111 = _Cell(value_111)
        value_113 = local_t2p_l70_df915044d4_111
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.instance", "addRepresentation", True, True, True, False)
        local_t2p_l71_410ee583b3_116 = _Cell(value_116)
        value_118 = local_t2p_l71_410ee583b3_116
        value_119 = value_118
        value_120 = _Cell(value_119)
        value_121 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage.prototype", "constructor", False, True, True, False)
        local_t2p_l72_8a8b358134_121 = _Cell(value_121)
        value_123 = local_t2p_l72_8a8b358134_121
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "length", False, True, False, False)
        local_t2p_l73_0c46b7f83c_126 = _Cell(value_126)
        value_128 = local_t2p_l73_0c46b7f83c_126
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "name", False, True, False, False)
        local_t2p_l74_dfd2936577_131 = _Cell(value_131)
        value_133 = local_t2p_l74_dfd2936577_131
        value_134 = value_133
        value_135 = _Cell(value_134)
        value_136 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeImage", "prototype", False, False, True, False)
        local_t2p_l75_8904cfc5f1_136 = _Cell(value_136)
        value_138 = local_t2p_l75_8904cfc5f1_136
        value_139 = value_138
        value_140 = _Cell(value_139)
        value_141 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "length", False, True, False, False)
        local_t2p_l76_7abea40ec6_141 = _Cell(value_141)
        value_143 = local_t2p_l76_7abea40ec6_141
        value_144 = value_143
        value_145 = _Cell(value_144)
        value_146 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "name", False, True, False, False)
        local_t2p_l77_93acd82ba8_146 = _Cell(value_146)
        value_148 = local_t2p_l77_93acd82ba8_146
        value_149 = value_148
        value_150 = _Cell(value_149)
        value_151 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray", "prototype", False, False, True, False)
        local_t2p_l78_74f2c69a00_151 = _Cell(value_151)
        value_153 = local_t2p_l78_74f2c69a00_151
        value_154 = value_153
        value_155 = _Cell(value_154)
        value_156 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "destroy", True, True, True, False)
        local_t2p_l79_e582939d8a_156 = _Cell(value_156)
        value_158 = local_t2p_l79_e582939d8a_156
        value_159 = value_158
        value_160 = _Cell(value_159)
        value_161 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "isDestroyed", True, True, True, False)
        local_t2p_l80_57d75c6e32_161 = _Cell(value_161)
        value_163 = local_t2p_l80_57d75c6e32_161
        value_164 = value_163
        value_165 = _Cell(value_164)
        value_166 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setImage", True, True, True, False)
        local_t2p_l81_ac80d6242e_166 = _Cell(value_166)
        value_168 = local_t2p_l81_ac80d6242e_166
        value_169 = value_168
        value_170 = _Cell(value_169)
        value_171 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setPressedImage", True, True, True, False)
        local_t2p_l82_620cd159b2_171 = _Cell(value_171)
        value_173 = local_t2p_l82_620cd159b2_171
        value_174 = value_173
        value_175 = _Cell(value_174)
        value_176 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setToolTip", True, True, True, False)
        local_t2p_l83_8862fa430a_176 = _Cell(value_176)
        value_178 = local_t2p_l83_8862fa430a_176
        value_179 = value_178
        value_180 = _Cell(value_179)
        value_181 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setTitle", True, True, True, False)
        local_t2p_l84_b80febd6a6_181 = _Cell(value_181)
        value_183 = local_t2p_l84_b80febd6a6_181
        value_184 = value_183
        value_185 = _Cell(value_184)
        value_186 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getTitle", True, True, True, False)
        local_t2p_l85_d19e62c43f_186 = _Cell(value_186)
        value_188 = local_t2p_l85_d19e62c43f_186
        value_189 = value_188
        value_190 = _Cell(value_189)
        value_191 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setIgnoreDoubleClickEvents", True, True, True, False)
        local_t2p_l86_e42fdd540d_191 = _Cell(value_191)
        value_193 = local_t2p_l86_e42fdd540d_191
        value_194 = value_193
        value_195 = _Cell(value_194)
        value_196 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getIgnoreDoubleClickEvents", True, True, True, False)
        local_t2p_l87_b8501ed3b0_196 = _Cell(value_196)
        value_198 = local_t2p_l87_b8501ed3b0_196
        value_199 = value_198
        value_200 = _Cell(value_199)
        value_201 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "displayBalloon", True, True, True, False)
        local_t2p_l88_53a4f681e3_201 = _Cell(value_201)
        value_203 = local_t2p_l88_53a4f681e3_201
        value_204 = value_203
        value_205 = _Cell(value_204)
        value_206 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "removeBalloon", True, True, True, False)
        local_t2p_l89_8ab40717a2_206 = _Cell(value_206)
        value_208 = local_t2p_l89_8ab40717a2_206
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "focus", True, True, True, False)
        local_t2p_l90_7eadb0def4_211 = _Cell(value_211)
        value_213 = local_t2p_l90_7eadb0def4_211
        value_214 = value_213
        value_215 = _Cell(value_214)
        value_216 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "popUpContextMenu", True, True, True, False)
        local_t2p_l91_73f9084c56_216 = _Cell(value_216)
        value_218 = local_t2p_l91_73f9084c56_216
        value_219 = value_218
        value_220 = _Cell(value_219)
        value_221 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "closeContextMenu", True, True, True, False)
        local_t2p_l92_887e886a3b_221 = _Cell(value_221)
        value_223 = local_t2p_l92_887e886a3b_221
        value_224 = value_223
        value_225 = _Cell(value_224)
        value_226 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "setContextMenu", True, True, True, False)
        local_t2p_l93_bae8f70828_226 = _Cell(value_226)
        value_228 = local_t2p_l93_bae8f70828_226
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getBounds", True, True, True, False)
        local_t2p_l94_457d2acd90_231 = _Cell(value_231)
        value_233 = local_t2p_l94_457d2acd90_231
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "getGUID", True, True, True, False)
        local_t2p_l95_83189293b8_236 = _Cell(value_236)
        value_238 = local_t2p_l95_83189293b8_236
        value_239 = value_238
        value_240 = _Cell(value_239)
        value_241 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Tray.prototype", "constructor", False, True, True, False)
        local_t2p_l96_15cb31a92e_241 = _Cell(value_241)
        value_243 = local_t2p_l96_15cb31a92e_241
        value_244 = value_243
        value_245 = _Cell(value_244)
        value_246 = Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeEventEmitter.prototype", "constructor", False, True, True, False)
        local_t2p_l97_710aa6b62f_246 = _Cell(value_246)
        value_248 = local_t2p_l97_710aa6b62f_246
        value_249 = value_248
        value_250 = _Cell(value_249)
        value_251 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50)
        local_t2p_l98_fb80d8a83a_251 = _Cell(value_251)
        value_253 = local_t2p_l98_fb80d8a83a_251
        value_254 = value_253
        return value_254
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322(state) -> None:
    "Generated function: fn_t2p_rt_electron_image_tray_metadata_ts_t_db6a519322"
    try:
        return None
    except _Return as returned:
        return returned.value
