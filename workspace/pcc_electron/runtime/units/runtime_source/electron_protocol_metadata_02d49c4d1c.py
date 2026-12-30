# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40 = False
def fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state):
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40"
    global _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40 = True
    try:
        value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSchemesAsPrivileged", 0.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getStandardSchemes", 1.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l1_135d58562b_6 = _Cell(value_6)
        value_8 = local_t2p_l1_135d58562b_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStringProtocol", 2.0, "registerStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStringProtocol(...e)", False)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerBufferProtocol", 3.0, "registerBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerBufferProtocol(...e)", False)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerStreamProtocol", 4.0, "registerStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerStreamProtocol(...e)", False)
        local_t2p_l4_683efe3e44_21 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerFileProtocol", 5.0, "registerFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerFileProtocol(...e)", False)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerHttpProtocol", 6.0, "registerHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerHttpProtocol(...e)", False)
        local_t2p_l6_67104717c4_31 = _Cell(value_31)
        value_33 = local_t2p_l6_67104717c4_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerProtocol", 7.0, "registerProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.registerProtocol(...e)", False)
        local_t2p_l7_cf2c831fd4_36 = _Cell(value_36)
        value_38 = local_t2p_l7_cf2c831fd4_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unregisterProtocol", 8.0, "unregisterProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.unregisterProtocol(...e)", False)
        local_t2p_l8_73d7c64049_41 = _Cell(value_41)
        value_43 = local_t2p_l8_73d7c64049_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolRegistered", 9.0, "isProtocolRegistered", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolRegistered(...e)", False)
        local_t2p_l9_48b1474cb7_46 = _Cell(value_46)
        value_48 = local_t2p_l9_48b1474cb7_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStringProtocol", 10.0, "interceptStringProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStringProtocol(...e)", False)
        local_t2p_l10_bfb1783f2d_51 = _Cell(value_51)
        value_53 = local_t2p_l10_bfb1783f2d_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptBufferProtocol", 11.0, "interceptBufferProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptBufferProtocol(...e)", False)
        local_t2p_l11_3de17e38ad_56 = _Cell(value_56)
        value_58 = local_t2p_l11_3de17e38ad_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptStreamProtocol", 12.0, "interceptStreamProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptStreamProtocol(...e)", False)
        local_t2p_l12_ce5cecb714_61 = _Cell(value_61)
        value_63 = local_t2p_l12_ce5cecb714_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptFileProtocol", 13.0, "interceptFileProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptFileProtocol(...e)", False)
        local_t2p_l13_7c5e0b83ce_66 = _Cell(value_66)
        value_68 = local_t2p_l13_7c5e0b83ce_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptHttpProtocol", 14.0, "interceptHttpProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptHttpProtocol(...e)", False)
        local_t2p_l14_1e0578a88a_71 = _Cell(value_71)
        value_73 = local_t2p_l14_1e0578a88a_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.interceptProtocol", 15.0, "interceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.interceptProtocol(...e)", False)
        local_t2p_l15_c11a0aeb31_76 = _Cell(value_76)
        value_78 = local_t2p_l15_c11a0aeb31_76
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.uninterceptProtocol", 16.0, "uninterceptProtocol", 0.0, "(...e)=>s.session.defaultSession.protocol.uninterceptProtocol(...e)", False)
        local_t2p_l16_0ee134e0ea_81 = _Cell(value_81)
        value_83 = local_t2p_l16_0ee134e0ea_81
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolIntercepted", 17.0, "isProtocolIntercepted", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolIntercepted(...e)", False)
        local_t2p_l17_abcbcd630c_86 = _Cell(value_86)
        value_88 = local_t2p_l17_abcbcd630c_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.handle", 18.0, "handle", 0.0, "(...e)=>s.session.defaultSession.protocol.handle(...e)", False)
        local_t2p_l18_8601e4b9fd_91 = _Cell(value_91)
        value_93 = local_t2p_l18_8601e4b9fd_91
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.unhandle", 19.0, "unhandle", 0.0, "(...e)=>s.session.defaultSession.protocol.unhandle(...e)", False)
        local_t2p_l19_4c1a73dcb3_96 = _Cell(value_96)
        value_98 = local_t2p_l19_4c1a73dcb3_96
        value_99 = value_98
        value_100 = _Cell(value_99)
        value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.isProtocolHandled", 20.0, "isProtocolHandled", 0.0, "(...e)=>s.session.defaultSession.protocol.isProtocolHandled(...e)", False)
        local_t2p_l20_414de710bd_101 = _Cell(value_101)
        value_103 = local_t2p_l20_414de710bd_101
        value_104 = value_103
        value_105 = _Cell(value_104)
        value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.registerSource", 21.0, "registerSource", 0.0, "(...e)=>s.session.defaultSession.protocol.registerSource(...e)", False)
        local_t2p_l21_5df930dc86_106 = _Cell(value_106)
        value_108 = local_t2p_l21_5df930dc86_106
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("protocol.getSource", 22.0, "getSource", 0.0, "(...e)=>s.session.defaultSession.protocol.getSource(...e)", False)
        local_t2p_l22_ac72df1520_111 = _Cell(value_111)
        value_113 = local_t2p_l22_ac72df1520_111
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStringProtocol", 36.0, "registerStringProtocol", 0.0, "function registerStringProtocol() { [native code] }", False)
        local_t2p_l23_70c7383ef8_116 = _Cell(value_116)
        value_118 = local_t2p_l23_70c7383ef8_116
        value_119 = value_118
        value_120 = _Cell(value_119)
        value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerBufferProtocol", 37.0, "registerBufferProtocol", 0.0, "function registerBufferProtocol() { [native code] }", False)
        local_t2p_l24_80c640f929_121 = _Cell(value_121)
        value_123 = local_t2p_l24_80c640f929_121
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerFileProtocol", 38.0, "registerFileProtocol", 0.0, "function registerFileProtocol() { [native code] }", False)
        local_t2p_l25_e68f9c066f_126 = _Cell(value_126)
        value_128 = local_t2p_l25_e68f9c066f_126
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerHttpProtocol", 39.0, "registerHttpProtocol", 0.0, "function registerHttpProtocol() { [native code] }", False)
        local_t2p_l26_3953cfda15_131 = _Cell(value_131)
        value_133 = local_t2p_l26_3953cfda15_131
        value_134 = value_133
        value_135 = _Cell(value_134)
        value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerStreamProtocol", 40.0, "registerStreamProtocol", 0.0, "function registerStreamProtocol() { [native code] }", False)
        local_t2p_l27_bbe1d21ecf_136 = _Cell(value_136)
        value_138 = local_t2p_l27_bbe1d21ecf_136
        value_139 = value_138
        value_140 = _Cell(value_139)
        value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerProtocol", 41.0, "registerProtocol", 0.0, "function registerProtocol() { [native code] }", False)
        local_t2p_l28_fa5f01525c_141 = _Cell(value_141)
        value_143 = local_t2p_l28_fa5f01525c_141
        value_144 = value_143
        value_145 = _Cell(value_144)
        value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterProtocol", 42.0, "unregisterProtocol", 0.0, "function unregisterProtocol() { [native code] }", False)
        local_t2p_l29_4c5d1997b2_146 = _Cell(value_146)
        value_148 = local_t2p_l29_4c5d1997b2_146
        value_149 = value_148
        value_150 = _Cell(value_149)
        value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolRegistered", 43.0, "isProtocolRegistered", 0.0, "function isProtocolRegistered() { [native code] }", False)
        local_t2p_l30_f4b3324412_151 = _Cell(value_151)
        value_153 = local_t2p_l30_f4b3324412_151
        value_154 = value_153
        value_155 = _Cell(value_154)
        value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolHandled", 44.0, "", 1.0, "function(e){return(isBuiltInScheme(e)?this.isProtocolIntercepted:this.isProtocolRegistered).call(this,e)||null!==this.getSource(e)}", True)
        local_t2p_l31_c45a39a612_156 = _Cell(value_156)
        value_158 = local_t2p_l31_c45a39a612_156
        value_159 = value_158
        value_160 = _Cell(value_159)
        value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.registerSource", 45.0, "", 2.0, "function(e,t){return assertPlainData(t,\"source\"),p.call(this,e,t)}", True)
        local_t2p_l32_adacdc6612_161 = _Cell(value_161)
        value_163 = local_t2p_l32_adacdc6612_161
        value_164 = value_163
        value_165 = _Cell(value_164)
        value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unregisterSource", 46.0, "unregisterSource", 0.0, "function unregisterSource() { [native code] }", False)
        local_t2p_l33_2273933e52_166 = _Cell(value_166)
        value_168 = local_t2p_l33_2273933e52_166
        value_169 = value_168
        value_170 = _Cell(value_169)
        value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.getSource", 47.0, "getSource", 0.0, "function getSource() { [native code] }", False)
        local_t2p_l34_ff37ecc8ca_171 = _Cell(value_171)
        value_173 = local_t2p_l34_ff37ecc8ca_171
        value_174 = value_173
        value_175 = _Cell(value_174)
        value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStringProtocol", 48.0, "interceptStringProtocol", 0.0, "function interceptStringProtocol() { [native code] }", False)
        local_t2p_l35_b2aa569bbd_176 = _Cell(value_176)
        value_178 = local_t2p_l35_b2aa569bbd_176
        value_179 = value_178
        value_180 = _Cell(value_179)
        value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptBufferProtocol", 49.0, "interceptBufferProtocol", 0.0, "function interceptBufferProtocol() { [native code] }", False)
        local_t2p_l36_817f2a98e4_181 = _Cell(value_181)
        value_183 = local_t2p_l36_817f2a98e4_181
        value_184 = value_183
        value_185 = _Cell(value_184)
        value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptFileProtocol", 50.0, "interceptFileProtocol", 0.0, "function interceptFileProtocol() { [native code] }", False)
        local_t2p_l37_91a9f6584d_186 = _Cell(value_186)
        value_188 = local_t2p_l37_91a9f6584d_186
        value_189 = value_188
        value_190 = _Cell(value_189)
        value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptHttpProtocol", 51.0, "interceptHttpProtocol", 0.0, "function interceptHttpProtocol() { [native code] }", False)
        local_t2p_l38_1ba6fabe56_191 = _Cell(value_191)
        value_193 = local_t2p_l38_1ba6fabe56_191
        value_194 = value_193
        value_195 = _Cell(value_194)
        value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptStreamProtocol", 52.0, "interceptStreamProtocol", 0.0, "function interceptStreamProtocol() { [native code] }", False)
        local_t2p_l39_f5e4bdac94_196 = _Cell(value_196)
        value_198 = local_t2p_l39_f5e4bdac94_196
        value_199 = value_198
        value_200 = _Cell(value_199)
        value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.interceptProtocol", 53.0, "interceptProtocol", 0.0, "function interceptProtocol() { [native code] }", False)
        local_t2p_l40_8779ef86a9_201 = _Cell(value_201)
        value_203 = local_t2p_l40_8779ef86a9_201
        value_204 = value_203
        value_205 = _Cell(value_204)
        value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.uninterceptProtocol", 54.0, "uninterceptProtocol", 0.0, "function uninterceptProtocol() { [native code] }", False)
        local_t2p_l41_2e65edf862_206 = _Cell(value_206)
        value_208 = local_t2p_l41_2e65edf862_206
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.isProtocolIntercepted", 55.0, "isProtocolIntercepted", 0.0, "function isProtocolIntercepted() { [native code] }", False)
        local_t2p_l42_cf6373f4d7_211 = _Cell(value_211)
        value_213 = local_t2p_l42_cf6373f4d7_211
        value_214 = value_213
        value_215 = _Cell(value_214)
        value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.constructor", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
        local_t2p_l43_afdf41e8b9_216 = _Cell(value_216)
        value_218 = local_t2p_l43_afdf41e8b9_216
        value_219 = value_218
        value_220 = _Cell(value_219)
        value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.handle", 57.0, "", 2.0, "function(e,t){if(!(isBuiltInScheme(e)?this.interceptProtocol:this.registerProtocol).call(this,e,async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}))throw new Error(`Failed to register protocol: ${e}`)}", True)
        local_t2p_l44_98e87f3811_221 = _Cell(value_221)
        value_223 = local_t2p_l44_98e87f3811_221
        value_224 = value_223
        value_225 = _Cell(value_224)
        value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.prototype.unhandle", 58.0, "", 1.0, "function(e){if(!(isBuiltInScheme(e)?this.uninterceptProtocol:this.unregisterProtocol).call(this,e)&&!this.unregisterSource(e))throw new Error(`Failed to unhandle protocol: ${e}`)}", True)
        local_t2p_l45_43479e4ff3_226 = _Cell(value_226)
        value_228 = local_t2p_l45_43479e4ff3_226
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.base.constructor", 59.0, "", 0.0, "function () { [native code] }", True)
        local_t2p_l46_1d7e83e9bb_231 = _Cell(value_231)
        value_233 = local_t2p_l46_1d7e83e9bb_231
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol", 56.0, "Protocol", 0.0, "function Protocol() { [native code] }", True)
        local_t2p_l47_e24738c294_236 = _Cell(value_236)
        value_238 = local_t2p_l47_e24738c294_236
        value_239 = value_238
        value_240 = _Cell(value_239)
        value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Protocol.handler", 60.0, "", 2.0, "async(e,r)=>{try{const s=convertToRequestBody(e.uploadData),i=new Headers;if(e.headers)for(const[t,r]of Object.entries(e.headers))if(Array.isArray(r))for(const e of r)i.append(t,(0,n.toByteString)(e));else\"string\"==typeof r&&i.set(t,(0,n.toByteString)(r));\"null\"===i.get(\"origin\")&&i.delete(\"origin\");const c=new Request(e.url,{headers:i,method:e.method,referrer:e.referrer,body:s,duplex:s instanceof webStreams().ReadableStream?\"half\":void 0});void 0!==e.initiatorOrigin&&(c.initiatorOrigin=e.initiatorOrigin);const l=await t(c);if(!function validateResponse(e){if(!e||\"object\"!=typeof e)return!1;if(\"error\"===e.type)return!0;const exists=t=>Object.hasOwn(e,t);if(exists(\"status\")&&\"number\"!=typeof e.status)return!1;if(exists(\"statusText\")&&\"string\"!=typeof e.statusText)return!1;if(exists(\"headers\")&&\"object\"!=typeof e.headers)return!1;if(exists(\"body\")){if(\"object\"!=typeof e.body)return!1;if(null!==e.body&&!(e.body instanceof webStreams().ReadableStream))return!1}return!0}(l))return r({error:-9});if(\"error\"===l.type)r({error:-2});else{const e={};if(l.headers)for(const[t,r]of l.headers)\"set-cookie\"===t?(e[t]||(e[t]=[]),e[t].push(r)):e[t]=r;const t={headers:e,statusCode:l.status,statusText:l.statusText,mimeType:l.__original_resp?._responseHead?.mimeType},n=await async function relayUntouchedFetch(e){const t=e.__fetch;if(!t||e.body!==t.body||e.bodyUsed||e.body.locked)return null;const r=t.request._urlLoader;if(!r)return null;r.hold();const n=e.body.getReader(),s=[];for(;;){const e=await o.race([n.read(),later()]);if(e===u)break;if(e.done)return{data:Buffer.concat(s)};s.push(e.value)}return{loader:r,data:Buffer.concat(s)}}(l);r(n?{...n,...t}:{data:l.body?a.Readable.fromWeb(l.body):null,...t})}}catch(e){console.error(e),r({error:-9})}}", False)
        local_t2p_l48_6e13c3f6c3_241 = _Cell(value_241)
        value_243 = local_t2p_l48_6e13c3f6c3_241
        value_244 = value_243
        value_245 = _Cell(value_244)
        value_246 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245], 49)
        local_t2p_l49_dfa465f779_246 = _Cell(value_246)
        value_248 = local_t2p_l49_dfa465f779_246
        value_249 = value_248
        return value_249
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = False
def fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state):
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9"
    global _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9 = True
    try:
        value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSchemesAsPrivileged", True, True, True, False)
        local_t2p_l50_a93244f920_1 = _Cell(value_1)
        value_3 = local_t2p_l50_a93244f920_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getStandardSchemes", True, True, True, False)
        local_t2p_l51_495981ac44_6 = _Cell(value_6)
        value_8 = local_t2p_l51_495981ac44_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStringProtocol", True, True, True, False)
        local_t2p_l52_4223434bf1_11 = _Cell(value_11)
        value_13 = local_t2p_l52_4223434bf1_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerBufferProtocol", True, True, True, False)
        local_t2p_l53_5fc9cb59f5_16 = _Cell(value_16)
        value_18 = local_t2p_l53_5fc9cb59f5_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerStreamProtocol", True, True, True, False)
        local_t2p_l54_0591951947_21 = _Cell(value_21)
        value_23 = local_t2p_l54_0591951947_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerFileProtocol", True, True, True, False)
        local_t2p_l55_88de113ff7_26 = _Cell(value_26)
        value_28 = local_t2p_l55_88de113ff7_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerHttpProtocol", True, True, True, False)
        local_t2p_l56_3eec12e389_31 = _Cell(value_31)
        value_33 = local_t2p_l56_3eec12e389_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerProtocol", True, True, True, False)
        local_t2p_l57_b6d032597d_36 = _Cell(value_36)
        value_38 = local_t2p_l57_b6d032597d_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unregisterProtocol", True, True, True, False)
        local_t2p_l58_6c79e4146d_41 = _Cell(value_41)
        value_43 = local_t2p_l58_6c79e4146d_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolRegistered", True, True, True, False)
        local_t2p_l59_1390630493_46 = _Cell(value_46)
        value_48 = local_t2p_l59_1390630493_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStringProtocol", True, True, True, False)
        local_t2p_l60_9f8a8b22eb_51 = _Cell(value_51)
        value_53 = local_t2p_l60_9f8a8b22eb_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptBufferProtocol", True, True, True, False)
        local_t2p_l61_2f58a2b6a6_56 = _Cell(value_56)
        value_58 = local_t2p_l61_2f58a2b6a6_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptStreamProtocol", True, True, True, False)
        local_t2p_l62_b3013a9588_61 = _Cell(value_61)
        value_63 = local_t2p_l62_b3013a9588_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptFileProtocol", True, True, True, False)
        local_t2p_l63_db453540ac_66 = _Cell(value_66)
        value_68 = local_t2p_l63_db453540ac_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptHttpProtocol", True, True, True, False)
        local_t2p_l64_adcd6ff785_71 = _Cell(value_71)
        value_73 = local_t2p_l64_adcd6ff785_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "interceptProtocol", True, True, True, False)
        local_t2p_l65_f9c133897b_76 = _Cell(value_76)
        value_78 = local_t2p_l65_f9c133897b_76
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "uninterceptProtocol", True, True, True, False)
        local_t2p_l66_5e235f308e_81 = _Cell(value_81)
        value_83 = local_t2p_l66_5e235f308e_81
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolIntercepted", True, True, True, False)
        local_t2p_l67_c324e1f797_86 = _Cell(value_86)
        value_88 = local_t2p_l67_c324e1f797_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "handle", True, True, True, False)
        local_t2p_l68_7c1e8a52bd_91 = _Cell(value_91)
        value_93 = local_t2p_l68_7c1e8a52bd_91
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "unhandle", True, True, True, False)
        local_t2p_l69_b7c6e616fa_96 = _Cell(value_96)
        value_98 = local_t2p_l69_b7c6e616fa_96
        value_99 = value_98
        value_100 = _Cell(value_99)
        value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "isProtocolHandled", True, True, True, False)
        local_t2p_l70_df915044d4_101 = _Cell(value_101)
        value_103 = local_t2p_l70_df915044d4_101
        value_104 = value_103
        value_105 = _Cell(value_104)
        value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "registerSource", True, True, True, False)
        local_t2p_l71_410ee583b3_106 = _Cell(value_106)
        value_108 = local_t2p_l71_410ee583b3_106
        value_109 = value_108
        value_110 = _Cell(value_109)
        value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("protocol", "getSource", True, True, True, False)
        local_t2p_l72_8a8b358134_111 = _Cell(value_111)
        value_113 = local_t2p_l72_8a8b358134_111
        value_114 = value_113
        value_115 = _Cell(value_114)
        value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStringProtocol", True, True, True, False)
        local_t2p_l73_0c46b7f83c_116 = _Cell(value_116)
        value_118 = local_t2p_l73_0c46b7f83c_116
        value_119 = value_118
        value_120 = _Cell(value_119)
        value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerBufferProtocol", True, True, True, False)
        local_t2p_l74_dfd2936577_121 = _Cell(value_121)
        value_123 = local_t2p_l74_dfd2936577_121
        value_124 = value_123
        value_125 = _Cell(value_124)
        value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerFileProtocol", True, True, True, False)
        local_t2p_l75_8904cfc5f1_126 = _Cell(value_126)
        value_128 = local_t2p_l75_8904cfc5f1_126
        value_129 = value_128
        value_130 = _Cell(value_129)
        value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerHttpProtocol", True, True, True, False)
        local_t2p_l76_7abea40ec6_131 = _Cell(value_131)
        value_133 = local_t2p_l76_7abea40ec6_131
        value_134 = value_133
        value_135 = _Cell(value_134)
        value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerStreamProtocol", True, True, True, False)
        local_t2p_l77_93acd82ba8_136 = _Cell(value_136)
        value_138 = local_t2p_l77_93acd82ba8_136
        value_139 = value_138
        value_140 = _Cell(value_139)
        value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerProtocol", True, True, True, False)
        local_t2p_l78_74f2c69a00_141 = _Cell(value_141)
        value_143 = local_t2p_l78_74f2c69a00_141
        value_144 = value_143
        value_145 = _Cell(value_144)
        value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterProtocol", True, True, True, False)
        local_t2p_l79_e582939d8a_146 = _Cell(value_146)
        value_148 = local_t2p_l79_e582939d8a_146
        value_149 = value_148
        value_150 = _Cell(value_149)
        value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolRegistered", True, True, True, False)
        local_t2p_l80_57d75c6e32_151 = _Cell(value_151)
        value_153 = local_t2p_l80_57d75c6e32_151
        value_154 = value_153
        value_155 = _Cell(value_154)
        value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolHandled", True, True, True, False)
        local_t2p_l81_ac80d6242e_156 = _Cell(value_156)
        value_158 = local_t2p_l81_ac80d6242e_156
        value_159 = value_158
        value_160 = _Cell(value_159)
        value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "registerSource", True, True, True, False)
        local_t2p_l82_620cd159b2_161 = _Cell(value_161)
        value_163 = local_t2p_l82_620cd159b2_161
        value_164 = value_163
        value_165 = _Cell(value_164)
        value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unregisterSource", True, True, True, False)
        local_t2p_l83_8862fa430a_166 = _Cell(value_166)
        value_168 = local_t2p_l83_8862fa430a_166
        value_169 = value_168
        value_170 = _Cell(value_169)
        value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "getSource", True, True, True, False)
        local_t2p_l84_b80febd6a6_171 = _Cell(value_171)
        value_173 = local_t2p_l84_b80febd6a6_171
        value_174 = value_173
        value_175 = _Cell(value_174)
        value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStringProtocol", True, True, True, False)
        local_t2p_l85_d19e62c43f_176 = _Cell(value_176)
        value_178 = local_t2p_l85_d19e62c43f_176
        value_179 = value_178
        value_180 = _Cell(value_179)
        value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptBufferProtocol", True, True, True, False)
        local_t2p_l86_e42fdd540d_181 = _Cell(value_181)
        value_183 = local_t2p_l86_e42fdd540d_181
        value_184 = value_183
        value_185 = _Cell(value_184)
        value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptFileProtocol", True, True, True, False)
        local_t2p_l87_b8501ed3b0_186 = _Cell(value_186)
        value_188 = local_t2p_l87_b8501ed3b0_186
        value_189 = value_188
        value_190 = _Cell(value_189)
        value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptHttpProtocol", True, True, True, False)
        local_t2p_l88_53a4f681e3_191 = _Cell(value_191)
        value_193 = local_t2p_l88_53a4f681e3_191
        value_194 = value_193
        value_195 = _Cell(value_194)
        value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptStreamProtocol", True, True, True, False)
        local_t2p_l89_8ab40717a2_196 = _Cell(value_196)
        value_198 = local_t2p_l89_8ab40717a2_196
        value_199 = value_198
        value_200 = _Cell(value_199)
        value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "interceptProtocol", True, True, True, False)
        local_t2p_l90_7eadb0def4_201 = _Cell(value_201)
        value_203 = local_t2p_l90_7eadb0def4_201
        value_204 = value_203
        value_205 = _Cell(value_204)
        value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "uninterceptProtocol", True, True, True, False)
        local_t2p_l91_73f9084c56_206 = _Cell(value_206)
        value_208 = local_t2p_l91_73f9084c56_206
        value_209 = value_208
        value_210 = _Cell(value_209)
        value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "isProtocolIntercepted", True, True, True, False)
        local_t2p_l92_887e886a3b_211 = _Cell(value_211)
        value_213 = local_t2p_l92_887e886a3b_211
        value_214 = value_213
        value_215 = _Cell(value_214)
        value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "constructor", False, True, True, False)
        local_t2p_l93_bae8f70828_216 = _Cell(value_216)
        value_218 = local_t2p_l93_bae8f70828_216
        value_219 = value_218
        value_220 = _Cell(value_219)
        value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "handle", True, True, True, False)
        local_t2p_l94_457d2acd90_221 = _Cell(value_221)
        value_223 = local_t2p_l94_457d2acd90_221
        value_224 = value_223
        value_225 = _Cell(value_224)
        value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.prototype", "unhandle", True, True, True, False)
        local_t2p_l95_83189293b8_226 = _Cell(value_226)
        value_228 = local_t2p_l95_83189293b8_226
        value_229 = value_228
        value_230 = _Cell(value_229)
        value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "length", False, True, False, False)
        local_t2p_l96_15cb31a92e_231 = _Cell(value_231)
        value_233 = local_t2p_l96_15cb31a92e_231
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "name", False, True, False, False)
        local_t2p_l97_710aa6b62f_236 = _Cell(value_236)
        value_238 = local_t2p_l97_710aa6b62f_236
        value_239 = value_238
        value_240 = _Cell(value_239)
        value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol", "prototype", False, False, True, False)
        local_t2p_l98_fb80d8a83a_241 = _Cell(value_241)
        value_243 = local_t2p_l98_fb80d8a83a_241
        value_244 = value_243
        value_245 = _Cell(value_244)
        value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Protocol.base", "constructor", False, True, True, False)
        local_t2p_l99_92f082e013_246 = _Cell(value_246)
        value_248 = local_t2p_l99_92f082e013_246
        value_249 = value_248
        value_250 = _Cell(value_249)
        value_251 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250], 50)
        local_t2p_l100_b145b592de_251 = _Cell(value_251)
        value_253 = local_t2p_l100_b145b592de_251
        value_254 = value_253
        return value_254
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_metadata_ts_t2p_033a87e239"
    try:
        return None
    except _Return as returned:
        return returned.value
