# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637333635373337333639366636653566366436353734363136343631373436313566373437335f73346137333533363537333733363936663665353037323666373036353732373437393566333133373338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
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

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(6)

    @property
    def _slot_hasGet_f350244e3d(self):
        return self._cell(7)

    @property
    def _slot_hasSet_0e0d76ba98(self):
        return self._cell(8)

    @property
    def _slot_numberValue_eba00b6e22(self):
        return self._cell(9)

_linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5 = False
def fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5(state):
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5"
    global _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.fromPartition", 0.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10788_900e12504c_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10788_900e12504c_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.fromPath", 1.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10789_10ce804d19_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10789_10ce804d19_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("session.defaultSession.get", 2.0, "get defaultSession", 0.0, "get defaultSession(){return a(\"\")}", False)
                                local_t2p_l10790_a7967b2f2b_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10790_a7967b2f2b_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveHost", 3.0, "resolveHost", 0.0, "function resolveHost() { [native code] }", False)
                                local_t2p_l10791_bf93e3b12f_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10791_bf93e3b12f_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.resolveProxy", 4.0, "resolveProxy", 0.0, "function resolveProxy() { [native code] }", False)
                                local_t2p_l10792_a053110f23_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10792_a053110f23_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getCacheSize", 5.0, "getCacheSize", 0.0, "function getCacheSize() { [native code] }", False)
                                local_t2p_l10793_1de5d5eed4_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10793_1de5d5eed4_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCache", 6.0, "clearCache", 0.0, "function clearCache() { [native code] }", False)
                                local_t2p_l10794_ea5485b244_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10794_ea5485b244_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearStorageData", 7.0, "clearStorageData", 0.0, "function clearStorageData() { [native code] }", False)
                                local_t2p_l10795_16efdfd5b0_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10795_16efdfd5b0_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.flushStorageData", 8.0, "flushStorageData", 0.0, "function flushStorageData() { [native code] }", False)
                                local_t2p_l10796_a772ab3ae4_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10796_a772ab3ae4_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setProxy", 9.0, "setProxy", 0.0, "function setProxy() { [native code] }", False)
                                local_t2p_l10797_3b89676580_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10797_3b89676580_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.forceReloadProxyConfig", 10.0, "forceReloadProxyConfig", 0.0, "function forceReloadProxyConfig() { [native code] }", False)
                                local_t2p_l10798_bba7860bc5_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10798_bba7860bc5_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDownloadPath", 11.0, "setDownloadPath", 0.0, "function setDownloadPath() { [native code] }", False)
                                local_t2p_l10799_e88c6f92c7_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10799_e88c6f92c7_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.enableNetworkEmulation", 12.0, "enableNetworkEmulation", 0.0, "function enableNetworkEmulation() { [native code] }", False)
                                local_t2p_l10800_638f0d6972_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10800_638f0d6972_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.disableNetworkEmulation", 13.0, "disableNetworkEmulation", 0.0, "function disableNetworkEmulation() { [native code] }", False)
                                local_t2p_l10801_60f7a8d41d_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10801_60f7a8d41d_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCertificateVerifyProc", 14.0, "setCertificateVerifyProc", 0.0, "function setCertificateVerifyProc() { [native code] }", False)
                                local_t2p_l10802_b1d2111e08_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10802_b1d2111e08_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionRequestHandler", 15.0, "setPermissionRequestHandler", 0.0, "function setPermissionRequestHandler() { [native code] }", False)
                                local_t2p_l10803_a698cea140_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10803_a698cea140_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPermissionCheckHandler", 16.0, "setPermissionCheckHandler", 0.0, "function setPermissionCheckHandler() { [native code] }", False)
                                local_t2p_l10804_ea957d7e39_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10804_ea957d7e39_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._setDisplayMediaRequestHandler", 17.0, "_setDisplayMediaRequestHandler", 0.0, "function _setDisplayMediaRequestHandler() { [native code] }", False)
                                local_t2p_l10805_210563e4f5_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10805_210563e4f5_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDevicePermissionHandler", 18.0, "setDevicePermissionHandler", 0.0, "function setDevicePermissionHandler() { [native code] }", False)
                                local_t2p_l10806_d43b4de812_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10806_d43b4de812_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUSBProtectedClassesHandler", 19.0, "setUSBProtectedClassesHandler", 0.0, "function setUSBProtectedClassesHandler() { [native code] }", False)
                                local_t2p_l10807_71c8f9dc51_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10807_71c8f9dc51_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setBluetoothPairingHandler", 20.0, "setBluetoothPairingHandler", 0.0, "function setBluetoothPairingHandler() { [native code] }", False)
                                local_t2p_l10808_f6bc0c9df7_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10808_f6bc0c9df7_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearHostResolverCache", 21.0, "clearHostResolverCache", 0.0, "function clearHostResolverCache() { [native code] }", False)
                                local_t2p_l10809_0acd7664fa_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10809_0acd7664fa_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearAuthCache", 22.0, "clearAuthCache", 0.0, "function clearAuthCache() { [native code] }", False)
                                local_t2p_l10810_4a2d2282cd_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10810_4a2d2282cd_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.allowNTLMCredentialsForDomains", 23.0, "allowNTLMCredentialsForDomains", 0.0, "function allowNTLMCredentialsForDomains() { [native code] }", False)
                                local_t2p_l10811_a5854116ec_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10811_a5854116ec_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isPersistent", 24.0, "isPersistent", 0.0, "function isPersistent() { [native code] }", False)
                                local_t2p_l10812_24d7c5932b_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10812_24d7c5932b_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setUserAgent", 25.0, "setUserAgent", 0.0, "function setUserAgent() { [native code] }", False)
                                local_t2p_l10813_dfffc53ea2_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10813_dfffc53ea2_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getUserAgent", 26.0, "getUserAgent", 0.0, "function getUserAgent() { [native code] }", False)
                                local_t2p_l10814_b8b843a86c_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10814_b8b843a86c_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSSLConfig", 27.0, "setSSLConfig", 0.0, "function setSSLConfig() { [native code] }", False)
                                local_t2p_l10815_46b32474c9_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10815_46b32474c9_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getBlobData", 28.0, "getBlobData", 0.0, "function getBlobData() { [native code] }", False)
                                local_t2p_l10816_84647d3330_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10816_84647d3330_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.downloadURL", 29.0, "downloadURL", 0.0, "function downloadURL() { [native code] }", False)
                                local_t2p_l10817_5445becd3e_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10817_5445becd3e_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.createInterruptedDownload", 30.0, "createInterruptedDownload", 0.0, "function createInterruptedDownload() { [native code] }", False)
                                local_t2p_l10818_2243395a4b_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10818_2243395a4b_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.registerPreloadScript", 31.0, "registerPreloadScript", 0.0, "function registerPreloadScript() { [native code] }", False)
                                local_t2p_l10819_9f884b9fbf_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10819_9f884b9fbf_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.unregisterPreloadScript", 32.0, "unregisterPreloadScript", 0.0, "function unregisterPreloadScript() { [native code] }", False)
                                local_t2p_l10820_159e0e23f9_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l10820_159e0e23f9_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloadScripts", 33.0, "getPreloadScripts", 0.0, "function getPreloadScripts() { [native code] }", False)
                                local_t2p_l10821_8e120d9242_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l10821_8e120d9242_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryUsageInfo", 34.0, "getSharedDictionaryUsageInfo", 0.0, "function getSharedDictionaryUsageInfo() { [native code] }", False)
                                local_t2p_l10822_c41f9e0281_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l10822_c41f9e0281_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSharedDictionaryInfo", 35.0, "getSharedDictionaryInfo", 0.0, "function getSharedDictionaryInfo() { [native code] }", False)
                                local_t2p_l10823_a0b2cb8f7b_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l10823_a0b2cb8f7b_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCache", 36.0, "clearSharedDictionaryCache", 0.0, "function clearSharedDictionaryCache() { [native code] }", False)
                                local_t2p_l10824_192f45419e_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l10824_192f45419e_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearSharedDictionaryCacheForIsolationKey", 37.0, "clearSharedDictionaryCacheForIsolationKey", 0.0, "function clearSharedDictionaryCacheForIsolationKey() { [native code] }", False)
                                local_t2p_l10825_9e7af3a71b_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l10825_9e7af3a71b_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getSpellCheckerLanguages", 38.0, "getSpellCheckerLanguages", 0.0, "function getSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l10826_93e617a509_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l10826_93e617a509_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerLanguages", 39.0, "setSpellCheckerLanguages", 0.0, "function setSpellCheckerLanguages() { [native code] }", False)
                                local_t2p_l10827_5fc2089bfc_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l10827_5fc2089bfc_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.availableSpellCheckerLanguages.get", 40.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10828_54b0df25ff_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l10828_54b0df25ff_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerDictionaryDownloadURL", 41.0, "setSpellCheckerDictionaryDownloadURL", 0.0, "function setSpellCheckerDictionaryDownloadURL() { [native code] }", False)
                                local_t2p_l10829_0fce69e97f_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l10829_0fce69e97f_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.listWordsInSpellCheckerDictionary", 42.0, "listWordsInSpellCheckerDictionary", 0.0, "function listWordsInSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l10830_bc43b5d3c6_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l10830_bc43b5d3c6_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.addWordToSpellCheckerDictionary", 43.0, "addWordToSpellCheckerDictionary", 0.0, "function addWordToSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l10831_e8f7b14f69_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l10831_e8f7b14f69_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeWordFromSpellCheckerDictionary", 44.0, "removeWordFromSpellCheckerDictionary", 0.0, "function removeWordFromSpellCheckerDictionary() { [native code] }", False)
                                local_t2p_l10832_b58fff1944_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l10832_b58fff1944_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setSpellCheckerEnabled", 45.0, "setSpellCheckerEnabled", 0.0, "function setSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l10833_6cfb666f48_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l10833_6cfb666f48_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.isSpellCheckerEnabled", 46.0, "isSpellCheckerEnabled", 0.0, "function isSpellCheckerEnabled() { [native code] }", False)
                                local_t2p_l10834_ffed60aac9_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l10834_ffed60aac9_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.get", 47.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10835_2b3570eda3_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l10835_2b3570eda3_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.spellCheckerEnabled.set", 48.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10836_349da2ffbe_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l10836_349da2ffbe_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.preconnect", 49.0, "preconnect", 0.0, "function preconnect() { [native code] }", False)
                                local_t2p_l10837_792074255f_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l10837_792074255f_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.closeAllConnections", 50.0, "closeAllConnections", 0.0, "function closeAllConnections() { [native code] }", False)
                                local_t2p_l10838_b57b411389_251 = _roots.bind(_Cell(value_251))
                            finally:
                                _roots.heap.poll()
                            value_253 = _roots.keep(local_t2p_l10838_b57b411389_251)
                            value_254 = _roots.keep(value_253)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getStoragePath", 51.0, "getStoragePath", 0.0, "function getStoragePath() { [native code] }", False)
                                local_t2p_l10839_ceb79fd81a_256 = _roots.bind(_Cell(value_256))
                            finally:
                                _roots.heap.poll()
                            value_258 = _roots.keep(local_t2p_l10839_ceb79fd81a_256)
                            value_259 = _roots.keep(value_258)
                        value_260 = _Cell(value_259)
                        _roots.operands[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setCodeCachePath", 52.0, "setCodeCachePath", 0.0, "function setCodeCachePath() { [native code] }", False)
                                local_t2p_l10840_8090ead7e8_261 = _roots.bind(_Cell(value_261))
                            finally:
                                _roots.heap.poll()
                            value_263 = _roots.keep(local_t2p_l10840_8090ead7e8_261)
                            value_264 = _roots.keep(value_263)
                        value_265 = _Cell(value_264)
                        _roots.operands[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearCodeCaches", 53.0, "clearCodeCaches", 0.0, "function clearCodeCaches() { [native code] }", False)
                                local_t2p_l10841_0a7330dfaf_266 = _roots.bind(_Cell(value_266))
                            finally:
                                _roots.heap.poll()
                            value_268 = _roots.keep(local_t2p_l10841_0a7330dfaf_266)
                            value_269 = _roots.keep(value_268)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.clearData", 54.0, "clearData", 0.0, "function clearData() { [native code] }", False)
                                local_t2p_l10842_407ec8a223_271 = _roots.bind(_Cell(value_271))
                            finally:
                                _roots.heap.poll()
                            value_273 = _roots.keep(local_t2p_l10842_407ec8a223_271)
                            value_274 = _roots.keep(value_273)
                        value_275 = _Cell(value_274)
                        _roots.operands[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.cookies.get", 55.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10843_a30a1c652b_276 = _roots.bind(_Cell(value_276))
                            finally:
                                _roots.heap.poll()
                            value_278 = _roots.keep(local_t2p_l10843_a30a1c652b_276)
                            value_279 = _roots.keep(value_278)
                        value_280 = _Cell(value_279)
                        _roots.operands[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.extensions.get", 56.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10844_a0ac398e88_281 = _roots.bind(_Cell(value_281))
                            finally:
                                _roots.heap.poll()
                            value_283 = _roots.keep(local_t2p_l10844_a0ac398e88_281)
                            value_284 = _roots.keep(value_283)
                        value_285 = _Cell(value_284)
                        _roots.operands[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.netLog.get", 57.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10845_d5f4a9a8e8_286 = _roots.bind(_Cell(value_286))
                            finally:
                                _roots.heap.poll()
                            value_288 = _roots.keep(local_t2p_l10845_d5f4a9a8e8_286)
                            value_289 = _roots.keep(value_288)
                        value_290 = _Cell(value_289)
                        _roots.operands[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.protocol.get", 58.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10846_486d40da46_291 = _roots.bind(_Cell(value_291))
                            finally:
                                _roots.heap.poll()
                            value_293 = _roots.keep(local_t2p_l10846_486d40da46_291)
                            value_294 = _roots.keep(value_293)
                        value_295 = _Cell(value_294)
                        _roots.operands[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.serviceWorkers.get", 59.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10847_797a711367_296 = _roots.bind(_Cell(value_296))
                            finally:
                                _roots.heap.poll()
                            value_298 = _roots.keep(local_t2p_l10847_797a711367_296)
                            value_299 = _roots.keep(value_298)
                        value_300 = _Cell(value_299)
                        _roots.operands[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.webRequest.get", 60.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10848_20060bcc3f_301 = _roots.bind(_Cell(value_301))
                            finally:
                                _roots.heap.poll()
                            value_303 = _roots.keep(local_t2p_l10848_20060bcc3f_301)
                            value_304 = _roots.keep(value_303)
                        value_305 = _Cell(value_304)
                        _roots.operands[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.storagePath.get", 61.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l10849_780524cd50_306 = _roots.bind(_Cell(value_306))
                            finally:
                                _roots.heap.poll()
                            value_308 = _roots.keep(local_t2p_l10849_780524cd50_306)
                            value_309 = _roots.keep(value_308)
                        value_310 = _Cell(value_309)
                        _roots.operands[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.constructor", 62.0, "Session", 0.0, "function Session() { [native code] }", True)
                                local_t2p_l10850_a8ae6f92c5_311 = _roots.bind(_Cell(value_311))
                            finally:
                                _roots.heap.poll()
                            value_313 = _roots.keep(local_t2p_l10850_a8ae6f92c5_311)
                            value_314 = _roots.keep(value_313)
                        value_315 = _Cell(value_314)
                        _roots.operands[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype._init", 63.0, "", 0.0, "function(){if((0,n.addIpcDispatchListeners)(this),this.extensions){const rerouteExtensionEvent=e=>{const t=s.warnOnce(`${e} event`,`session.extensions ${e} event`);this.extensions.on(e,(...r)=>{0!==this.listenerCount(e)&&(t(),this.emit(e,...r))})};rerouteExtensionEvent(\"extension-loaded\"),rerouteExtensionEvent(\"extension-unloaded\"),rerouteExtensionEvent(\"extension-ready\")}}", True)
                                local_t2p_l10851_7e1e7222d4_316 = _roots.bind(_Cell(value_316))
                            finally:
                                _roots.heap.poll()
                            value_318 = _roots.keep(local_t2p_l10851_7e1e7222d4_316)
                            value_319 = _roots.keep(value_318)
                        value_320 = _Cell(value_319)
                        _roots.operands[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.fetch", 64.0, "", 2.0, "function(e,t){return(0,o.fetchWithSession)(e,t,this,i.net.request)}", True)
                                local_t2p_l10852_d93ce72d5d_321 = _roots.bind(_Cell(value_321))
                            finally:
                                _roots.heap.poll()
                            value_323 = _roots.keep(local_t2p_l10852_d93ce72d5d_321)
                            value_324 = _roots.keep(value_323)
                        value_325 = _Cell(value_324)
                        _roots.operands[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setDisplayMediaRequestHandler", 65.0, "", 2.0, "function(e,t){if(!e)return this._setDisplayMediaRequestHandler(e,t);this._setDisplayMediaRequestHandler(async(r,o)=>t&&t.useSystemPicker&&d()?o({video:p}):e(r,o),t)}", True)
                                local_t2p_l10853_f4881263e8_326 = _roots.bind(_Cell(value_326))
                            finally:
                                _roots.heap.poll()
                            value_328 = _roots.keep(local_t2p_l10853_f4881263e8_326)
                            value_329 = _roots.keep(value_328)
                        value_330 = _Cell(value_329)
                        _roots.operands[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getPreloads", 66.0, "", 0.0, "function(){return h(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).map(e=>e.filePath)}", True)
                                local_t2p_l10854_effe6f9b66_331 = _roots.bind(_Cell(value_331))
                            finally:
                                _roots.heap.poll()
                            value_333 = _roots.keep(local_t2p_l10854_effe6f9b66_331)
                            value_334 = _roots.keep(value_333)
                        value_335 = _Cell(value_334)
                        _roots.operands[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.setPreloads", 67.0, "", 1.0, "function(e){f(),this.getPreloadScripts().filter(e=>\"frame\"===e.type).forEach(e=>{this.unregisterPreloadScript(e.id)}),e.map(e=>({type:\"frame\",filePath:e,_deprecated:!0})).forEach(e=>{this.registerPreloadScript(e)})}", True)
                                local_t2p_l10855_75fdf405c5_336 = _roots.bind(_Cell(value_336))
                            finally:
                                _roots.heap.poll()
                            value_338 = _roots.keep(local_t2p_l10855_75fdf405c5_336)
                            value_339 = _roots.keep(value_338)
                        value_340 = _Cell(value_339)
                        _roots.operands[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getAllExtensions", 68.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l10856_2764cffd8f_341 = _roots.bind(_Cell(value_341))
                            finally:
                                _roots.heap.poll()
                            value_343 = _roots.keep(local_t2p_l10856_2764cffd8f_341)
                            value_344 = _roots.keep(value_343)
                        value_345 = _Cell(value_344)
                        _roots.operands[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.getExtension", 69.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l10857_dd4bfd9edc_346 = _roots.bind(_Cell(value_346))
                            finally:
                                _roots.heap.poll()
                            value_348 = _roots.keep(local_t2p_l10857_dd4bfd9edc_346)
                            value_349 = _roots.keep(value_348)
                        value_350 = _Cell(value_349)
                        _roots.operands[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.loadExtension", 70.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l10858_d932aa0a48_351 = _roots.bind(_Cell(value_351))
                            finally:
                                _roots.heap.poll()
                            value_353 = _roots.keep(local_t2p_l10858_d932aa0a48_351)
                            value_354 = _roots.keep(value_353)
                        value_355 = _Cell(value_354)
                        _roots.operands[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.prototype.removeExtension", 71.0, "", 0.0, "function(){return o(),e.apply(this,arguments)}", True)
                                local_t2p_l10859_2cdd1df9d4_356 = _roots.bind(_Cell(value_356))
                            finally:
                                _roots.heap.poll()
                            value_358 = _roots.keep(local_t2p_l10859_2cdd1df9d4_356)
                            value_359 = _roots.keep(value_358)
                        value_360 = _Cell(value_359)
                        _roots.operands[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Session.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10860_ee5f44f2be_361 = _roots.bind(_Cell(value_361))
                            finally:
                                _roots.heap.poll()
                            value_363 = _roots.keep(local_t2p_l10860_ee5f44f2be_361)
                            value_364 = _roots.keep(value_363)
                        value_365 = _Cell(value_364)
                        _roots.operands[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.get", 73.0, "get", 0.0, "function get() { [native code] }", False)
                                local_t2p_l10861_f54f13c16c_366 = _roots.bind(_Cell(value_366))
                            finally:
                                _roots.heap.poll()
                            value_368 = _roots.keep(local_t2p_l10861_f54f13c16c_366)
                            value_369 = _roots.keep(value_368)
                        value_370 = _Cell(value_369)
                        _roots.operands[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.remove", 74.0, "remove", 0.0, "function remove() { [native code] }", False)
                                local_t2p_l10862_5b587ac6ae_371 = _roots.bind(_Cell(value_371))
                            finally:
                                _roots.heap.poll()
                            value_373 = _roots.keep(local_t2p_l10862_5b587ac6ae_371)
                            value_374 = _roots.keep(value_373)
                        value_375 = _Cell(value_374)
                        _roots.operands[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.set", 75.0, "set", 0.0, "function set() { [native code] }", False)
                                local_t2p_l10863_f8c58c7ad6_376 = _roots.bind(_Cell(value_376))
                            finally:
                                _roots.heap.poll()
                            value_378 = _roots.keep(local_t2p_l10863_f8c58c7ad6_376)
                            value_379 = _roots.keep(value_378)
                        value_380 = _Cell(value_379)
                        _roots.operands[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.instance.flushStore", 76.0, "flushStore", 0.0, "function flushStore() { [native code] }", False)
                                local_t2p_l10864_891bc29ff8_381 = _roots.bind(_Cell(value_381))
                            finally:
                                _roots.heap.poll()
                            value_383 = _roots.keep(local_t2p_l10864_891bc29ff8_381)
                            value_384 = _roots.keep(value_383)
                        value_385 = _Cell(value_384)
                        _roots.operands[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.prototype.constructor", 77.0, "Cookies", 0.0, "function Cookies() { [native code] }", True)
                                local_t2p_l10865_b64fe3f9c9_386 = _roots.bind(_Cell(value_386))
                            finally:
                                _roots.heap.poll()
                            value_388 = _roots.keep(local_t2p_l10865_b64fe3f9c9_386)
                            value_389 = _roots.keep(value_388)
                        value_390 = _Cell(value_389)
                        _roots.operands[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Cookies.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10866_cb149b2f82_391 = _roots.bind(_Cell(value_391))
                            finally:
                                _roots.heap.poll()
                            value_393 = _roots.keep(local_t2p_l10866_cb149b2f82_391)
                            value_394 = _roots.keep(value_393)
                        value_395 = _Cell(value_394)
                        _roots.operands[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRequest", 78.0, "onBeforeRequest", 0.0, "function onBeforeRequest() { [native code] }", False)
                                local_t2p_l10867_0c46202a24_396 = _roots.bind(_Cell(value_396))
                            finally:
                                _roots.heap.poll()
                            value_398 = _roots.keep(local_t2p_l10867_0c46202a24_396)
                            value_399 = _roots.keep(value_398)
                        value_400 = _Cell(value_399)
                        _roots.operands[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeSendHeaders", 79.0, "onBeforeSendHeaders", 0.0, "function onBeforeSendHeaders() { [native code] }", False)
                                local_t2p_l10868_08bb2c0ceb_401 = _roots.bind(_Cell(value_401))
                            finally:
                                _roots.heap.poll()
                            value_403 = _roots.keep(local_t2p_l10868_08bb2c0ceb_401)
                            value_404 = _roots.keep(value_403)
                        value_405 = _Cell(value_404)
                        _roots.operands[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onHeadersReceived", 80.0, "onHeadersReceived", 0.0, "function onHeadersReceived() { [native code] }", False)
                                local_t2p_l10869_fdc0eff56e_406 = _roots.bind(_Cell(value_406))
                            finally:
                                _roots.heap.poll()
                            value_408 = _roots.keep(local_t2p_l10869_fdc0eff56e_406)
                            value_409 = _roots.keep(value_408)
                        value_410 = _Cell(value_409)
                        _roots.operands[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onSendHeaders", 81.0, "onSendHeaders", 0.0, "function onSendHeaders() { [native code] }", False)
                                local_t2p_l10870_c65f7fe5dd_411 = _roots.bind(_Cell(value_411))
                            finally:
                                _roots.heap.poll()
                            value_413 = _roots.keep(local_t2p_l10870_c65f7fe5dd_411)
                            value_414 = _roots.keep(value_413)
                        value_415 = _Cell(value_414)
                        _roots.operands[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onBeforeRedirect", 82.0, "onBeforeRedirect", 0.0, "function onBeforeRedirect() { [native code] }", False)
                                local_t2p_l10871_f68447ed1c_416 = _roots.bind(_Cell(value_416))
                            finally:
                                _roots.heap.poll()
                            value_418 = _roots.keep(local_t2p_l10871_f68447ed1c_416)
                            value_419 = _roots.keep(value_418)
                        value_420 = _Cell(value_419)
                        _roots.operands[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onResponseStarted", 83.0, "onResponseStarted", 0.0, "function onResponseStarted() { [native code] }", False)
                                local_t2p_l10872_5d776e84cf_421 = _roots.bind(_Cell(value_421))
                            finally:
                                _roots.heap.poll()
                            value_423 = _roots.keep(local_t2p_l10872_5d776e84cf_421)
                            value_424 = _roots.keep(value_423)
                        value_425 = _Cell(value_424)
                        _roots.operands[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onErrorOccurred", 84.0, "onErrorOccurred", 0.0, "function onErrorOccurred() { [native code] }", False)
                                local_t2p_l10873_ab988322a0_426 = _roots.bind(_Cell(value_426))
                            finally:
                                _roots.heap.poll()
                            value_428 = _roots.keep(local_t2p_l10873_ab988322a0_426)
                            value_429 = _roots.keep(value_428)
                        value_430 = _Cell(value_429)
                        _roots.operands[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.instance.onCompleted", 85.0, "onCompleted", 0.0, "function onCompleted() { [native code] }", False)
                                local_t2p_l10874_8a02f63851_431 = _roots.bind(_Cell(value_431))
                            finally:
                                _roots.heap.poll()
                            value_433 = _roots.keep(local_t2p_l10874_8a02f63851_431)
                            value_434 = _roots.keep(value_433)
                        value_435 = _Cell(value_434)
                        _roots.operands[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.prototype.constructor", 86.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10875_87a4349e36_436 = _roots.bind(_Cell(value_436))
                            finally:
                                _roots.heap.poll()
                            value_438 = _roots.keep(local_t2p_l10875_87a4349e36_436)
                            value_439 = _roots.keep(value_438)
                        value_440 = _Cell(value_439)
                        _roots.operands[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.constructor", 87.0, "Object", 1.0, "function Object() { [native code] }", True)
                                local_t2p_l10876_b3fc0e1772_441 = _roots.bind(_Cell(value_441))
                            finally:
                                _roots.heap.poll()
                            value_443 = _roots.keep(local_t2p_l10876_b3fc0e1772_441)
                            value_444 = _roots.keep(value_443)
                        value_445 = _Cell(value_444)
                        _roots.operands[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineGetter__", 88.0, "__defineGetter__", 2.0, "function __defineGetter__() { [native code] }", False)
                                local_t2p_l10877_afbc49bfc6_446 = _roots.bind(_Cell(value_446))
                            finally:
                                _roots.heap.poll()
                            value_448 = _roots.keep(local_t2p_l10877_afbc49bfc6_446)
                            value_449 = _roots.keep(value_448)
                        value_450 = _Cell(value_449)
                        _roots.operands[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__defineSetter__", 89.0, "__defineSetter__", 2.0, "function __defineSetter__() { [native code] }", False)
                                local_t2p_l10878_c109885729_451 = _roots.bind(_Cell(value_451))
                            finally:
                                _roots.heap.poll()
                            value_453 = _roots.keep(local_t2p_l10878_c109885729_451)
                            value_454 = _roots.keep(value_453)
                        value_455 = _Cell(value_454)
                        _roots.operands[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.hasOwnProperty", 90.0, "hasOwnProperty", 1.0, "function hasOwnProperty() { [native code] }", False)
                                local_t2p_l10879_9fffb55621_456 = _roots.bind(_Cell(value_456))
                            finally:
                                _roots.heap.poll()
                            value_458 = _roots.keep(local_t2p_l10879_9fffb55621_456)
                            value_459 = _roots.keep(value_458)
                        value_460 = _Cell(value_459)
                        _roots.operands[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupGetter__", 91.0, "__lookupGetter__", 1.0, "function __lookupGetter__() { [native code] }", False)
                                local_t2p_l10880_1d27a175cd_461 = _roots.bind(_Cell(value_461))
                            finally:
                                _roots.heap.poll()
                            value_463 = _roots.keep(local_t2p_l10880_1d27a175cd_461)
                            value_464 = _roots.keep(value_463)
                        value_465 = _Cell(value_464)
                        _roots.operands[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__lookupSetter__", 92.0, "__lookupSetter__", 1.0, "function __lookupSetter__() { [native code] }", False)
                                local_t2p_l10881_c4d7cbd4b9_466 = _roots.bind(_Cell(value_466))
                            finally:
                                _roots.heap.poll()
                            value_468 = _roots.keep(local_t2p_l10881_c4d7cbd4b9_466)
                            value_469 = _roots.keep(value_468)
                        value_470 = _Cell(value_469)
                        _roots.operands[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.isPrototypeOf", 93.0, "isPrototypeOf", 1.0, "function isPrototypeOf() { [native code] }", False)
                                local_t2p_l10882_943786f3d6_471 = _roots.bind(_Cell(value_471))
                            finally:
                                _roots.heap.poll()
                            value_473 = _roots.keep(local_t2p_l10882_943786f3d6_471)
                            value_474 = _roots.keep(value_473)
                        value_475 = _Cell(value_474)
                        _roots.operands[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.propertyIsEnumerable", 94.0, "propertyIsEnumerable", 1.0, "function propertyIsEnumerable() { [native code] }", False)
                                local_t2p_l10883_ee2b26bcef_476 = _roots.bind(_Cell(value_476))
                            finally:
                                _roots.heap.poll()
                            value_478 = _roots.keep(local_t2p_l10883_ee2b26bcef_476)
                            value_479 = _roots.keep(value_478)
                        value_480 = _Cell(value_479)
                        _roots.operands[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toString", 95.0, "toString", 0.0, "function toString() { [native code] }", False)
                                local_t2p_l10884_b1c11eb086_481 = _roots.bind(_Cell(value_481))
                            finally:
                                _roots.heap.poll()
                            value_483 = _roots.keep(local_t2p_l10884_b1c11eb086_481)
                            value_484 = _roots.keep(value_483)
                        value_485 = _Cell(value_484)
                        _roots.operands[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.valueOf", 96.0, "valueOf", 0.0, "function valueOf() { [native code] }", False)
                                local_t2p_l10885_468a8fc3fa_486 = _roots.bind(_Cell(value_486))
                            finally:
                                _roots.heap.poll()
                            value_488 = _roots.keep(local_t2p_l10885_468a8fc3fa_486)
                            value_489 = _roots.keep(value_488)
                        value_490 = _Cell(value_489)
                        _roots.operands[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.get", 97.0, "get __proto__", 0.0, "function get __proto__() { [native code] }", False)
                                local_t2p_l10886_994b6d1cb0_491 = _roots.bind(_Cell(value_491))
                            finally:
                                _roots.heap.poll()
                            value_493 = _roots.keep(local_t2p_l10886_994b6d1cb0_491)
                            value_494 = _roots.keep(value_493)
                        value_495 = _Cell(value_494)
                        _roots.operands[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.__proto__.set", 98.0, "set __proto__", 1.0, "function set __proto__() { [native code] }", False)
                                local_t2p_l10887_ee1f6b2b48_496 = _roots.bind(_Cell(value_496))
                            finally:
                                _roots.heap.poll()
                            value_498 = _roots.keep(local_t2p_l10887_ee1f6b2b48_496)
                            value_499 = _roots.keep(value_498)
                        value_500 = _Cell(value_499)
                        _roots.operands[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("WebRequest.base.toLocaleString", 99.0, "toLocaleString", 0.0, "function toLocaleString() { [native code] }", False)
                                local_t2p_l10888_49c9cb3f54_501 = _roots.bind(_Cell(value_501))
                            finally:
                                _roots.heap.poll()
                            value_503 = _roots.keep(local_t2p_l10888_49c9cb3f54_501)
                            value_504 = _roots.keep(value_503)
                        value_505 = _Cell(value_504)
                        _roots.operands[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAccentColor", 100.0, "getAccentColor", 0.0, "function getAccentColor() { [native code] }", False)
                                local_t2p_l10889_de1c4b58c0_506 = _roots.bind(_Cell(value_506))
                            finally:
                                _roots.heap.poll()
                            value_508 = _roots.keep(local_t2p_l10889_de1c4b58c0_506)
                            value_509 = _roots.keep(value_508)
                        value_510 = _Cell(value_509)
                        _roots.operands[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getColor", 101.0, "getColor", 0.0, "function getColor() { [native code] }", False)
                                local_t2p_l10890_74ae902fd9_511 = _roots.bind(_Cell(value_511))
                            finally:
                                _roots.heap.poll()
                            value_513 = _roots.keep(local_t2p_l10890_74ae902fd9_511)
                            value_514 = _roots.keep(value_513)
                        value_515 = _Cell(value_514)
                        _roots.operands[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getMediaAccessStatus", 102.0, "getMediaAccessStatus", 0.0, "function getMediaAccessStatus() { [native code] }", False)
                                local_t2p_l10891_b38cd4f3c5_516 = _roots.bind(_Cell(value_516))
                            finally:
                                _roots.heap.poll()
                            value_518 = _roots.keep(local_t2p_l10891_b38cd4f3c5_516)
                            value_519 = _roots.keep(value_518)
                        value_520 = _Cell(value_519)
                        _roots.operands[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postNotification", 103.0, "postNotification", 0.0, "function postNotification() { [native code] }", False)
                                local_t2p_l10892_dee292d8d0_521 = _roots.bind(_Cell(value_521))
                            finally:
                                _roots.heap.poll()
                            value_523 = _roots.keep(local_t2p_l10892_dee292d8d0_521)
                            value_524 = _roots.keep(value_523)
                        value_525 = _Cell(value_524)
                        _roots.operands[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeNotification", 104.0, "subscribeNotification", 0.0, "function subscribeNotification() { [native code] }", False)
                                local_t2p_l10893_c686dd6126_526 = _roots.bind(_Cell(value_526))
                            finally:
                                _roots.heap.poll()
                            value_528 = _roots.keep(local_t2p_l10893_c686dd6126_526)
                            value_529 = _roots.keep(value_528)
                        value_530 = _Cell(value_529)
                        _roots.operands[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeNotification", 105.0, "unsubscribeNotification", 0.0, "function unsubscribeNotification() { [native code] }", False)
                                local_t2p_l10894_94321ca88a_531 = _roots.bind(_Cell(value_531))
                            finally:
                                _roots.heap.poll()
                            value_533 = _roots.keep(local_t2p_l10894_94321ca88a_531)
                            value_534 = _roots.keep(value_533)
                        value_535 = _Cell(value_534)
                        _roots.operands[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postLocalNotification", 106.0, "postLocalNotification", 0.0, "function postLocalNotification() { [native code] }", False)
                                local_t2p_l10895_21ae8980c0_536 = _roots.bind(_Cell(value_536))
                            finally:
                                _roots.heap.poll()
                            value_538 = _roots.keep(local_t2p_l10895_21ae8980c0_536)
                            value_539 = _roots.keep(value_538)
                        value_540 = _Cell(value_539)
                        _roots.operands[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeLocalNotification", 107.0, "subscribeLocalNotification", 0.0, "function subscribeLocalNotification() { [native code] }", False)
                                local_t2p_l10896_a85ff7c7e3_541 = _roots.bind(_Cell(value_541))
                            finally:
                                _roots.heap.poll()
                            value_543 = _roots.keep(local_t2p_l10896_a85ff7c7e3_541)
                            value_544 = _roots.keep(value_543)
                        value_545 = _Cell(value_544)
                        _roots.operands[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeLocalNotification", 108.0, "unsubscribeLocalNotification", 0.0, "function unsubscribeLocalNotification() { [native code] }", False)
                                local_t2p_l10897_46b22aabb6_546 = _roots.bind(_Cell(value_546))
                            finally:
                                _roots.heap.poll()
                            value_548 = _roots.keep(local_t2p_l10897_46b22aabb6_546)
                            value_549 = _roots.keep(value_548)
                        value_550 = _Cell(value_549)
                        _roots.operands[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.postWorkspaceNotification", 109.0, "postWorkspaceNotification", 0.0, "function postWorkspaceNotification() { [native code] }", False)
                                local_t2p_l10898_ce731c9f32_551 = _roots.bind(_Cell(value_551))
                            finally:
                                _roots.heap.poll()
                            value_553 = _roots.keep(local_t2p_l10898_ce731c9f32_551)
                            value_554 = _roots.keep(value_553)
                        value_555 = _Cell(value_554)
                        _roots.operands[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.subscribeWorkspaceNotification", 110.0, "subscribeWorkspaceNotification", 0.0, "function subscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l10899_7d35f98965_556 = _roots.bind(_Cell(value_556))
                            finally:
                                _roots.heap.poll()
                            value_558 = _roots.keep(local_t2p_l10899_7d35f98965_556)
                            value_559 = _roots.keep(value_558)
                        value_560 = _Cell(value_559)
                        _roots.operands[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.unsubscribeWorkspaceNotification", 111.0, "unsubscribeWorkspaceNotification", 0.0, "function unsubscribeWorkspaceNotification() { [native code] }", False)
                                local_t2p_l10900_b9635a1abe_561 = _roots.bind(_Cell(value_561))
                            finally:
                                _roots.heap.poll()
                            value_563 = _roots.keep(local_t2p_l10900_b9635a1abe_561)
                            value_564 = _roots.keep(value_563)
                        value_565 = _Cell(value_564)
                        _roots.operands[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.registerDefaults", 112.0, "registerDefaults", 0.0, "function registerDefaults() { [native code] }", False)
                                local_t2p_l10901_2b13803d57_566 = _roots.bind(_Cell(value_566))
                            finally:
                                _roots.heap.poll()
                            value_568 = _roots.keep(local_t2p_l10901_2b13803d57_566)
                            value_569 = _roots.keep(value_568)
                        value_570 = _Cell(value_569)
                        _roots.operands[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getUserDefault", 113.0, "getUserDefault", 0.0, "function getUserDefault() { [native code] }", False)
                                local_t2p_l10902_b17dac42ef_571 = _roots.bind(_Cell(value_571))
                            finally:
                                _roots.heap.poll()
                            value_573 = _roots.keep(local_t2p_l10902_b17dac42ef_571)
                            value_574 = _roots.keep(value_573)
                        value_575 = _Cell(value_574)
                        _roots.operands[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.setUserDefault", 114.0, "setUserDefault", 0.0, "function setUserDefault() { [native code] }", False)
                                local_t2p_l10903_d6574960b8_576 = _roots.bind(_Cell(value_576))
                            finally:
                                _roots.heap.poll()
                            value_578 = _roots.keep(local_t2p_l10903_d6574960b8_576)
                            value_579 = _roots.keep(value_578)
                        value_580 = _Cell(value_579)
                        _roots.operands[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.removeUserDefault", 115.0, "removeUserDefault", 0.0, "function removeUserDefault() { [native code] }", False)
                                local_t2p_l10904_26407622bd_581 = _roots.bind(_Cell(value_581))
                            finally:
                                _roots.heap.poll()
                            value_583 = _roots.keep(local_t2p_l10904_26407622bd_581)
                            value_584 = _roots.keep(value_583)
                        value_585 = _Cell(value_584)
                        _roots.operands[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isSwipeTrackingFromScrollEventsEnabled", 116.0, "isSwipeTrackingFromScrollEventsEnabled", 0.0, "function isSwipeTrackingFromScrollEventsEnabled() { [native code] }", False)
                                local_t2p_l10905_6b0dd99b99_586 = _roots.bind(_Cell(value_586))
                            finally:
                                _roots.heap.poll()
                            value_588 = _roots.keep(local_t2p_l10905_6b0dd99b99_586)
                            value_589 = _roots.keep(value_588)
                        value_590 = _Cell(value_589)
                        _roots.operands[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getEffectiveAppearance", 117.0, "getEffectiveAppearance", 0.0, "function getEffectiveAppearance() { [native code] }", False)
                                local_t2p_l10906_6955f6c64a_591 = _roots.bind(_Cell(value_591))
                            finally:
                                _roots.heap.poll()
                            value_593 = _roots.keep(local_t2p_l10906_6955f6c64a_591)
                            value_594 = _roots.keep(value_593)
                        value_595 = _Cell(value_594)
                        _roots.operands[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getSystemColor", 118.0, "getSystemColor", 0.0, "function getSystemColor() { [native code] }", False)
                                local_t2p_l10907_5ccfd1d1ec_596 = _roots.bind(_Cell(value_596))
                            finally:
                                _roots.heap.poll()
                            value_598 = _roots.keep(local_t2p_l10907_5ccfd1d1ec_596)
                            value_599 = _roots.keep(value_598)
                        value_600 = _Cell(value_599)
                        _roots.operands[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.canPromptTouchID", 119.0, "canPromptTouchID", 0.0, "function canPromptTouchID() { [native code] }", False)
                                local_t2p_l10908_1ce8aa65f4_601 = _roots.bind(_Cell(value_601))
                            finally:
                                _roots.heap.poll()
                            value_603 = _roots.keep(local_t2p_l10908_1ce8aa65f4_601)
                            value_604 = _roots.keep(value_603)
                        value_605 = _Cell(value_604)
                        _roots.operands[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.promptTouchID", 120.0, "promptTouchID", 0.0, "function promptTouchID() { [native code] }", False)
                                local_t2p_l10909_4fea027284_606 = _roots.bind(_Cell(value_606))
                            finally:
                                _roots.heap.poll()
                            value_608 = _roots.keep(local_t2p_l10909_4fea027284_606)
                            value_609 = _roots.keep(value_608)
                        value_610 = _Cell(value_609)
                        _roots.operands[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.isTrustedAccessibilityClient", 121.0, "isTrustedAccessibilityClient", 0.0, "function isTrustedAccessibilityClient() { [native code] }", False)
                                local_t2p_l10910_2f257e9f0c_611 = _roots.bind(_Cell(value_611))
                            finally:
                                _roots.heap.poll()
                            value_613 = _roots.keep(local_t2p_l10910_2f257e9f0c_611)
                            value_614 = _roots.keep(value_613)
                        value_615 = _Cell(value_614)
                        _roots.operands[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.askForMediaAccess", 122.0, "askForMediaAccess", 0.0, "function askForMediaAccess() { [native code] }", False)
                                local_t2p_l10911_e1a1b93a49_616 = _roots.bind(_Cell(value_616))
                            finally:
                                _roots.heap.poll()
                            value_618 = _roots.keep(local_t2p_l10911_e1a1b93a49_616)
                            value_619 = _roots.keep(value_618)
                        value_620 = _Cell(value_619)
                        _roots.operands[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.accessibilityDisplayShouldReduceTransparency.get", 123.0, "get", 0.0, "()=>(e(),t)", False)
                                local_t2p_l10912_25aaa21389_621 = _roots.bind(_Cell(value_621))
                            finally:
                                _roots.heap.poll()
                            value_623 = _roots.keep(local_t2p_l10912_25aaa21389_621)
                            value_624 = _roots.keep(value_623)
                        value_625 = _Cell(value_624)
                        _roots.operands[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.getAnimationSettings", 124.0, "getAnimationSettings", 0.0, "function getAnimationSettings() { [native code] }", False)
                                local_t2p_l10913_31cf8a4755_626 = _roots.bind(_Cell(value_626))
                            finally:
                                _roots.heap.poll()
                            value_628 = _roots.keep(local_t2p_l10913_31cf8a4755_626)
                            value_629 = _roots.keep(value_628)
                        value_630 = _Cell(value_629)
                        _roots.operands[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.instance.effectiveAppearance.get", 125.0, "get", 0.0, "()=>e.call(n)", False)
                                local_t2p_l10914_a0b38e57ea_631 = _roots.bind(_Cell(value_631))
                            finally:
                                _roots.heap.poll()
                            value_633 = _roots.keep(local_t2p_l10914_a0b38e57ea_631)
                            value_634 = _roots.keep(value_633)
                        value_635 = _Cell(value_634)
                        _roots.operands[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.prototype.constructor", 126.0, "SystemPreferences", 0.0, "function SystemPreferences() { [native code] }", True)
                                local_t2p_l10915_33de990a5b_636 = _roots.bind(_Cell(value_636))
                            finally:
                                _roots.heap.poll()
                            value_638 = _roots.keep(local_t2p_l10915_33de990a5b_636)
                            value_639 = _roots.keep(value_638)
                        value_640 = _Cell(value_639)
                        _roots.operands[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("SystemPreferences.base.constructor", 72.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10916_3df2fe3a8d_641 = _roots.bind(_Cell(value_641))
                            finally:
                                _roots.heap.poll()
                            value_643 = _roots.keep(local_t2p_l10916_3df2fe3a8d_641)
                            value_644 = _roots.keep(value_643)
                        value_645 = _Cell(value_644)
                        _roots.operands[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.resolve", 127.0, "resolve", 0.0, "resolve(...args) {\n    if (args.length === 0 || (args.length === 1 && (args[0] === '' || args[0] === '.'))) {\n      const cwd = posixCwd();\n      if (StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH) {\n        return cwd;\n      }\n    }\n    let resolvedPath = '';\n    let resolvedAbsolute = false;\n\n    for (let i = args.length - 1; i >= 0 && !resolvedAbsolute; i--) {\n      const path = args[i];\n      validateString(path, `paths[${i}]`);\n\n      // Skip empty entries\n      if (path.length === 0) {\n        continue;\n      }\n\n      resolvedPath = `${path}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(path, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    if (!resolvedAbsolute) {\n      const cwd = posixCwd();\n      resolvedPath = `${cwd}/${resolvedPath}`;\n      resolvedAbsolute =\n        StringPrototypeCharCodeAt(cwd, 0) === CHAR_FORWARD_SLASH;\n    }\n\n    // At this point the path should be resolved to a full absolute path, but\n    // handle relative paths to be safe (might happen when process.cwd() fails)\n\n    // Normalize the path\n    resolvedPath = normalizeString(resolvedPath, !resolvedAbsolute, '/',\n                                   isPosixPathSeparator);\n\n    if (resolvedAbsolute) {\n      return `/${resolvedPath}`;\n    }\n    return resolvedPath.length > 0 ? resolvedPath : '.';\n  }", False)
                                local_t2p_l10917_a1ef680eac_646 = _roots.bind(_Cell(value_646))
                            finally:
                                _roots.heap.poll()
                            value_648 = _roots.keep(local_t2p_l10917_a1ef680eac_646)
                            value_649 = _roots.keep(value_648)
                        value_650 = _Cell(value_649)
                        _roots.operands[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Path.posix.extname", 135.0, "extname", 1.0, "extname(path) {\n    validateString(path, 'path');\n    let startDot = -1;\n    let startPart = 0;\n    let end = -1;\n    let matchedSlash = true;\n    // Track the state of characters (if any) we see before our first dot and\n    // after any path separator we find\n    let preDotState = 0;\n    for (let i = path.length - 1; i >= 0; --i) {\n      const char = path[i];\n      if (char === '/') {\n        // If we reached a path separator that was not part of a set of path\n        // separators at the end of the string, stop now\n        if (!matchedSlash) {\n          startPart = i + 1;\n          break;\n        }\n        continue;\n      }\n      if (end === -1) {\n        // We saw the first non-path separator, mark this as the end of our\n        // extension\n        matchedSlash = false;\n        end = i + 1;\n      }\n      if (char === '.') {\n        // If this is our first dot, mark it as the start of our extension\n        if (startDot === -1)\n          startDot = i;\n        else if (preDotState !== 1)\n          preDotState = 1;\n      } else if (startDot !== -1) {\n        // We saw a non-dot and non-path separator before our dot, so we should\n        // have a good chance at having a non-empty extension\n        preDotState = -1;\n      }\n    }\n\n    if (startDot === -1 ||\n        end === -1 ||\n        // We saw a non-dot character immediately before the dot\n        preDotState === 0 ||\n        // The (right-most) trimmed path component is exactly '..'\n        (preDotState === 1 &&\n         startDot === end - 1 &&\n         startDot === startPart + 1)) {\n      return '';\n    }\n    return StringPrototypeSlice(path, startDot, end);\n  }", False)
                                local_t2p_l10918_281c953dac_651 = _roots.bind(_Cell(value_651))
                            finally:
                                _roots.heap.poll()
                            value_653 = _roots.keep(local_t2p_l10918_281c953dac_651)
                            value_654 = _roots.keep(value_653)
                        value_655 = _Cell(value_654)
                        _roots.operands[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.get", 141.0, "get href", 0.0, "get href() {\n    // Updates to URLSearchParams are lazily propagated to URL, so we need to check we're in sync.\n    this.#ensureSearchParamsUpdated();\n    return this.#context.href;\n  }", False)
                                local_t2p_l10919_1311bf2786_656 = _roots.bind(_Cell(value_656))
                            finally:
                                _roots.heap.poll()
                            value_658 = _roots.keep(local_t2p_l10919_1311bf2786_656)
                            value_659 = _roots.keep(value_658)
                        value_660 = _Cell(value_659)
                        _roots.operands[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.href.set", 142.0, "set href", 1.0, "set href(value) {\n    value = `${value}`;\n    const href = bindingUrl.update(this.#context.href, updateActions.kHref, value);\n    if (!href) { throw new ERR_INVALID_URL(value); }\n    this.#updateContext(href, true);\n  }", False)
                                local_t2p_l10920_8c7348a692_661 = _roots.bind(_Cell(value_661))
                            finally:
                                _roots.heap.poll()
                            value_663 = _roots.keep(local_t2p_l10920_8c7348a692_661)
                            value_664 = _roots.keep(value_663)
                        value_665 = _Cell(value_664)
                        _roots.operands[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.origin.get", 143.0, "get origin", 0.0, "get origin() {\n    const protocol = StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n\n    // Check if scheme_type is not `NOT_SPECIAL`\n    if (this.#context.scheme_type !== 1) {\n      // Check if scheme_type is `FILE`\n      if (this.#context.scheme_type === 6) {\n        return 'null';\n      }\n      return `${protocol}//${this.host}`;\n    }\n\n    if (protocol === 'blob:') {\n      const path = this.pathname;\n      if (path.length > 0) {\n        try {\n          const out = new URL(path);\n          // Only return origin of scheme is `http` or `https`\n          // Otherwise return a new opaque origin (null).\n          if (out.#context.scheme_type === 0 || out.#context.scheme_type === 2) {\n            return `${out.protocol}//${out.host}`;\n          }\n        } catch {\n          // Do nothing.\n        }\n      }\n    }\n\n    return 'null';\n  }", False)
                                local_t2p_l10921_8f712997ab_666 = _roots.bind(_Cell(value_666))
                            finally:
                                _roots.heap.poll()
                            value_668 = _roots.keep(local_t2p_l10921_8f712997ab_666)
                            value_669 = _roots.keep(value_668)
                        value_670 = _Cell(value_669)
                        _roots.operands[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.get", 144.0, "get protocol", 0.0, "get protocol() {\n    return StringPrototypeSlice(this.#context.href, 0, this.#context.protocol_end);\n  }", False)
                                local_t2p_l10922_b2b7e896ac_671 = _roots.bind(_Cell(value_671))
                            finally:
                                _roots.heap.poll()
                            value_673 = _roots.keep(local_t2p_l10922_b2b7e896ac_671)
                            value_674 = _roots.keep(value_673)
                        value_675 = _Cell(value_674)
                        _roots.operands[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.protocol.set", 145.0, "set protocol", 1.0, "set protocol(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kProtocol, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l10923_41c8c39b42_676 = _roots.bind(_Cell(value_676))
                            finally:
                                _roots.heap.poll()
                            value_678 = _roots.keep(local_t2p_l10923_41c8c39b42_676)
                            value_679 = _roots.keep(value_678)
                        value_680 = _Cell(value_679)
                        _roots.operands[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.get", 150.0, "get host", 0.0, "get host() {\n    let startsAt = this.#context.host_start;\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    // If we have an empty host, then the space between components.host_end and\n    // components.pathname_start may be occupied by /.\n    if (startsAt === this.#context.host_end) {\n      return '';\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.pathname_start);\n  }", False)
                                local_t2p_l10924_e1dfb0fd92_681 = _roots.bind(_Cell(value_681))
                            finally:
                                _roots.heap.poll()
                            value_683 = _roots.keep(local_t2p_l10924_e1dfb0fd92_681)
                            value_684 = _roots.keep(value_683)
                        value_685 = _Cell(value_684)
                        _roots.operands[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.host.set", 151.0, "set host", 1.0, "set host(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHost, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l10925_3d453508ab_686 = _roots.bind(_Cell(value_686))
                            finally:
                                _roots.heap.poll()
                            value_688 = _roots.keep(local_t2p_l10925_3d453508ab_686)
                            value_689 = _roots.keep(value_688)
                        value_690 = _Cell(value_689)
                        _roots.operands[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.get", 152.0, "get hostname", 0.0, "get hostname() {\n    let startsAt = this.#context.host_start;\n    // host_start might be \"@\" if the URL has credentials\n    if (this.#context.href[startsAt] === '@') {\n      startsAt++;\n    }\n    return StringPrototypeSlice(this.#context.href, startsAt, this.#context.host_end);\n  }", False)
                                local_t2p_l10926_87ca5ced5c_691 = _roots.bind(_Cell(value_691))
                            finally:
                                _roots.heap.poll()
                            value_693 = _roots.keep(local_t2p_l10926_87ca5ced5c_691)
                            value_694 = _roots.keep(value_693)
                        value_695 = _Cell(value_694)
                        _roots.operands[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("URL.views.hostname.set", 153.0, "set hostname", 1.0, "set hostname(value) {\n    const href = bindingUrl.update(this.#context.href, updateActions.kHostname, `${value}`);\n    if (href) {\n      this.#updateContext(href);\n    }\n  }", False)
                                local_t2p_l10927_27a1a363d1_696 = _roots.bind(_Cell(value_696))
                            finally:
                                _roots.heap.poll()
                            value_698 = _roots.keep(local_t2p_l10927_27a1a363d1_696)
                            value_699 = _roots.keep(value_698)
                        value_700 = _Cell(value_699)
                        _roots.operands[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Native.reply", 165.0, "", 0.0, "function () { [native code] }", True)
                                local_t2p_l10928_ce20754676_701 = _roots.bind(_Cell(value_701))
                            finally:
                                _roots.heap.poll()
                            value_703 = _roots.keep(local_t2p_l10928_ce20754676_701)
                            value_704 = _roots.keep(value_703)
                        value_705 = _Cell(value_704)
                        _roots.operands[-1].append(value_705)
                        value_706 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705], 141))
                        local_t2p_l10929_74dbb828bc_706 = _roots.bind(_Cell(value_706))
                    value_708 = _roots.keep(local_t2p_l10929_74dbb828bc_706)
                    value_709 = _roots.keep(value_708)
                _roots.operands[0].append(value_709)
                return value_709
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf(state):
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "fromPartition", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10930_cdb293f558_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10930_cdb293f558_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "fromPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10931_6d97256fc1_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10931_6d97256fc1_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("session", "defaultSession", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10932_266a4a3df2_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10932_266a4a3df2_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_events", True, True, True, False, "object", False, False, 0.0)
                                local_t2p_l10933_61e0a1ab9b_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10933_61e0a1ab9b_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.instance", "_eventsCount", True, True, True, False, "number", False, False, 5.0)
                                local_t2p_l10934_239c04074c_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10934_239c04074c_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveHost", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10935_ed7e52bf7a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10935_ed7e52bf7a_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "resolveProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10936_90f31e322f_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10936_90f31e322f_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getCacheSize", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10937_280d6c0622_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10937_280d6c0622_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10938_ed2fd4e1bc_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10938_ed2fd4e1bc_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10939_056f1383f9_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10939_056f1383f9_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "flushStorageData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10940_37abf047a2_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10940_37abf047a2_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setProxy", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10941_44bf2639f2_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10941_44bf2639f2_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "forceReloadProxyConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10942_2440e2d8d9_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10942_2440e2d8d9_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDownloadPath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10943_28d4f45003_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10943_28d4f45003_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "enableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10944_0772d5d5ba_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10944_0772d5d5ba_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "disableNetworkEmulation", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10945_406778face_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10945_406778face_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCertificateVerifyProc", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10946_76a60fbfc2_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10946_76a60fbfc2_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10947_3f12a48df0_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10947_3f12a48df0_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPermissionCheckHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10948_f72282cabf_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10948_f72282cabf_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10949_1ba10183fb_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10949_1ba10183fb_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDevicePermissionHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10950_a73436e632_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10950_a73436e632_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUSBProtectedClassesHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10951_0f211192c0_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10951_0f211192c0_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setBluetoothPairingHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10952_264136c136_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10952_264136c136_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearHostResolverCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10953_f482536d1f_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10953_f482536d1f_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearAuthCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10954_9f4a77600a_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10954_9f4a77600a_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "allowNTLMCredentialsForDomains", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10955_dc4396b00f_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10955_dc4396b00f_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isPersistent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10956_71cbab03a4_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10956_71cbab03a4_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10957_75a51777e0_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10957_75a51777e0_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getUserAgent", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10958_0eaecca79b_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10958_0eaecca79b_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSSLConfig", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10959_ead0babd4a_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10959_ead0babd4a_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getBlobData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10960_abe884cfb2_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10960_abe884cfb2_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "downloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10961_457e4c8371_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10961_457e4c8371_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "createInterruptedDownload", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10962_7f1a9838dc_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l10962_7f1a9838dc_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "registerPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10963_0ee733e884_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l10963_0ee733e884_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "unregisterPreloadScript", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10964_573bc28662_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l10964_573bc28662_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloadScripts", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10965_8221dadab7_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l10965_8221dadab7_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryUsageInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10966_df2a2d54e1_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l10966_df2a2d54e1_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSharedDictionaryInfo", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10967_477632d4fe_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l10967_477632d4fe_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCache", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10968_6a74e495af_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l10968_6a74e495af_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearSharedDictionaryCacheForIsolationKey", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10969_f927b9b55b_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l10969_f927b9b55b_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        with _roots.heap.scope_context:
                            try:
                                value_201 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10970_1990701354_201 = _roots.bind(_Cell(value_201))
                            finally:
                                _roots.heap.poll()
                            value_203 = _roots.keep(local_t2p_l10970_1990701354_201)
                            value_204 = _roots.keep(value_203)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        with _roots.heap.scope_context:
                            try:
                                value_206 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerLanguages", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10971_a19199d422_206 = _roots.bind(_Cell(value_206))
                            finally:
                                _roots.heap.poll()
                            value_208 = _roots.keep(local_t2p_l10971_a19199d422_206)
                            value_209 = _roots.keep(value_208)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        with _roots.heap.scope_context:
                            try:
                                value_211 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "availableSpellCheckerLanguages", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10972_9ad71b7c8c_211 = _roots.bind(_Cell(value_211))
                            finally:
                                _roots.heap.poll()
                            value_213 = _roots.keep(local_t2p_l10972_9ad71b7c8c_211)
                            value_214 = _roots.keep(value_213)
                        value_215 = _Cell(value_214)
                        _roots.operands[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerDictionaryDownloadURL", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10973_0295534820_216 = _roots.bind(_Cell(value_216))
                            finally:
                                _roots.heap.poll()
                            value_218 = _roots.keep(local_t2p_l10973_0295534820_216)
                            value_219 = _roots.keep(value_218)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        with _roots.heap.scope_context:
                            try:
                                value_221 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "listWordsInSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10974_1b2aace083_221 = _roots.bind(_Cell(value_221))
                            finally:
                                _roots.heap.poll()
                            value_223 = _roots.keep(local_t2p_l10974_1b2aace083_221)
                            value_224 = _roots.keep(value_223)
                        value_225 = _Cell(value_224)
                        _roots.operands[-1].append(value_225)
                        with _roots.heap.scope_context:
                            try:
                                value_226 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "addWordToSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10975_5a95fe33d1_226 = _roots.bind(_Cell(value_226))
                            finally:
                                _roots.heap.poll()
                            value_228 = _roots.keep(local_t2p_l10975_5a95fe33d1_226)
                            value_229 = _roots.keep(value_228)
                        value_230 = _Cell(value_229)
                        _roots.operands[-1].append(value_230)
                        with _roots.heap.scope_context:
                            try:
                                value_231 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeWordFromSpellCheckerDictionary", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10976_6f00eced28_231 = _roots.bind(_Cell(value_231))
                            finally:
                                _roots.heap.poll()
                            value_233 = _roots.keep(local_t2p_l10976_6f00eced28_231)
                            value_234 = _roots.keep(value_233)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        with _roots.heap.scope_context:
                            try:
                                value_236 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10977_a08e4aa478_236 = _roots.bind(_Cell(value_236))
                            finally:
                                _roots.heap.poll()
                            value_238 = _roots.keep(local_t2p_l10977_a08e4aa478_236)
                            value_239 = _roots.keep(value_238)
                        value_240 = _Cell(value_239)
                        _roots.operands[-1].append(value_240)
                        with _roots.heap.scope_context:
                            try:
                                value_241 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "isSpellCheckerEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10978_23c942749e_241 = _roots.bind(_Cell(value_241))
                            finally:
                                _roots.heap.poll()
                            value_243 = _roots.keep(local_t2p_l10978_23c942749e_241)
                            value_244 = _roots.keep(value_243)
                        value_245 = _Cell(value_244)
                        _roots.operands[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "spellCheckerEnabled", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l10979_be79cba6c1_246 = _roots.bind(_Cell(value_246))
                            finally:
                                _roots.heap.poll()
                            value_248 = _roots.keep(local_t2p_l10979_be79cba6c1_246)
                            value_249 = _roots.keep(value_248)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        with _roots.heap.scope_context:
                            try:
                                value_251 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "preconnect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10980_25ea71043f_251 = _roots.bind(_Cell(value_251))
                            finally:
                                _roots.heap.poll()
                            value_253 = _roots.keep(local_t2p_l10980_25ea71043f_251)
                            value_254 = _roots.keep(value_253)
                        value_255 = _Cell(value_254)
                        _roots.operands[-1].append(value_255)
                        with _roots.heap.scope_context:
                            try:
                                value_256 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "closeAllConnections", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10981_d1dad9fa23_256 = _roots.bind(_Cell(value_256))
                            finally:
                                _roots.heap.poll()
                            value_258 = _roots.keep(local_t2p_l10981_d1dad9fa23_256)
                            value_259 = _roots.keep(value_258)
                        value_260 = _Cell(value_259)
                        _roots.operands[-1].append(value_260)
                        with _roots.heap.scope_context:
                            try:
                                value_261 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getStoragePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10982_feb2082898_261 = _roots.bind(_Cell(value_261))
                            finally:
                                _roots.heap.poll()
                            value_263 = _roots.keep(local_t2p_l10982_feb2082898_261)
                            value_264 = _roots.keep(value_263)
                        value_265 = _Cell(value_264)
                        _roots.operands[-1].append(value_265)
                        with _roots.heap.scope_context:
                            try:
                                value_266 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setCodeCachePath", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10983_d88ef2dfbf_266 = _roots.bind(_Cell(value_266))
                            finally:
                                _roots.heap.poll()
                            value_268 = _roots.keep(local_t2p_l10983_d88ef2dfbf_266)
                            value_269 = _roots.keep(value_268)
                        value_270 = _Cell(value_269)
                        _roots.operands[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearCodeCaches", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10984_b870bac4aa_271 = _roots.bind(_Cell(value_271))
                            finally:
                                _roots.heap.poll()
                            value_273 = _roots.keep(local_t2p_l10984_b870bac4aa_271)
                            value_274 = _roots.keep(value_273)
                        value_275 = _Cell(value_274)
                        _roots.operands[-1].append(value_275)
                        with _roots.heap.scope_context:
                            try:
                                value_276 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "clearData", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10985_c823ba6d36_276 = _roots.bind(_Cell(value_276))
                            finally:
                                _roots.heap.poll()
                            value_278 = _roots.keep(local_t2p_l10985_c823ba6d36_276)
                            value_279 = _roots.keep(value_278)
                        value_280 = _Cell(value_279)
                        _roots.operands[-1].append(value_280)
                        with _roots.heap.scope_context:
                            try:
                                value_281 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "cookies", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10986_a4986710dd_281 = _roots.bind(_Cell(value_281))
                            finally:
                                _roots.heap.poll()
                            value_283 = _roots.keep(local_t2p_l10986_a4986710dd_281)
                            value_284 = _roots.keep(value_283)
                        value_285 = _Cell(value_284)
                        _roots.operands[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "extensions", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10987_df691f44e2_286 = _roots.bind(_Cell(value_286))
                            finally:
                                _roots.heap.poll()
                            value_288 = _roots.keep(local_t2p_l10987_df691f44e2_286)
                            value_289 = _roots.keep(value_288)
                        value_290 = _Cell(value_289)
                        _roots.operands[-1].append(value_290)
                        with _roots.heap.scope_context:
                            try:
                                value_291 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "netLog", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10988_22f1c2ead5_291 = _roots.bind(_Cell(value_291))
                            finally:
                                _roots.heap.poll()
                            value_293 = _roots.keep(local_t2p_l10988_22f1c2ead5_291)
                            value_294 = _roots.keep(value_293)
                        value_295 = _Cell(value_294)
                        _roots.operands[-1].append(value_295)
                        with _roots.heap.scope_context:
                            try:
                                value_296 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "protocol", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10989_7aa6245f27_296 = _roots.bind(_Cell(value_296))
                            finally:
                                _roots.heap.poll()
                            value_298 = _roots.keep(local_t2p_l10989_7aa6245f27_296)
                            value_299 = _roots.keep(value_298)
                        value_300 = _Cell(value_299)
                        _roots.operands[-1].append(value_300)
                        with _roots.heap.scope_context:
                            try:
                                value_301 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "serviceWorkers", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10990_44514f1b53_301 = _roots.bind(_Cell(value_301))
                            finally:
                                _roots.heap.poll()
                            value_303 = _roots.keep(local_t2p_l10990_44514f1b53_301)
                            value_304 = _roots.keep(value_303)
                        value_305 = _Cell(value_304)
                        _roots.operands[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "webRequest", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10991_ca6faf6bb9_306 = _roots.bind(_Cell(value_306))
                            finally:
                                _roots.heap.poll()
                            value_308 = _roots.keep(local_t2p_l10991_ca6faf6bb9_306)
                            value_309 = _roots.keep(value_308)
                        value_310 = _Cell(value_309)
                        _roots.operands[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "storagePath", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l10992_1b67cf6985_311 = _roots.bind(_Cell(value_311))
                            finally:
                                _roots.heap.poll()
                            value_313 = _roots.keep(local_t2p_l10992_1b67cf6985_311)
                            value_314 = _roots.keep(value_313)
                        value_315 = _Cell(value_314)
                        _roots.operands[-1].append(value_315)
                        with _roots.heap.scope_context:
                            try:
                                value_316 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10993_4f67ccdaa4_316 = _roots.bind(_Cell(value_316))
                            finally:
                                _roots.heap.poll()
                            value_318 = _roots.keep(local_t2p_l10993_4f67ccdaa4_316)
                            value_319 = _roots.keep(value_318)
                        value_320 = _Cell(value_319)
                        _roots.operands[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "_init", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10994_3ade06e3a3_321 = _roots.bind(_Cell(value_321))
                            finally:
                                _roots.heap.poll()
                            value_323 = _roots.keep(local_t2p_l10994_3ade06e3a3_321)
                            value_324 = _roots.keep(value_323)
                        value_325 = _Cell(value_324)
                        _roots.operands[-1].append(value_325)
                        with _roots.heap.scope_context:
                            try:
                                value_326 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "fetch", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10995_a3a10c0792_326 = _roots.bind(_Cell(value_326))
                            finally:
                                _roots.heap.poll()
                            value_328 = _roots.keep(local_t2p_l10995_a3a10c0792_326)
                            value_329 = _roots.keep(value_328)
                        value_330 = _Cell(value_329)
                        _roots.operands[-1].append(value_330)
                        with _roots.heap.scope_context:
                            try:
                                value_331 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setDisplayMediaRequestHandler", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10996_774c0705f7_331 = _roots.bind(_Cell(value_331))
                            finally:
                                _roots.heap.poll()
                            value_333 = _roots.keep(local_t2p_l10996_774c0705f7_331)
                            value_334 = _roots.keep(value_333)
                        value_335 = _Cell(value_334)
                        _roots.operands[-1].append(value_335)
                        with _roots.heap.scope_context:
                            try:
                                value_336 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10997_cf94b3283d_336 = _roots.bind(_Cell(value_336))
                            finally:
                                _roots.heap.poll()
                            value_338 = _roots.keep(local_t2p_l10997_cf94b3283d_336)
                            value_339 = _roots.keep(value_338)
                        value_340 = _Cell(value_339)
                        _roots.operands[-1].append(value_340)
                        with _roots.heap.scope_context:
                            try:
                                value_341 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "setPreloads", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10998_4d31072661_341 = _roots.bind(_Cell(value_341))
                            finally:
                                _roots.heap.poll()
                            value_343 = _roots.keep(local_t2p_l10998_4d31072661_341)
                            value_344 = _roots.keep(value_343)
                        value_345 = _Cell(value_344)
                        _roots.operands[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getAllExtensions", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l10999_54fbb2e947_346 = _roots.bind(_Cell(value_346))
                            finally:
                                _roots.heap.poll()
                            value_348 = _roots.keep(local_t2p_l10999_54fbb2e947_346)
                            value_349 = _roots.keep(value_348)
                        value_350 = _Cell(value_349)
                        _roots.operands[-1].append(value_350)
                        with _roots.heap.scope_context:
                            try:
                                value_351 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "getExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11000_8b9b28fcc3_351 = _roots.bind(_Cell(value_351))
                            finally:
                                _roots.heap.poll()
                            value_353 = _roots.keep(local_t2p_l11000_8b9b28fcc3_351)
                            value_354 = _roots.keep(value_353)
                        value_355 = _Cell(value_354)
                        _roots.operands[-1].append(value_355)
                        with _roots.heap.scope_context:
                            try:
                                value_356 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "loadExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11001_e16a07c699_356 = _roots.bind(_Cell(value_356))
                            finally:
                                _roots.heap.poll()
                            value_358 = _roots.keep(local_t2p_l11001_e16a07c699_356)
                            value_359 = _roots.keep(value_358)
                        value_360 = _Cell(value_359)
                        _roots.operands[-1].append(value_360)
                        with _roots.heap.scope_context:
                            try:
                                value_361 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.prototype", "removeExtension", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11002_0d93c3f0f6_361 = _roots.bind(_Cell(value_361))
                            finally:
                                _roots.heap.poll()
                            value_363 = _roots.keep(local_t2p_l11002_0d93c3f0f6_361)
                            value_364 = _roots.keep(value_363)
                        value_365 = _Cell(value_364)
                        _roots.operands[-1].append(value_365)
                        with _roots.heap.scope_context:
                            try:
                                value_366 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l11003_d7ce5a58dd_366 = _roots.bind(_Cell(value_366))
                            finally:
                                _roots.heap.poll()
                            value_368 = _roots.keep(local_t2p_l11003_d7ce5a58dd_366)
                            value_369 = _roots.keep(value_368)
                        value_370 = _Cell(value_369)
                        _roots.operands[-1].append(value_370)
                        with _roots.heap.scope_context:
                            try:
                                value_371 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l11004_5d8375a6b9_371 = _roots.bind(_Cell(value_371))
                            finally:
                                _roots.heap.poll()
                            value_373 = _roots.keep(local_t2p_l11004_5d8375a6b9_371)
                            value_374 = _roots.keep(value_373)
                        value_375 = _Cell(value_374)
                        _roots.operands[-1].append(value_375)
                        with _roots.heap.scope_context:
                            try:
                                value_376 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l11005_dee5a66a2b_376 = _roots.bind(_Cell(value_376))
                            finally:
                                _roots.heap.poll()
                            value_378 = _roots.keep(local_t2p_l11005_dee5a66a2b_376)
                            value_379 = _roots.keep(value_378)
                        value_380 = _Cell(value_379)
                        _roots.operands[-1].append(value_380)
                        with _roots.heap.scope_context:
                            try:
                                value_381 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Session.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11006_5e6e416ddb_381 = _roots.bind(_Cell(value_381))
                            finally:
                                _roots.heap.poll()
                            value_383 = _roots.keep(local_t2p_l11006_5e6e416ddb_381)
                            value_384 = _roots.keep(value_383)
                        value_385 = _Cell(value_384)
                        _roots.operands[-1].append(value_385)
                        with _roots.heap.scope_context:
                            try:
                                value_386 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "get", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11007_3ac8785889_386 = _roots.bind(_Cell(value_386))
                            finally:
                                _roots.heap.poll()
                            value_388 = _roots.keep(local_t2p_l11007_3ac8785889_386)
                            value_389 = _roots.keep(value_388)
                        value_390 = _Cell(value_389)
                        _roots.operands[-1].append(value_390)
                        with _roots.heap.scope_context:
                            try:
                                value_391 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "remove", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11008_ee962d6653_391 = _roots.bind(_Cell(value_391))
                            finally:
                                _roots.heap.poll()
                            value_393 = _roots.keep(local_t2p_l11008_ee962d6653_391)
                            value_394 = _roots.keep(value_393)
                        value_395 = _Cell(value_394)
                        _roots.operands[-1].append(value_395)
                        with _roots.heap.scope_context:
                            try:
                                value_396 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "set", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11009_8f2b4f3fd8_396 = _roots.bind(_Cell(value_396))
                            finally:
                                _roots.heap.poll()
                            value_398 = _roots.keep(local_t2p_l11009_8f2b4f3fd8_396)
                            value_399 = _roots.keep(value_398)
                        value_400 = _Cell(value_399)
                        _roots.operands[-1].append(value_400)
                        with _roots.heap.scope_context:
                            try:
                                value_401 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.instance", "flushStore", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11010_cece93e078_401 = _roots.bind(_Cell(value_401))
                            finally:
                                _roots.heap.poll()
                            value_403 = _roots.keep(local_t2p_l11010_cece93e078_401)
                            value_404 = _roots.keep(value_403)
                        value_405 = _Cell(value_404)
                        _roots.operands[-1].append(value_405)
                        with _roots.heap.scope_context:
                            try:
                                value_406 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11011_f2e504417f_406 = _roots.bind(_Cell(value_406))
                            finally:
                                _roots.heap.poll()
                            value_408 = _roots.keep(local_t2p_l11011_f2e504417f_406)
                            value_409 = _roots.keep(value_408)
                        value_410 = _Cell(value_409)
                        _roots.operands[-1].append(value_410)
                        with _roots.heap.scope_context:
                            try:
                                value_411 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l11012_8eb7089f3d_411 = _roots.bind(_Cell(value_411))
                            finally:
                                _roots.heap.poll()
                            value_413 = _roots.keep(local_t2p_l11012_8eb7089f3d_411)
                            value_414 = _roots.keep(value_413)
                        value_415 = _Cell(value_414)
                        _roots.operands[-1].append(value_415)
                        with _roots.heap.scope_context:
                            try:
                                value_416 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l11013_f151bb8c90_416 = _roots.bind(_Cell(value_416))
                            finally:
                                _roots.heap.poll()
                            value_418 = _roots.keep(local_t2p_l11013_f151bb8c90_416)
                            value_419 = _roots.keep(value_418)
                        value_420 = _Cell(value_419)
                        _roots.operands[-1].append(value_420)
                        with _roots.heap.scope_context:
                            try:
                                value_421 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l11014_822f3e3f23_421 = _roots.bind(_Cell(value_421))
                            finally:
                                _roots.heap.poll()
                            value_423 = _roots.keep(local_t2p_l11014_822f3e3f23_421)
                            value_424 = _roots.keep(value_423)
                        value_425 = _Cell(value_424)
                        _roots.operands[-1].append(value_425)
                        with _roots.heap.scope_context:
                            try:
                                value_426 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Cookies.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11015_925ba8b1d7_426 = _roots.bind(_Cell(value_426))
                            finally:
                                _roots.heap.poll()
                            value_428 = _roots.keep(local_t2p_l11015_925ba8b1d7_426)
                            value_429 = _roots.keep(value_428)
                        value_430 = _Cell(value_429)
                        _roots.operands[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRequest", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11016_08314a8eaf_431 = _roots.bind(_Cell(value_431))
                            finally:
                                _roots.heap.poll()
                            value_433 = _roots.keep(local_t2p_l11016_08314a8eaf_431)
                            value_434 = _roots.keep(value_433)
                        value_435 = _Cell(value_434)
                        _roots.operands[-1].append(value_435)
                        with _roots.heap.scope_context:
                            try:
                                value_436 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11017_874a6bd48f_436 = _roots.bind(_Cell(value_436))
                            finally:
                                _roots.heap.poll()
                            value_438 = _roots.keep(local_t2p_l11017_874a6bd48f_436)
                            value_439 = _roots.keep(value_438)
                        value_440 = _Cell(value_439)
                        _roots.operands[-1].append(value_440)
                        with _roots.heap.scope_context:
                            try:
                                value_441 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onHeadersReceived", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11018_834ac59921_441 = _roots.bind(_Cell(value_441))
                            finally:
                                _roots.heap.poll()
                            value_443 = _roots.keep(local_t2p_l11018_834ac59921_441)
                            value_444 = _roots.keep(value_443)
                        value_445 = _Cell(value_444)
                        _roots.operands[-1].append(value_445)
                        with _roots.heap.scope_context:
                            try:
                                value_446 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onSendHeaders", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11019_df498a28db_446 = _roots.bind(_Cell(value_446))
                            finally:
                                _roots.heap.poll()
                            value_448 = _roots.keep(local_t2p_l11019_df498a28db_446)
                            value_449 = _roots.keep(value_448)
                        value_450 = _Cell(value_449)
                        _roots.operands[-1].append(value_450)
                        with _roots.heap.scope_context:
                            try:
                                value_451 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onBeforeRedirect", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11020_1017808586_451 = _roots.bind(_Cell(value_451))
                            finally:
                                _roots.heap.poll()
                            value_453 = _roots.keep(local_t2p_l11020_1017808586_451)
                            value_454 = _roots.keep(value_453)
                        value_455 = _Cell(value_454)
                        _roots.operands[-1].append(value_455)
                        with _roots.heap.scope_context:
                            try:
                                value_456 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onResponseStarted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11021_18da7ada2a_456 = _roots.bind(_Cell(value_456))
                            finally:
                                _roots.heap.poll()
                            value_458 = _roots.keep(local_t2p_l11021_18da7ada2a_456)
                            value_459 = _roots.keep(value_458)
                        value_460 = _Cell(value_459)
                        _roots.operands[-1].append(value_460)
                        with _roots.heap.scope_context:
                            try:
                                value_461 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onErrorOccurred", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11022_5d6ecfea38_461 = _roots.bind(_Cell(value_461))
                            finally:
                                _roots.heap.poll()
                            value_463 = _roots.keep(local_t2p_l11022_5d6ecfea38_461)
                            value_464 = _roots.keep(value_463)
                        value_465 = _Cell(value_464)
                        _roots.operands[-1].append(value_465)
                        with _roots.heap.scope_context:
                            try:
                                value_466 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.instance", "onCompleted", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11023_f992822062_466 = _roots.bind(_Cell(value_466))
                            finally:
                                _roots.heap.poll()
                            value_468 = _roots.keep(local_t2p_l11023_f992822062_466)
                            value_469 = _roots.keep(value_468)
                        value_470 = _Cell(value_469)
                        _roots.operands[-1].append(value_470)
                        with _roots.heap.scope_context:
                            try:
                                value_471 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11024_579286a1d7_471 = _roots.bind(_Cell(value_471))
                            finally:
                                _roots.heap.poll()
                            value_473 = _roots.keep(local_t2p_l11024_579286a1d7_471)
                            value_474 = _roots.keep(value_473)
                        value_475 = _Cell(value_474)
                        _roots.operands[-1].append(value_475)
                        with _roots.heap.scope_context:
                            try:
                                value_476 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l11025_7c541a90cc_476 = _roots.bind(_Cell(value_476))
                            finally:
                                _roots.heap.poll()
                            value_478 = _roots.keep(local_t2p_l11025_7c541a90cc_476)
                            value_479 = _roots.keep(value_478)
                        value_480 = _Cell(value_479)
                        _roots.operands[-1].append(value_480)
                        with _roots.heap.scope_context:
                            try:
                                value_481 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l11026_8745e875ea_481 = _roots.bind(_Cell(value_481))
                            finally:
                                _roots.heap.poll()
                            value_483 = _roots.keep(local_t2p_l11026_8745e875ea_481)
                            value_484 = _roots.keep(value_483)
                        value_485 = _Cell(value_484)
                        _roots.operands[-1].append(value_485)
                        with _roots.heap.scope_context:
                            try:
                                value_486 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l11027_c7d14b940a_486 = _roots.bind(_Cell(value_486))
                            finally:
                                _roots.heap.poll()
                            value_488 = _roots.keep(local_t2p_l11027_c7d14b940a_486)
                            value_489 = _roots.keep(value_488)
                        value_490 = _Cell(value_489)
                        _roots.operands[-1].append(value_490)
                        with _roots.heap.scope_context:
                            try:
                                value_491 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11028_9ac98024a3_491 = _roots.bind(_Cell(value_491))
                            finally:
                                _roots.heap.poll()
                            value_493 = _roots.keep(local_t2p_l11028_9ac98024a3_491)
                            value_494 = _roots.keep(value_493)
                        value_495 = _Cell(value_494)
                        _roots.operands[-1].append(value_495)
                        with _roots.heap.scope_context:
                            try:
                                value_496 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11029_a9b6e51ea5_496 = _roots.bind(_Cell(value_496))
                            finally:
                                _roots.heap.poll()
                            value_498 = _roots.keep(local_t2p_l11029_a9b6e51ea5_496)
                            value_499 = _roots.keep(value_498)
                        value_500 = _Cell(value_499)
                        _roots.operands[-1].append(value_500)
                        with _roots.heap.scope_context:
                            try:
                                value_501 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__defineSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11030_9fca7bb1ab_501 = _roots.bind(_Cell(value_501))
                            finally:
                                _roots.heap.poll()
                            value_503 = _roots.keep(local_t2p_l11030_9fca7bb1ab_501)
                            value_504 = _roots.keep(value_503)
                        value_505 = _Cell(value_504)
                        _roots.operands[-1].append(value_505)
                        with _roots.heap.scope_context:
                            try:
                                value_506 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "hasOwnProperty", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11031_40f780b354_506 = _roots.bind(_Cell(value_506))
                            finally:
                                _roots.heap.poll()
                            value_508 = _roots.keep(local_t2p_l11031_40f780b354_506)
                            value_509 = _roots.keep(value_508)
                        value_510 = _Cell(value_509)
                        _roots.operands[-1].append(value_510)
                        with _roots.heap.scope_context:
                            try:
                                value_511 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupGetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11032_d72dbcd204_511 = _roots.bind(_Cell(value_511))
                            finally:
                                _roots.heap.poll()
                            value_513 = _roots.keep(local_t2p_l11032_d72dbcd204_511)
                            value_514 = _roots.keep(value_513)
                        value_515 = _Cell(value_514)
                        _roots.operands[-1].append(value_515)
                        with _roots.heap.scope_context:
                            try:
                                value_516 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__lookupSetter__", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11033_ded8274292_516 = _roots.bind(_Cell(value_516))
                            finally:
                                _roots.heap.poll()
                            value_518 = _roots.keep(local_t2p_l11033_ded8274292_516)
                            value_519 = _roots.keep(value_518)
                        value_520 = _Cell(value_519)
                        _roots.operands[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "isPrototypeOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11034_0421611666_521 = _roots.bind(_Cell(value_521))
                            finally:
                                _roots.heap.poll()
                            value_523 = _roots.keep(local_t2p_l11034_0421611666_521)
                            value_524 = _roots.keep(value_523)
                        value_525 = _Cell(value_524)
                        _roots.operands[-1].append(value_525)
                        with _roots.heap.scope_context:
                            try:
                                value_526 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "propertyIsEnumerable", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11035_88de7a28ec_526 = _roots.bind(_Cell(value_526))
                            finally:
                                _roots.heap.poll()
                            value_528 = _roots.keep(local_t2p_l11035_88de7a28ec_526)
                            value_529 = _roots.keep(value_528)
                        value_530 = _Cell(value_529)
                        _roots.operands[-1].append(value_530)
                        with _roots.heap.scope_context:
                            try:
                                value_531 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11036_3a4614711d_531 = _roots.bind(_Cell(value_531))
                            finally:
                                _roots.heap.poll()
                            value_533 = _roots.keep(local_t2p_l11036_3a4614711d_531)
                            value_534 = _roots.keep(value_533)
                        value_535 = _Cell(value_534)
                        _roots.operands[-1].append(value_535)
                        with _roots.heap.scope_context:
                            try:
                                value_536 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "valueOf", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11037_8159bb323f_536 = _roots.bind(_Cell(value_536))
                            finally:
                                _roots.heap.poll()
                            value_538 = _roots.keep(local_t2p_l11037_8159bb323f_536)
                            value_539 = _roots.keep(value_538)
                        value_540 = _Cell(value_539)
                        _roots.operands[-1].append(value_540)
                        with _roots.heap.scope_context:
                            try:
                                value_541 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "__proto__", False, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l11038_0c7829fa62_541 = _roots.bind(_Cell(value_541))
                            finally:
                                _roots.heap.poll()
                            value_543 = _roots.keep(local_t2p_l11038_0c7829fa62_541)
                            value_544 = _roots.keep(value_543)
                        value_545 = _Cell(value_544)
                        _roots.operands[-1].append(value_545)
                        with _roots.heap.scope_context:
                            try:
                                value_546 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("WebRequest.base", "toLocaleString", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11039_9a98a6e633_546 = _roots.bind(_Cell(value_546))
                            finally:
                                _roots.heap.poll()
                            value_548 = _roots.keep(local_t2p_l11039_9a98a6e633_546)
                            value_549 = _roots.keep(value_548)
                        value_550 = _Cell(value_549)
                        _roots.operands[-1].append(value_550)
                        with _roots.heap.scope_context:
                            try:
                                value_551 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAccentColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11040_077d0e86d2_551 = _roots.bind(_Cell(value_551))
                            finally:
                                _roots.heap.poll()
                            value_553 = _roots.keep(local_t2p_l11040_077d0e86d2_551)
                            value_554 = _roots.keep(value_553)
                        value_555 = _Cell(value_554)
                        _roots.operands[-1].append(value_555)
                        with _roots.heap.scope_context:
                            try:
                                value_556 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11041_00b1f4dcf1_556 = _roots.bind(_Cell(value_556))
                            finally:
                                _roots.heap.poll()
                            value_558 = _roots.keep(local_t2p_l11041_00b1f4dcf1_556)
                            value_559 = _roots.keep(value_558)
                        value_560 = _Cell(value_559)
                        _roots.operands[-1].append(value_560)
                        with _roots.heap.scope_context:
                            try:
                                value_561 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getMediaAccessStatus", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11042_2173e317d3_561 = _roots.bind(_Cell(value_561))
                            finally:
                                _roots.heap.poll()
                            value_563 = _roots.keep(local_t2p_l11042_2173e317d3_561)
                            value_564 = _roots.keep(value_563)
                        value_565 = _Cell(value_564)
                        _roots.operands[-1].append(value_565)
                        with _roots.heap.scope_context:
                            try:
                                value_566 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11043_62a38fe542_566 = _roots.bind(_Cell(value_566))
                            finally:
                                _roots.heap.poll()
                            value_568 = _roots.keep(local_t2p_l11043_62a38fe542_566)
                            value_569 = _roots.keep(value_568)
                        value_570 = _Cell(value_569)
                        _roots.operands[-1].append(value_570)
                        with _roots.heap.scope_context:
                            try:
                                value_571 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11044_5ea79c2e49_571 = _roots.bind(_Cell(value_571))
                            finally:
                                _roots.heap.poll()
                            value_573 = _roots.keep(local_t2p_l11044_5ea79c2e49_571)
                            value_574 = _roots.keep(value_573)
                        value_575 = _Cell(value_574)
                        _roots.operands[-1].append(value_575)
                        with _roots.heap.scope_context:
                            try:
                                value_576 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11045_398a1ff2a4_576 = _roots.bind(_Cell(value_576))
                            finally:
                                _roots.heap.poll()
                            value_578 = _roots.keep(local_t2p_l11045_398a1ff2a4_576)
                            value_579 = _roots.keep(value_578)
                        value_580 = _Cell(value_579)
                        _roots.operands[-1].append(value_580)
                        with _roots.heap.scope_context:
                            try:
                                value_581 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11046_ff36e0e75d_581 = _roots.bind(_Cell(value_581))
                            finally:
                                _roots.heap.poll()
                            value_583 = _roots.keep(local_t2p_l11046_ff36e0e75d_581)
                            value_584 = _roots.keep(value_583)
                        value_585 = _Cell(value_584)
                        _roots.operands[-1].append(value_585)
                        with _roots.heap.scope_context:
                            try:
                                value_586 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11047_22ce669dfa_586 = _roots.bind(_Cell(value_586))
                            finally:
                                _roots.heap.poll()
                            value_588 = _roots.keep(local_t2p_l11047_22ce669dfa_586)
                            value_589 = _roots.keep(value_588)
                        value_590 = _Cell(value_589)
                        _roots.operands[-1].append(value_590)
                        with _roots.heap.scope_context:
                            try:
                                value_591 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeLocalNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11048_6cfbc75815_591 = _roots.bind(_Cell(value_591))
                            finally:
                                _roots.heap.poll()
                            value_593 = _roots.keep(local_t2p_l11048_6cfbc75815_591)
                            value_594 = _roots.keep(value_593)
                        value_595 = _Cell(value_594)
                        _roots.operands[-1].append(value_595)
                        with _roots.heap.scope_context:
                            try:
                                value_596 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "postWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11049_ecdd931622_596 = _roots.bind(_Cell(value_596))
                            finally:
                                _roots.heap.poll()
                            value_598 = _roots.keep(local_t2p_l11049_ecdd931622_596)
                            value_599 = _roots.keep(value_598)
                        value_600 = _Cell(value_599)
                        _roots.operands[-1].append(value_600)
                        with _roots.heap.scope_context:
                            try:
                                value_601 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "subscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11050_0208f6a64c_601 = _roots.bind(_Cell(value_601))
                            finally:
                                _roots.heap.poll()
                            value_603 = _roots.keep(local_t2p_l11050_0208f6a64c_601)
                            value_604 = _roots.keep(value_603)
                        value_605 = _Cell(value_604)
                        _roots.operands[-1].append(value_605)
                        with _roots.heap.scope_context:
                            try:
                                value_606 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "unsubscribeWorkspaceNotification", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11051_20fda4b4b6_606 = _roots.bind(_Cell(value_606))
                            finally:
                                _roots.heap.poll()
                            value_608 = _roots.keep(local_t2p_l11051_20fda4b4b6_606)
                            value_609 = _roots.keep(value_608)
                        value_610 = _Cell(value_609)
                        _roots.operands[-1].append(value_610)
                        with _roots.heap.scope_context:
                            try:
                                value_611 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "registerDefaults", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11052_84227bc009_611 = _roots.bind(_Cell(value_611))
                            finally:
                                _roots.heap.poll()
                            value_613 = _roots.keep(local_t2p_l11052_84227bc009_611)
                            value_614 = _roots.keep(value_613)
                        value_615 = _Cell(value_614)
                        _roots.operands[-1].append(value_615)
                        with _roots.heap.scope_context:
                            try:
                                value_616 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11053_c863253c3e_616 = _roots.bind(_Cell(value_616))
                            finally:
                                _roots.heap.poll()
                            value_618 = _roots.keep(local_t2p_l11053_c863253c3e_616)
                            value_619 = _roots.keep(value_618)
                        value_620 = _Cell(value_619)
                        _roots.operands[-1].append(value_620)
                        with _roots.heap.scope_context:
                            try:
                                value_621 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "setUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11054_cbeb9b5e04_621 = _roots.bind(_Cell(value_621))
                            finally:
                                _roots.heap.poll()
                            value_623 = _roots.keep(local_t2p_l11054_cbeb9b5e04_621)
                            value_624 = _roots.keep(value_623)
                        value_625 = _Cell(value_624)
                        _roots.operands[-1].append(value_625)
                        with _roots.heap.scope_context:
                            try:
                                value_626 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "removeUserDefault", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11055_028d6148da_626 = _roots.bind(_Cell(value_626))
                            finally:
                                _roots.heap.poll()
                            value_628 = _roots.keep(local_t2p_l11055_028d6148da_626)
                            value_629 = _roots.keep(value_628)
                        value_630 = _Cell(value_629)
                        _roots.operands[-1].append(value_630)
                        with _roots.heap.scope_context:
                            try:
                                value_631 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isSwipeTrackingFromScrollEventsEnabled", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11056_5d887167d1_631 = _roots.bind(_Cell(value_631))
                            finally:
                                _roots.heap.poll()
                            value_633 = _roots.keep(local_t2p_l11056_5d887167d1_631)
                            value_634 = _roots.keep(value_633)
                        value_635 = _Cell(value_634)
                        _roots.operands[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getEffectiveAppearance", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11057_09b916db5f_636 = _roots.bind(_Cell(value_636))
                            finally:
                                _roots.heap.poll()
                            value_638 = _roots.keep(local_t2p_l11057_09b916db5f_636)
                            value_639 = _roots.keep(value_638)
                        value_640 = _Cell(value_639)
                        _roots.operands[-1].append(value_640)
                        with _roots.heap.scope_context:
                            try:
                                value_641 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getSystemColor", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11058_d4c39e5c37_641 = _roots.bind(_Cell(value_641))
                            finally:
                                _roots.heap.poll()
                            value_643 = _roots.keep(local_t2p_l11058_d4c39e5c37_641)
                            value_644 = _roots.keep(value_643)
                        value_645 = _Cell(value_644)
                        _roots.operands[-1].append(value_645)
                        with _roots.heap.scope_context:
                            try:
                                value_646 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "canPromptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11059_4a60037f81_646 = _roots.bind(_Cell(value_646))
                            finally:
                                _roots.heap.poll()
                            value_648 = _roots.keep(local_t2p_l11059_4a60037f81_646)
                            value_649 = _roots.keep(value_648)
                        value_650 = _Cell(value_649)
                        _roots.operands[-1].append(value_650)
                        with _roots.heap.scope_context:
                            try:
                                value_651 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "promptTouchID", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11060_3f68ebe36b_651 = _roots.bind(_Cell(value_651))
                            finally:
                                _roots.heap.poll()
                            value_653 = _roots.keep(local_t2p_l11060_3f68ebe36b_651)
                            value_654 = _roots.keep(value_653)
                        value_655 = _Cell(value_654)
                        _roots.operands[-1].append(value_655)
                        with _roots.heap.scope_context:
                            try:
                                value_656 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "isTrustedAccessibilityClient", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11061_425866545a_656 = _roots.bind(_Cell(value_656))
                            finally:
                                _roots.heap.poll()
                            value_658 = _roots.keep(local_t2p_l11061_425866545a_656)
                            value_659 = _roots.keep(value_658)
                        value_660 = _Cell(value_659)
                        _roots.operands[-1].append(value_660)
                        with _roots.heap.scope_context:
                            try:
                                value_661 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "askForMediaAccess", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11062_89edec6d10_661 = _roots.bind(_Cell(value_661))
                            finally:
                                _roots.heap.poll()
                            value_663 = _roots.keep(local_t2p_l11062_89edec6d10_661)
                            value_664 = _roots.keep(value_663)
                        value_665 = _Cell(value_664)
                        _roots.operands[-1].append(value_665)
                        with _roots.heap.scope_context:
                            try:
                                value_666 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "accessibilityDisplayShouldReduceTransparency", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l11063_326150638f_666 = _roots.bind(_Cell(value_666))
                            finally:
                                _roots.heap.poll()
                            value_668 = _roots.keep(local_t2p_l11063_326150638f_666)
                            value_669 = _roots.keep(value_668)
                        value_670 = _Cell(value_669)
                        _roots.operands[-1].append(value_670)
                        with _roots.heap.scope_context:
                            try:
                                value_671 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "getAnimationSettings", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11064_6646e46f9e_671 = _roots.bind(_Cell(value_671))
                            finally:
                                _roots.heap.poll()
                            value_673 = _roots.keep(local_t2p_l11064_6646e46f9e_671)
                            value_674 = _roots.keep(value_673)
                        value_675 = _Cell(value_674)
                        _roots.operands[-1].append(value_675)
                        with _roots.heap.scope_context:
                            try:
                                value_676 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.instance", "effectiveAppearance", False, False, False, True, "undefined", True, False, 0.0)
                                local_t2p_l11065_89f26c18f4_676 = _roots.bind(_Cell(value_676))
                            finally:
                                _roots.heap.poll()
                            value_678 = _roots.keep(local_t2p_l11065_89f26c18f4_676)
                            value_679 = _roots.keep(value_678)
                        value_680 = _Cell(value_679)
                        _roots.operands[-1].append(value_680)
                        with _roots.heap.scope_context:
                            try:
                                value_681 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.prototype", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11066_ff1f4a8558_681 = _roots.bind(_Cell(value_681))
                            finally:
                                _roots.heap.poll()
                            value_683 = _roots.keep(local_t2p_l11066_ff1f4a8558_681)
                            value_684 = _roots.keep(value_683)
                        value_685 = _Cell(value_684)
                        _roots.operands[-1].append(value_685)
                        with _roots.heap.scope_context:
                            try:
                                value_686 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "length", False, True, False, False, "number", False, False, 0.0)
                                local_t2p_l11067_ba6f5f5833_686 = _roots.bind(_Cell(value_686))
                            finally:
                                _roots.heap.poll()
                            value_688 = _roots.keep(local_t2p_l11067_ba6f5f5833_686)
                            value_689 = _roots.keep(value_688)
                        value_690 = _Cell(value_689)
                        _roots.operands[-1].append(value_690)
                        with _roots.heap.scope_context:
                            try:
                                value_691 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "name", False, True, False, False, "string", False, False, 0.0)
                                local_t2p_l11068_371db033a8_691 = _roots.bind(_Cell(value_691))
                            finally:
                                _roots.heap.poll()
                            value_693 = _roots.keep(local_t2p_l11068_371db033a8_691)
                            value_694 = _roots.keep(value_693)
                        value_695 = _Cell(value_694)
                        _roots.operands[-1].append(value_695)
                        with _roots.heap.scope_context:
                            try:
                                value_696 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.constructor", "prototype", False, False, True, False, "object", False, False, 0.0)
                                local_t2p_l11069_fc30b7dafd_696 = _roots.bind(_Cell(value_696))
                            finally:
                                _roots.heap.poll()
                            value_698 = _roots.keep(local_t2p_l11069_fc30b7dafd_696)
                            value_699 = _roots.keep(value_698)
                        value_700 = _Cell(value_699)
                        _roots.operands[-1].append(value_700)
                        with _roots.heap.scope_context:
                            try:
                                value_701 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("SystemPreferences.base", "constructor", False, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11070_e4c55c4495_701 = _roots.bind(_Cell(value_701))
                            finally:
                                _roots.heap.poll()
                            value_703 = _roots.keep(local_t2p_l11070_e4c55c4495_701)
                            value_704 = _roots.keep(value_703)
                        value_705 = _Cell(value_704)
                        _roots.operands[-1].append(value_705)
                        with _roots.heap.scope_context:
                            try:
                                value_706 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "resolve", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11071_beaf8e31ed_706 = _roots.bind(_Cell(value_706))
                            finally:
                                _roots.heap.poll()
                            value_708 = _roots.keep(local_t2p_l11071_beaf8e31ed_706)
                            value_709 = _roots.keep(value_708)
                        value_710 = _Cell(value_709)
                        _roots.operands[-1].append(value_710)
                        with _roots.heap.scope_context:
                            try:
                                value_711 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "extname", True, True, True, False, "function", False, False, 0.0)
                                local_t2p_l11072_3d6a0ffabd_711 = _roots.bind(_Cell(value_711))
                            finally:
                                _roots.heap.poll()
                            value_713 = _roots.keep(local_t2p_l11072_3d6a0ffabd_711)
                            value_714 = _roots.keep(value_713)
                        value_715 = _Cell(value_714)
                        _roots.operands[-1].append(value_715)
                        with _roots.heap.scope_context:
                            try:
                                value_716 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("Path.posix", "sep", True, True, True, False, "string", False, False, 0.0)
                                local_t2p_l11073_7d5abc73b6_716 = _roots.bind(_Cell(value_716))
                            finally:
                                _roots.heap.poll()
                            value_718 = _roots.keep(local_t2p_l11073_7d5abc73b6_716)
                            value_719 = _roots.keep(value_718)
                        value_720 = _Cell(value_719)
                        _roots.operands[-1].append(value_720)
                        with _roots.heap.scope_context:
                            try:
                                value_721 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "href", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l11074_c877d21469_721 = _roots.bind(_Cell(value_721))
                            finally:
                                _roots.heap.poll()
                            value_723 = _roots.keep(local_t2p_l11074_c877d21469_721)
                            value_724 = _roots.keep(value_723)
                        value_725 = _Cell(value_724)
                        _roots.operands[-1].append(value_725)
                        with _roots.heap.scope_context:
                            try:
                                value_726 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "origin", True, True, False, True, "undefined", True, False, 0.0)
                                local_t2p_l11075_b67901f9f4_726 = _roots.bind(_Cell(value_726))
                            finally:
                                _roots.heap.poll()
                            value_728 = _roots.keep(local_t2p_l11075_b67901f9f4_726)
                            value_729 = _roots.keep(value_728)
                        value_730 = _Cell(value_729)
                        _roots.operands[-1].append(value_730)
                        with _roots.heap.scope_context:
                            try:
                                value_731 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "protocol", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l11076_66ad71453d_731 = _roots.bind(_Cell(value_731))
                            finally:
                                _roots.heap.poll()
                            value_733 = _roots.keep(local_t2p_l11076_66ad71453d_731)
                            value_734 = _roots.keep(value_733)
                        value_735 = _Cell(value_734)
                        _roots.operands[-1].append(value_735)
                        with _roots.heap.scope_context:
                            try:
                                value_736 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "host", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l11077_08be87e8da_736 = _roots.bind(_Cell(value_736))
                            finally:
                                _roots.heap.poll()
                            value_738 = _roots.keep(local_t2p_l11077_08be87e8da_736)
                            value_739 = _roots.keep(value_738)
                        value_740 = _Cell(value_739)
                        _roots.operands[-1].append(value_740)
                        with _roots.heap.scope_context:
                            try:
                                value_741 = Type_t2p_rt_electron_session_metadata_ts_JsSe_a45dd7c727("URL.views", "hostname", True, True, False, True, "undefined", True, True, 0.0)
                                local_t2p_l11078_fe0d90b79a_741 = _roots.bind(_Cell(value_741))
                            finally:
                                _roots.heap.poll()
                            value_743 = _roots.keep(local_t2p_l11078_fe0d90b79a_741)
                            value_744 = _roots.keep(value_743)
                        value_745 = _Cell(value_744)
                        _roots.operands[-1].append(value_745)
                        value_746 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_220, value_225, value_230, value_235, value_240, value_245, value_250, value_255, value_260, value_265, value_270, value_275, value_280, value_285, value_290, value_295, value_300, value_305, value_310, value_315, value_320, value_325, value_330, value_335, value_340, value_345, value_350, value_355, value_360, value_365, value_370, value_375, value_380, value_385, value_390, value_395, value_400, value_405, value_410, value_415, value_420, value_425, value_430, value_435, value_440, value_445, value_450, value_455, value_460, value_465, value_470, value_475, value_480, value_485, value_490, value_495, value_500, value_505, value_510, value_515, value_520, value_525, value_530, value_535, value_540, value_545, value_550, value_555, value_560, value_565, value_570, value_575, value_580, value_585, value_590, value_595, value_600, value_605, value_610, value_615, value_620, value_625, value_630, value_635, value_640, value_645, value_650, value_655, value_660, value_665, value_670, value_675, value_680, value_685, value_690, value_695, value_700, value_705, value_710, value_715, value_720, value_725, value_730, value_735, value_740, value_745], 149))
                        local_t2p_l11079_085adc1639_746 = _roots.bind(_Cell(value_746))
                    value_748 = _roots.keep(local_t2p_l11079_085adc1639_746)
                    value_749 = _roots.keep(value_748)
                _roots.operands[0].append(value_749)
                return value_749
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_metadata_ts_t2p__d504c7898f(state) -> None:
    "Generated function: fn_t2p_rt_electron_session_metadata_ts_t2p__d504c7898f"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
