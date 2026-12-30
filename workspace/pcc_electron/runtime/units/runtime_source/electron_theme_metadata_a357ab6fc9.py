# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76 = False
def fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76(state):
    "Generated function: fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76"
    global _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76, unit_c1a906dfc78e
    if not _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76:
        from pcc_electron.runtime.units.runtime_source import electron_image_tray_metadata_642981e457 as unit_c1a906dfc78e
        _linked_fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76 = True
    try:
        value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme", 9.0, "NativeTheme", 0.0, "function NativeTheme() { [native code] }", True)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event", 13.0, "Event", 0.0, "function Event() { [native code] }", True)
        local_t2p_l1_135d58562b_6 = _Cell(value_6)
        value_8 = local_t2p_l1_135d58562b_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseDarkColors.get", 0.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l2_2f5406a576_11 = _Cell(value_11)
        value_13 = local_t2p_l2_2f5406a576_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.themeSource.get", 1.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l3_4724bf89c3_16 = _Cell(value_16)
        value_18 = local_t2p_l3_4724bf89c3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.themeSource.set", 2.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l4_683efe3e44_21 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseHighContrastColors.get", 3.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l5_b0cb50bf84_26 = _Cell(value_26)
        value_28 = local_t2p_l5_b0cb50bf84_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseDarkColorsForSystemIntegratedUI.get", 4.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l6_67104717c4_31 = _Cell(value_31)
        value_33 = local_t2p_l6_67104717c4_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldUseInvertedColorScheme.get", 5.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l7_cf2c831fd4_36 = _Cell(value_36)
        value_38 = local_t2p_l7_cf2c831fd4_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.inForcedColorsMode.get", 6.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l8_73d7c64049_41 = _Cell(value_41)
        value_43 = local_t2p_l8_73d7c64049_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.prefersReducedTransparency.get", 7.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l9_48b1474cb7_46 = _Cell(value_46)
        value_48 = local_t2p_l9_48b1474cb7_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.instance.shouldDifferentiateWithoutColor.get", 8.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l10_bfb1783f2d_51 = _Cell(value_51)
        value_53 = local_t2p_l10_bfb1783f2d_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("NativeTheme.prototype.constructor", 9.0, "NativeTheme", 0.0, "function NativeTheme() { [native code] }", True)
        local_t2p_l11_3de17e38ad_56 = _Cell(value_56)
        value_58 = local_t2p_l11_3de17e38ad_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.preventDefault", 11.0, "preventDefault", 0.0, "function preventDefault() { [native code] }", False)
        local_t2p_l12_ce5cecb714_61 = _Cell(value_61)
        value_63 = local_t2p_l12_ce5cecb714_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.defaultPrevented.get", 12.0, "", 0.0, "function () { [native code] }", False)
        local_t2p_l13_7c5e0b83ce_66 = _Cell(value_66)
        value_68 = local_t2p_l13_7c5e0b83ce_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_d363e8a7cc("Event.prototype.constructor", 13.0, "Event", 0.0, "function Event() { [native code] }", True)
        local_t2p_l14_1e0578a88a_71 = _Cell(value_71)
        value_73 = local_t2p_l14_1e0578a88a_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75], 15)
        local_t2p_l15_c11a0aeb31_76 = _Cell(value_76)
        value_78 = local_t2p_l15_c11a0aeb31_76
        value_79 = value_78
        return value_79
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
    try:
        value_1 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseDarkColors", True, True, False, True)
        local_t2p_l16_0ee134e0ea_1 = _Cell(value_1)
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = value_3
        value_5 = _Cell(value_4)
        value_6 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "themeSource", True, True, False, True)
        local_t2p_l17_abcbcd630c_6 = _Cell(value_6)
        value_8 = local_t2p_l17_abcbcd630c_6
        value_9 = value_8
        value_10 = _Cell(value_9)
        value_11 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseHighContrastColors", True, True, False, True)
        local_t2p_l18_8601e4b9fd_11 = _Cell(value_11)
        value_13 = local_t2p_l18_8601e4b9fd_11
        value_14 = value_13
        value_15 = _Cell(value_14)
        value_16 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseDarkColorsForSystemIntegratedUI", True, True, False, True)
        local_t2p_l19_4c1a73dcb3_16 = _Cell(value_16)
        value_18 = local_t2p_l19_4c1a73dcb3_16
        value_19 = value_18
        value_20 = _Cell(value_19)
        value_21 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldUseInvertedColorScheme", True, True, False, True)
        local_t2p_l20_414de710bd_21 = _Cell(value_21)
        value_23 = local_t2p_l20_414de710bd_21
        value_24 = value_23
        value_25 = _Cell(value_24)
        value_26 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "inForcedColorsMode", True, True, False, True)
        local_t2p_l21_5df930dc86_26 = _Cell(value_26)
        value_28 = local_t2p_l21_5df930dc86_26
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "prefersReducedTransparency", True, True, False, True)
        local_t2p_l22_ac72df1520_31 = _Cell(value_31)
        value_33 = local_t2p_l22_ac72df1520_31
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.instance", "shouldDifferentiateWithoutColor", True, True, False, True)
        local_t2p_l23_70c7383ef8_36 = _Cell(value_36)
        value_38 = local_t2p_l23_70c7383ef8_36
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme.prototype", "constructor", False, True, True, False)
        local_t2p_l24_80c640f929_41 = _Cell(value_41)
        value_43 = local_t2p_l24_80c640f929_41
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "length", False, True, False, False)
        local_t2p_l25_e68f9c066f_46 = _Cell(value_46)
        value_48 = local_t2p_l25_e68f9c066f_46
        value_49 = value_48
        value_50 = _Cell(value_49)
        value_51 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "name", False, True, False, False)
        local_t2p_l26_3953cfda15_51 = _Cell(value_51)
        value_53 = local_t2p_l26_3953cfda15_51
        value_54 = value_53
        value_55 = _Cell(value_54)
        value_56 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("NativeTheme", "prototype", False, False, True, False)
        local_t2p_l27_bbe1d21ecf_56 = _Cell(value_56)
        value_58 = local_t2p_l27_bbe1d21ecf_56
        value_59 = value_58
        value_60 = _Cell(value_59)
        value_61 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "preventDefault", True, True, True, False)
        local_t2p_l28_fa5f01525c_61 = _Cell(value_61)
        value_63 = local_t2p_l28_fa5f01525c_61
        value_64 = value_63
        value_65 = _Cell(value_64)
        value_66 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "defaultPrevented", True, True, False, True)
        local_t2p_l29_4c5d1997b2_66 = _Cell(value_66)
        value_68 = local_t2p_l29_4c5d1997b2_66
        value_69 = value_68
        value_70 = _Cell(value_69)
        value_71 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event.prototype", "constructor", False, True, True, False)
        local_t2p_l30_f4b3324412_71 = _Cell(value_71)
        value_73 = local_t2p_l30_f4b3324412_71
        value_74 = value_73
        value_75 = _Cell(value_74)
        value_76 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "length", False, True, False, False)
        local_t2p_l31_c45a39a612_76 = _Cell(value_76)
        value_78 = local_t2p_l31_c45a39a612_76
        value_79 = value_78
        value_80 = _Cell(value_79)
        value_81 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "name", False, True, False, False)
        local_t2p_l32_adacdc6612_81 = _Cell(value_81)
        value_83 = local_t2p_l32_adacdc6612_81
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = unit_c1a906dfc78e.Type_t2p_rt_electron_image_tray_metadata_ts_J_13d334743e("Event", "prototype", False, False, True, False)
        local_t2p_l33_2273933e52_86 = _Cell(value_86)
        value_88 = local_t2p_l33_2273933e52_86
        value_89 = value_88
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90], 18)
        local_t2p_l34_ff37ecc8ca_91 = _Cell(value_91)
        value_93 = local_t2p_l34_ff37ecc8ca_91
        value_94 = value_93
        return value_94
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_theme_metadata_ts_t2p_in_35c6210714(state) -> None:
    "Generated function: fn_t2p_rt_electron_theme_metadata_ts_t2p_in_35c6210714"
    try:
        return None
    except _Return as returned:
        return returned.value
