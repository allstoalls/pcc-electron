# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76 = False
def fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76(state):
    "Generated function: fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76"
    global _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme", 9.0, "NativeTheme", 0.0, "function NativeTheme() { [native code] }", True)
                                local_t2p_l11304_88147ba5c6_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l11304_88147ba5c6_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event", 13.0, "Event", 0.0, "function Event() { [native code] }", True)
                                local_t2p_l11305_d03a82decb_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l11305_d03a82decb_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseDarkColors.get", 0.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11306_8da1a87006_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l11306_8da1a87006_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.themeSource.get", 1.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11307_9ce63b09f3_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l11307_9ce63b09f3_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.themeSource.set", 2.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11308_b109941e73_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l11308_b109941e73_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseHighContrastColors.get", 3.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11309_89c8c0fd1a_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l11309_89c8c0fd1a_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseDarkColorsForSystemIntegratedUI.get", 4.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11310_725e2fb508_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l11310_725e2fb508_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseInvertedColorScheme.get", 5.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11311_9ec9d80c22_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l11311_9ec9d80c22_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.inForcedColorsMode.get", 6.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11312_eb90a593f4_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l11312_eb90a593f4_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.prefersReducedTransparency.get", 7.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11313_ce6068e283_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l11313_ce6068e283_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldDifferentiateWithoutColor.get", 8.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11314_cedbb420e7_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l11314_cedbb420e7_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.prototype.constructor", 9.0, "NativeTheme", 0.0, "function NativeTheme() { [native code] }", True)
                                local_t2p_l11315_066aab5477_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l11315_066aab5477_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.preventDefault", 11.0, "preventDefault", 0.0, "function preventDefault() { [native code] }", False)
                                local_t2p_l11316_9578548e29_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l11316_9578548e29_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.defaultPrevented.get", 12.0, "", 0.0, "function () { [native code] }", False)
                                local_t2p_l11317_8541ef4d02_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l11317_8541ef4d02_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.constructor", 13.0, "Event", 0.0, "function Event() { [native code] }", True)
                                local_t2p_l11318_9d4346d346_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l11318_9d4346d346_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75], 15))
                        local_t2p_l11319_acbee200dc_76 = _roots.bind(_Cell(value_76))
                    value_78 = _roots.keep(local_t2p_l11319_acbee200dc_76)
                    value_79 = _roots.keep(value_78)
                _roots.operands[0].append(value_79)
                return value_79
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645 = False
def fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state):
    "Generated function: fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645"
    global _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseDarkColors", True, True, False, True)
                                local_t2p_l11320_929f505522_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l11320_929f505522_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "themeSource", True, True, False, True)
                                local_t2p_l11321_e12287784f_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l11321_e12287784f_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseHighContrastColors", True, True, False, True)
                                local_t2p_l11322_929a5137fd_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l11322_929a5137fd_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseDarkColorsForSystemIntegratedUI", True, True, False, True)
                                local_t2p_l11323_7f4c56ee9c_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l11323_7f4c56ee9c_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseInvertedColorScheme", True, True, False, True)
                                local_t2p_l11324_98f00ed97b_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l11324_98f00ed97b_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "inForcedColorsMode", True, True, False, True)
                                local_t2p_l11325_c1b058f4ee_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l11325_c1b058f4ee_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "prefersReducedTransparency", True, True, False, True)
                                local_t2p_l11326_04aaf9d4d5_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l11326_04aaf9d4d5_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldDifferentiateWithoutColor", True, True, False, True)
                                local_t2p_l11327_e8c94d0087_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l11327_e8c94d0087_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.prototype", "constructor", False, True, True, False)
                                local_t2p_l11328_cd9c1ab8b8_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l11328_cd9c1ab8b8_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "length", False, True, False, False)
                                local_t2p_l11329_20137b883d_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l11329_20137b883d_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "name", False, True, False, False)
                                local_t2p_l11330_79057dd0fe_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l11330_79057dd0fe_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "prototype", False, False, True, False)
                                local_t2p_l11331_c4ad04e863_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l11331_c4ad04e863_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "preventDefault", True, True, True, False)
                                local_t2p_l11332_231cf0f3aa_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l11332_231cf0f3aa_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "defaultPrevented", True, True, False, True)
                                local_t2p_l11333_63ff2af8cc_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l11333_63ff2af8cc_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "constructor", False, True, True, False)
                                local_t2p_l11334_ede97ffa45_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l11334_ede97ffa45_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "length", False, True, False, False)
                                local_t2p_l11335_4d9dda1b57_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l11335_4d9dda1b57_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "name", False, True, False, False)
                                local_t2p_l11336_f0b9a0452d_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l11336_f0b9a0452d_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "prototype", False, False, True, False)
                                local_t2p_l11337_fa600f240c_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l11337_fa600f240c_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90], 18))
                        local_t2p_l11338_84ec8cebe6_91 = _roots.bind(_Cell(value_91))
                    value_93 = _roots.keep(local_t2p_l11338_84ec8cebe6_91)
                    value_94 = _roots.keep(value_93)
                _roots.operands[0].append(value_94)
                return value_94
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_theme_metadata_ts_t2p_in_35c6210714(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_metadata_ts_t2p_in_35c6210714"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
