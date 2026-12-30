# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, local_t2p_l125_dfc203f750_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675"
    if not _by_value:
        local_t2p_l125_dfc203f750_0 = local_t2p_l125_dfc203f750_0._value if not local_t2p_l125_dfc203f750_0._state else local_t2p_l125_dfc203f750_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675, unit_014c0c98be34, unit_0b1c3bff8510, unit_232313f05355, unit_2d0000460530, unit_35b2ab2ca7b5, unit_42844f8c6129, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_63d147cc25ef, unit_6d494b0c8e2e, unit_73e301235121, unit_7b3fe7ddb961, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b1f6539e7382, unit_bc6881a8b4aa, unit_be57b8cdc201, unit_be9386bb7eab, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source import json_201babb57d as unit_be57b8cdc201
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c import types as unit_be9386bb7eab
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675 = True
    try:
        value_2 = local_t2p_l125_dfc203f750_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4, True)
        local_t2p_l126_a538c967b7_5 = value_5
        value_7 = _WeakMap(state._heap)
        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_10 = local_t2p_l126_a538c967b7_5
        value_11 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state)
        value_14 = _Vector([], 0)
        local_t2p_l127_ca7e0756c7_14 = _Cell(value_14)
        value_16 = local_t2p_l127_ca7e0756c7_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_13, value_17, True)
        value_19 = _Vector([], 0)
        local_t2p_l128_3a025aedb1_19 = _Cell(value_19)
        value_21 = local_t2p_l128_3a025aedb1_19
        value_22 = value_21
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_24 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuIntr_af51aae6ba(state)
        value_25 = unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsElectronMenu_1_fa5054da7c(value_7, value_8, value_9, value_10, value_11, value_12, 0.0, 0.0, value_18, value_22, value_23, value_24, True)
        local_t2p_l129_56603719a4_25 = _Cell(value_25)
        value_27 = local_t2p_l129_56603719a4_25
        value_28 = value_27
        local_t2p_l130_57da4bd172_28 = value_28
        value_30 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuR_acefdf0e12(state)
        local_t2p_l131_8161343142_30 = value_30
        local_t2p_l132_5f21fb8a24_31 = 0.0
        while True:
            value_33 = local_t2p_l132_5f21fb8a24_31
            value_34 = local_t2p_l131_8161343142_30
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = len(value_35.cells)
            value_37 = int(value_36) & ((1 << 64) - 1)
            value_38 = float(value_37)
            value_39 = value_33 < value_38
            value_40 = value_39
            if not value_40:
                break
            try:
                value_41 = local_t2p_l131_8161343142_30
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = local_t2p_l132_5f21fb8a24_31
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
                value_46 = value_42.cells[value_45]
                value_46 = value_46._value if not value_46._state else value_46.get()
                local_t2p_l133_93c8fd8dd5_46 = value_46
                value_48 = local_t2p_l133_93c8fd8dd5_46
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                local_t2p_l134_a802cd0be7_50 = value_50
                value_52 = local_t2p_l133_93c8fd8dd5_46
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[7].get() if value_53._addressed & (1 << 7) else value_53._fields[7])
                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_56 = unit_be57b8cdc201.fn_t2p_rt_json_ts_jsJsonParse_9652____1bfae489cf(state, value_54, value_55, True)
                local_t2p_l135_096085a258_56 = value_56
                value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l136_ae846fa7aa_58 = value_58
                value_60 = local_t2p_l130_57da4bd172_28
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[9].get() if value_61._addressed & (1 << 9) else value_61._fields[9])
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l133_93c8fd8dd5_46
                value_65 = local_t2p_l135_096085a258_56
                value_66 = unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsMenuRoleValue__a2d5ca752c(value_64, value_65)
                local_t2p_l137_81d478ef98_66 = _Cell(value_66)
                value_68 = local_t2p_l137_81d478ef98_66
                value_69 = value_68
                value_70 = value_63.capacity
                try:
                    value_63.cells.append(_Cell(value_69))
                    value_71 = len(value_63.cells)
                    value_63.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                    if value_63.capacity != value_70:
                        value_63.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_72 = local_t2p_l130_57da4bd172_28
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[10].get() if value_73._addressed & (1 << 10) else value_73._fields[10])
                value_75 = local_t2p_l134_a802cd0be7_50
                value_76 = local_t2p_l136_ae846fa7aa_58
                value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_74, value_75, value_76, True)
                value_78 = local_t2p_l134_a802cd0be7_50
                value_79 = value_78 == "appmenu"
                value_80 = value_79
                if not value_79:
                    value_81 = local_t2p_l134_a802cd0be7_50
                    value_82 = value_81 == "about"
                    value_80 = value_82
                value_83 = value_80
                if not value_80:
                    value_84 = local_t2p_l134_a802cd0be7_50
                    value_85 = value_84 == "hide"
                    value_83 = value_85
                value_86 = value_83
                if not value_83:
                    value_87 = local_t2p_l134_a802cd0be7_50
                    value_88 = value_87 == "quit"
                    value_86 = value_88
                if value_86:
                    value_89 = local_t2p_l136_ae846fa7aa_58
                    value_90 = _Cell("get")
                    value_91 = _Cell("enumerable")
                    value_92 = _Cell("configurable")
                    value_93 = _Vector([value_90, value_91, value_92], 3)
                    local_t2p_l138_ca7e7b6362_93 = _Cell(value_93)
                    value_95 = local_t2p_l138_ca7e7b6362_93
                    value_96 = value_95
                    value_97 = local_t2p_l134_a802cd0be7_50
                    value_98 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_roleLabelText_49_1a94c21975(state, value_97, True)
                    value_99 = local_t2p_l130_57da4bd172_28
                    value_100 = _Cell(value_99)
                    value_101 = local_t2p_l134_a802cd0be7_50
                    value_102 = _Cell(value_101)
                    def value_103(capture0, capture1):
                        def invoke(argument2, argument3):
                            return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_104 = capture0._value if not capture0._state else capture0.get()
                            value_105 = _Cell(value_104)
                            value_106 = capture1._value if not capture1._state else capture1.get()
                            value_107 = _Cell(value_106)
                            return value_103(value_105, value_107)
                        return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376), (state, capture0, capture1,))
                    value_108 = value_103(value_100, value_102)
                    value_109 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "get label", 0.0, value_98, value_108, True)
                    value_110 = _Cell(value_109)
                    value_111 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                    value_112 = _Cell(value_111)
                    value_113 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                    value_114 = _Cell(value_113)
                    value_115 = _Vector([value_110, value_112, value_114], 3)
                    local_t2p_l139_5521bc3a57_115 = _Cell(value_115)
                    value_117 = local_t2p_l139_5521bc3a57_115
                    value_118 = value_117
                    value_119 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_96, value_118, True)
                    value_120 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_89, "label", value_119, True)
                else:
                    value_121 = local_t2p_l136_ae846fa7aa_58
                    value_122 = local_t2p_l133_93c8fd8dd5_46
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122._value if not value_122._state else value_122.get()
                    value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                    value_125 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_124, True)
                    value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, "label", value_125, True)
                value_127 = local_t2p_l133_93c8fd8dd5_46
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127._value if not value_127._state else value_127.get()
                value_129 = (value_128._fields[3].get() if value_128._addressed & (1 << 3) else value_128._fields[3])
                if value_129:
                    value_130 = local_t2p_l136_ae846fa7aa_58
                    value_131 = local_t2p_l133_93c8fd8dd5_46
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131._value if not value_131._state else value_131.get()
                    value_133 = (value_132._fields[4].get() if value_132._addressed & (1 << 4) else value_132._fields[4])
                    value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_133, True)
                    value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_130, "accelerator", value_134, True)
                else:
                    pass
                value_136 = local_t2p_l133_93c8fd8dd5_46
                if value_136 is None:
                    raise PortableFault(1, None)
                value_137 = value_136._value if not value_136._state else value_136.get()
                value_138 = (value_137._fields[5].get() if value_137._addressed & (1 << 5) else value_137._fields[5])
                value_139 = not (value_138)
                if value_139:
                    value_140 = local_t2p_l136_ae846fa7aa_58
                    value_141 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                    value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_140, "registerAccelerator", value_141, True)
                else:
                    pass
                value_143 = local_t2p_l135_096085a258_56
                value_144 = value_143.tag
                value_145 = value_144 != 1
                if value_145:
                    value_146 = local_t2p_l136_ae846fa7aa_58
                    value_147 = local_t2p_l135_096085a258_56
                    value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, "submenu", value_147, True)
                else:
                    pass
                value_149 = local_t2p_l134_a802cd0be7_50
                value_150 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_149, True)
                value_151 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_150, True)
                if value_151:
                    value_152 = local_t2p_l136_ae846fa7aa_58
                    value_153 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                    value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_152, "nonNativeMacOSRole", value_153, True)
                else:
                    pass
                value_155 = local_t2p_l133_93c8fd8dd5_46
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155._value if not value_155._state else value_155.get()
                value_157 = (value_156._fields[6].get() if value_156._addressed & (1 << 6) else value_156._fields[6])
                if value_157:
                    value_158 = local_t2p_l136_ae846fa7aa_58
                    value_159 = _Cell("get")
                    value_160 = _Cell("enumerable")
                    value_161 = _Cell("configurable")
                    value_162 = _Vector([value_159, value_160, value_161], 3)
                    local_t2p_l140_e536a2cffc_162 = _Cell(value_162)
                    value_164 = local_t2p_l140_e536a2cffc_162
                    value_165 = value_164
                    value_166 = local_t2p_l130_57da4bd172_28
                    value_167 = _Cell(value_166)
                    value_168 = local_t2p_l134_a802cd0be7_50
                    value_169 = _Cell(value_168)
                    def value_170(capture0, capture1):
                        def invoke(argument2, argument3):
                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_171 = capture0._value if not capture0._state else capture0.get()
                            value_172 = _Cell(value_171)
                            value_173 = capture1._value if not capture1._state else capture1.get()
                            value_174 = _Cell(value_173)
                            return value_170(value_172, value_174)
                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6), (state, capture0, capture1,))
                    value_175 = value_170(value_167, value_169)
                    value_176 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "get checked", 0.0, "get checked(){const e=o.webContents.getFocusedWebContents();return(e?e.session:o.session.defaultSession).spellCheckerEnabled}", value_175, True)
                    value_177 = _Cell(value_176)
                    value_178 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                    value_179 = _Cell(value_178)
                    value_180 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                    value_181 = _Cell(value_180)
                    value_182 = _Vector([value_177, value_179, value_181], 3)
                    local_t2p_l141_870182163f_182 = _Cell(value_182)
                    value_184 = local_t2p_l141_870182163f_182
                    value_185 = value_184
                    value_186 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_165, value_185, True)
                    value_187 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_158, "checked", value_186, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_188 = local_t2p_l132_5f21fb8a24_31
                value_189 = value_188 + 1.0
                local_t2p_l132_5f21fb8a24_31 = value_189
            except _Continue:
                continue
            except _Break:
                break
        value_190 = None
        try:
            value_192 = local_t2p_l130_57da4bd172_28
            if value_192 is None:
                raise PortableFault(1, None)
            value_193 = value_192._value if not value_192._state else value_192.get()
            value_191 = value_193
        except PortableFault as value_194:
            value_190 = value_194
            value_191 = None
        value_195 = local_t2p_l130_57da4bd172_28
        value_196 = _Cell(value_195)
        def value_197(capture0):
            def invoke(argument1, argument2):
                return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_198 = capture0._value if not capture0._state else capture0.get()
                value_199 = _Cell(value_198)
                return value_197(value_199)
            return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_6d0abd7ff0), (state, capture0,))
        value_200 = value_197(value_196)
        value_201 = local_t2p_l130_57da4bd172_28
        value_202 = _Cell(value_201)
        def value_203(capture0):
            def invoke(argument1, argument2):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_204 = capture0._value if not capture0._state else capture0.get()
                value_205 = _Cell(value_204)
                return value_203(value_205)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9), (state, capture0,))
        value_206 = value_203(value_202)
        value_207 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "Menu", 0.0, value_200, value_206, "function Menu() { [native code] }", True)
        if value_190 is not None:
            raise value_190
        value_191._cell(1).value = value_207
        value_208 = local_t2p_l130_57da4bd172_28
        if value_208 is None:
            raise PortableFault(1, None)
        value_209 = value_208._value if not value_208._state else value_208.get()
        value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
        value_211 = value_210.tag
        value_212 = value_211 == 7
        if value_212:
            value_213 = local_t2p_l130_57da4bd172_28
            if value_213 is None:
                raise PortableFault(1, None)
            value_214 = value_213._value if not value_213._state else value_213.get()
            value_215 = (value_214._fields[1].get() if value_214._addressed & (1 << 1) else value_214._fields[1])
            if value_215.tag != 7:
                raise PortableFault(1, None)
            value_216 = (value_215._payload[0] if type(value_215._payload) is tuple else value_215._payload[0].get())
            value_217 = local_t2p_l126_a538c967b7_5
            value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_216, "prototype", value_217, False, True, False, True)
        else:
            pass
        value_219 = local_t2p_l126_a538c967b7_5
        value_220 = value_219.tag
        value_221 = value_220 == 7
        if value_221:
            value_222 = local_t2p_l126_a538c967b7_5
            if value_222.tag != 7:
                raise PortableFault(1, None)
            value_223 = (value_222._payload[0] if type(value_222._payload) is tuple else value_222._payload[0].get())
            value_224 = local_t2p_l130_57da4bd172_28
            if value_224 is None:
                raise PortableFault(1, None)
            value_225 = value_224._value if not value_224._state else value_224.get()
            value_226 = (value_225._fields[1].get() if value_225._addressed & (1 << 1) else value_225._fields[1])
            value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_223, "constructor", value_226, False, True, True, True)
        else:
            pass
        value_228 = None
        try:
            value_230 = local_t2p_l130_57da4bd172_28
            if value_230 is None:
                raise PortableFault(1, None)
            value_231 = value_230._value if not value_230._state else value_230.get()
            value_229 = value_231
        except PortableFault as value_232:
            value_228 = value_232
            value_229 = None
        value_233 = local_t2p_l130_57da4bd172_28
        value_234 = local_t2p_l130_57da4bd172_28
        value_235 = _Cell(value_234)
        def value_236(capture0):
            def invoke(argument1, argument2):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_237 = capture0._value if not capture0._state else capture0.get()
                value_238 = _Cell(value_237)
                return value_236(value_238)
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849), (state, capture0,))
        value_239 = value_236(value_235)
        value_240 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, value_233, "MenuItem", value_239, True)
        if value_228 is not None:
            raise value_228
        value_229._cell(2).value = value_240
        value_241 = local_t2p_l130_57da4bd172_28
        if value_241 is None:
            raise PortableFault(1, None)
        value_242 = value_241._value if not value_241._state else value_241.get()
        value_243 = (value_242._fields[2].get() if value_242._addressed & (1 << 2) else value_242._fields[2])
        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_243, "prototype", True)
        local_t2p_l142_7614050236_244 = value_244
        value_246 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuT_dfeb4dd15d(state)
        local_t2p_l143_6d81c35155_246 = value_246
        value_248 = _Vector([], 0)
        local_t2p_l144_afba9a0f90_248 = _Cell(value_248)
        value_250 = local_t2p_l144_afba9a0f90_248
        value_251 = value_250
        local_t2p_l145_0cd52f4c23_251 = value_251
        local_t2p_l146_e0c98ecf34_252 = 0.0
        while True:
            value_254 = local_t2p_l146_e0c98ecf34_252
            value_255 = local_t2p_l143_6d81c35155_246
            if value_255 is None:
                raise PortableFault(1, None)
            value_256 = value_255._value if not value_255._state else value_255.get()
            value_257 = len(value_256.cells)
            value_258 = int(value_257) & ((1 << 64) - 1)
            value_259 = float(value_258)
            value_260 = value_254 < value_259
            value_261 = value_260
            if not value_261:
                break
            try:
                value_262 = local_t2p_l145_0cd52f4c23_251
                if value_262 is None:
                    raise PortableFault(1, None)
                value_263 = value_262._value if not value_262._state else value_262.get()
                value_264 = local_t2p_l143_6d81c35155_246
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264._value if not value_264._state else value_264.get()
                value_266 = local_t2p_l146_e0c98ecf34_252
                value_267 = value_266
                if math.isnan(value_267):
                    value_267 = 0
                elif math.isinf(value_267):
                    value_267 = ((1 << 64) - 1) if value_267 > 0 else 0
                else:
                    value_267 = int(value_267)
                value_268 = int(value_267) & ((1 << 64) - 1)
                if value_268 < 0 or value_268 >= len(value_265.cells):
                    raise PortableFault(1, None)
                value_269 = value_265.cells[value_268]
                value_269 = value_269._value if not value_269._state else value_269.get()
                value_270 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_269, True)
                value_271 = value_263.capacity
                try:
                    value_263.cells.append(_Cell(value_270))
                    value_272 = len(value_263.cells)
                    value_263.capacity = value_271 if value_272 <= value_271 else max(value_272, max(1, value_271 * 2))
                    if value_263.capacity != value_271:
                        value_263.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_273 = local_t2p_l146_e0c98ecf34_252
                value_274 = value_273 + 1.0
                local_t2p_l146_e0c98ecf34_252 = value_274
            except _Continue:
                continue
            except _Break:
                break
        value_275 = local_t2p_l130_57da4bd172_28
        if value_275 is None:
            raise PortableFault(1, None)
        value_276 = value_275._value if not value_275._state else value_275.get()
        value_277 = (value_276._fields[2].get() if value_276._addressed & (1 << 2) else value_276._fields[2])
        value_278 = local_t2p_l145_0cd52f4c23_251
        value_279 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_278, True)
        value_280 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_277, "types", value_279, True)
        value_281 = local_t2p_l130_57da4bd172_28
        value_282 = local_t2p_l142_7614050236_244
        def value_283():
            def invoke(argument0, argument1):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_283()
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0), (state, ))
        value_284 = value_283()
        value_285 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_281, value_282, "overrideProperty", "MenuItem.prototype.overrideProperty", value_284, True)
        value_286 = local_t2p_l130_57da4bd172_28
        value_287 = local_t2p_l142_7614050236_244
        def value_288():
            def invoke(argument0, argument1):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_288()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea), (state, ))
        value_289 = value_288()
        value_290 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_286, value_287, "overrideReadOnlyProperty", "MenuItem.prototype.overrideReadOnlyProperty", value_289, True)
        value_291 = local_t2p_l130_57da4bd172_28
        value_292 = local_t2p_l142_7614050236_244
        value_293 = local_t2p_l130_57da4bd172_28
        value_294 = _Cell(value_293)
        def value_295(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_296 = capture0._value if not capture0._state else capture0.get()
                value_297 = _Cell(value_296)
                return value_295(value_297)
            return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f), (state, capture0,))
        value_298 = value_295(value_294)
        value_299 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_291, value_292, "getDefaultRoleAccelerator", "MenuItem.prototype.getDefaultRoleAccelerator", value_298, True)
        value_300 = local_t2p_l130_57da4bd172_28
        value_301 = local_t2p_l142_7614050236_244
        value_302 = local_t2p_l130_57da4bd172_28
        value_303 = _Cell(value_302)
        def value_304(capture0):
            def invoke(argument1, argument2):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_305 = capture0._value if not capture0._state else capture0.get()
                value_306 = _Cell(value_305)
                return value_304(value_306)
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a), (state, capture0,))
        value_307 = value_304(value_303)
        value_308 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_300, value_301, "getCheckStatus", "MenuItem.prototype.getCheckStatus", value_307, True)
        value_309 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
        local_t2p_l147_f90dc91665_309 = value_309
        local_t2p_l148_6d4368a803_310 = 0.0
        while True:
            value_312 = local_t2p_l148_6d4368a803_310
            value_313 = local_t2p_l147_f90dc91665_309
            if value_313 is None:
                raise PortableFault(1, None)
            value_314 = value_313._value if not value_313._state else value_313.get()
            value_315 = len(value_314.cells)
            value_316 = int(value_315) & ((1 << 64) - 1)
            value_317 = float(value_316)
            value_318 = value_312 < value_317
            value_319 = value_318
            if not value_319:
                break
            try:
                value_320 = local_t2p_l147_f90dc91665_309
                if value_320 is None:
                    raise PortableFault(1, None)
                value_321 = value_320._value if not value_320._state else value_320.get()
                value_322 = local_t2p_l148_6d4368a803_310
                value_323 = value_322
                if math.isnan(value_323):
                    value_323 = 0
                elif math.isinf(value_323):
                    value_323 = ((1 << 64) - 1) if value_323 > 0 else 0
                else:
                    value_323 = int(value_323)
                value_324 = int(value_323) & ((1 << 64) - 1)
                if value_324 < 0 or value_324 >= len(value_321.cells):
                    raise PortableFault(1, None)
                value_325 = value_321.cells[value_324]
                value_325 = value_325._value if not value_325._state else value_325.get()
                local_t2p_l149_a3697c3e83_325 = value_325
                value_327 = local_t2p_l149_a3697c3e83_325
                if value_327 is None:
                    raise PortableFault(1, None)
                value_328 = value_327._value if not value_327._state else value_327.get()
                value_329 = (value_328._fields[1].get() if value_328._addressed & (1 << 1) else value_328._fields[1])
                value_330 = value_329 == "Menu.prototype"
                value_331 = value_330
                if value_330:
                    value_332 = local_t2p_l149_a3697c3e83_325
                    if value_332 is None:
                        raise PortableFault(1, None)
                    value_333 = value_332._value if not value_332._state else value_332.get()
                    value_334 = (value_333._fields[3].get() if value_333._addressed & (1 << 3) else value_333._fields[3])
                    value_331 = value_334
                value_335 = value_331
                if value_331:
                    value_336 = local_t2p_l149_a3697c3e83_325
                    if value_336 is None:
                        raise PortableFault(1, None)
                    value_337 = value_336._value if not value_336._state else value_336.get()
                    value_338 = (value_337._fields[2].get() if value_337._addressed & (1 << 2) else value_337._fields[2])
                    value_339 = value_338 != "constructor"
                    value_335 = value_339
                if value_335:
                    value_340 = local_t2p_l149_a3697c3e83_325
                    if value_340 is None:
                        raise PortableFault(1, None)
                    value_341 = value_340._value if not value_340._state else value_340.get()
                    value_342 = (value_341._fields[2].get() if value_341._addressed & (1 << 2) else value_341._fields[2])
                    local_t2p_l150_e87f8ce08f_342 = value_342
                    value_344 = local_t2p_l130_57da4bd172_28
                    value_345 = local_t2p_l126_a538c967b7_5
                    value_346 = local_t2p_l150_e87f8ce08f_342
                    value_347 = local_t2p_l149_a3697c3e83_325
                    if value_347 is None:
                        raise PortableFault(1, None)
                    value_348 = value_347._value if not value_347._state else value_347.get()
                    value_349 = (value_348._fields[0].get() if value_348._addressed & (1 << 0) else value_348._fields[0])
                    value_350 = local_t2p_l130_57da4bd172_28
                    value_351 = _Cell(value_350)
                    value_352 = local_t2p_l150_e87f8ce08f_342
                    value_353 = _Cell(value_352)
                    def value_354(capture0, capture1):
                        def invoke(argument2, argument3):
                            return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_355 = capture0._value if not capture0._state else capture0.get()
                            value_356 = _Cell(value_355)
                            value_357 = capture1._value if not capture1._state else capture1.get()
                            value_358 = _Cell(value_357)
                            return value_354(value_356, value_358)
                        return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f), (state, capture0, capture1,))
                    value_359 = value_354(value_351, value_353)
                    value_360 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_344, value_345, value_346, value_349, value_359, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_361 = local_t2p_l148_6d4368a803_310
                value_362 = value_361 + 1.0
                local_t2p_l148_6d4368a803_310 = value_362
            except _Continue:
                continue
            except _Break:
                break
        value_363 = local_t2p_l130_57da4bd172_28
        value_364 = local_t2p_l126_a538c967b7_5
        def value_365():
            def invoke(argument0, argument1):
                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_365()
            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8), (state, ))
        value_366 = value_365()
        value_367 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_363, value_364, "_init", "Menu.prototype._init", value_366, True)
        value_368 = local_t2p_l130_57da4bd172_28
        value_369 = local_t2p_l126_a538c967b7_5
        def value_370():
            def invoke(argument0, argument1):
                return unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_370()
            return _Function(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, invoke, clone, state._function_code(unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d), (state, ))
        value_371 = value_370()
        value_372 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_368, value_369, "append", "Menu.prototype.append", value_371, True)
        value_373 = local_t2p_l130_57da4bd172_28
        value_374 = local_t2p_l126_a538c967b7_5
        value_375 = local_t2p_l130_57da4bd172_28
        value_376 = _Cell(value_375)
        def value_377(capture0):
            def invoke(argument1, argument2):
                return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_378 = capture0._value if not capture0._state else capture0.get()
                value_379 = _Cell(value_378)
                return value_377(value_379)
            return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_e1f0900ed7), (state, capture0,))
        value_380 = value_377(value_376)
        value_381 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_373, value_374, "insert", "Menu.prototype.insert", value_380, True)
        value_382 = local_t2p_l130_57da4bd172_28
        value_383 = local_t2p_l126_a538c967b7_5
        def value_384():
            def invoke(argument0, argument1):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_384()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7), (state, ))
        value_385 = value_384()
        value_386 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_382, value_383, "getMenuItemById", "Menu.prototype.getMenuItemById", value_385, True)
        value_387 = local_t2p_l130_57da4bd172_28
        value_388 = local_t2p_l126_a538c967b7_5
        value_389 = local_t2p_l130_57da4bd172_28
        value_390 = _Cell(value_389)
        def value_391(capture0):
            def invoke(argument1, argument2):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_392 = capture0._value if not capture0._state else capture0.get()
                value_393 = _Cell(value_392)
                return value_391(value_393)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc), (state, capture0,))
        value_394 = value_391(value_390)
        value_395 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_387, value_388, "_menuWillShow", "Menu.prototype._menuWillShow", value_394, True)
        value_396 = local_t2p_l130_57da4bd172_28
        value_397 = local_t2p_l126_a538c967b7_5
        def value_398():
            def invoke(argument0, argument1):
                return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_398()
            return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6), (state, ))
        value_399 = value_398()
        value_400 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_396, value_397, "_callMenuWillShow", "Menu.prototype._callMenuWillShow", value_399, True)
        value_401 = local_t2p_l130_57da4bd172_28
        value_402 = local_t2p_l126_a538c967b7_5
        value_403 = local_t2p_l130_57da4bd172_28
        value_404 = _Cell(value_403)
        def value_405(capture0):
            def invoke(argument1, argument2):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_406 = capture0._value if not capture0._state else capture0.get()
                value_407 = _Cell(value_406)
                return value_405(value_407)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27), (state, capture0,))
        value_408 = value_405(value_404)
        value_409 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_401, value_402, "popup", "Menu.prototype.popup", value_408, True)
        value_410 = local_t2p_l130_57da4bd172_28
        value_411 = local_t2p_l126_a538c967b7_5
        value_412 = local_t2p_l130_57da4bd172_28
        value_413 = _Cell(value_412)
        def value_414(capture0):
            def invoke(argument1, argument2):
                return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_415 = capture0._value if not capture0._state else capture0.get()
                value_416 = _Cell(value_415)
                return value_414(value_416)
            return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_ce2c643cf2), (state, capture0,))
        value_417 = value_414(value_413)
        value_418 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_410, value_411, "closePopup", "Menu.prototype.closePopup", value_417, True)
        value_419 = local_t2p_l130_57da4bd172_28
        value_420 = local_t2p_l126_a538c967b7_5
        value_421 = local_t2p_l130_57da4bd172_28
        value_422 = _Cell(value_421)
        def value_423(capture0):
            def invoke(argument1, argument2):
                return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_424 = capture0._value if not capture0._state else capture0.get()
                value_425 = _Cell(value_424)
                return value_423(value_425)
            return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f), (state, capture0,))
        value_426 = value_423(value_422)
        value_427 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_419, value_420, "_executeCommand", "Menu.prototype._executeCommand", value_426, True)
        value_428 = [_Cell(item) for item in ("_isCommandIdChecked", "_isCommandIdEnabled", "_shouldCommandIdWorkWhenHidden", "_isCommandIdVisible", "_getLabelForCommandId", "_getAccessibilityLabelForCommandId", "_getSecondaryLabelForCommandId", "_getIconForCommandId", "_getAcceleratorForCommandId", "_shouldRegisterAcceleratorForCommandId", "_getSharingItemForCommandId",)]
        value_429 = _Vector(value_428, 11)
        local_t2p_l151_9fc4f6207a_429 = _Cell(value_429)
        value_431 = local_t2p_l151_9fc4f6207a_429
        value_432 = value_431
        local_t2p_l152_3241db987f_432 = value_432
        local_t2p_l153_32630c5be0_433 = 0.0
        while True:
            value_435 = local_t2p_l153_32630c5be0_433
            value_436 = local_t2p_l152_3241db987f_432
            if value_436 is None:
                raise PortableFault(1, None)
            value_437 = value_436._value if not value_436._state else value_436.get()
            value_438 = len(value_437.cells)
            value_439 = int(value_438) & ((1 << 64) - 1)
            value_440 = float(value_439)
            value_441 = value_435 < value_440
            value_442 = value_441
            if not value_442:
                break
            try:
                value_443 = local_t2p_l152_3241db987f_432
                if value_443 is None:
                    raise PortableFault(1, None)
                value_444 = value_443._value if not value_443._state else value_443.get()
                value_445 = local_t2p_l153_32630c5be0_433
                value_446 = value_445
                if math.isnan(value_446):
                    value_446 = 0
                elif math.isinf(value_446):
                    value_446 = ((1 << 64) - 1) if value_446 > 0 else 0
                else:
                    value_446 = int(value_446)
                value_447 = int(value_446) & ((1 << 64) - 1)
                if value_447 < 0 or value_447 >= len(value_444.cells):
                    raise PortableFault(1, None)
                value_448 = value_444.cells[value_447]
                value_448 = value_448._value if not value_448._state else value_448.get()
                local_t2p_l154_d6377fcd0c_448 = value_448
                value_450 = local_t2p_l130_57da4bd172_28
                value_451 = local_t2p_l126_a538c967b7_5
                value_452 = local_t2p_l154_d6377fcd0c_448
                value_453 = local_t2p_l154_d6377fcd0c_448
                value_454 = "Menu.prototype." + value_453
                value_455 = local_t2p_l130_57da4bd172_28
                value_456 = _Cell(value_455)
                value_457 = local_t2p_l154_d6377fcd0c_448
                value_458 = _Cell(value_457)
                def value_459(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_460 = capture0._value if not capture0._state else capture0.get()
                        value_461 = _Cell(value_460)
                        value_462 = capture1._value if not capture1._state else capture1.get()
                        value_463 = _Cell(value_462)
                        return value_459(value_461, value_463)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94), (state, capture0, capture1,))
                value_464 = value_459(value_456, value_458)
                value_465 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_450, value_451, value_452, value_454, value_464, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_466 = local_t2p_l153_32630c5be0_433
                value_467 = value_466 + 1.0
                local_t2p_l153_32630c5be0_433 = value_467
            except _Continue:
                continue
            except _Break:
                break
        value_468 = local_t2p_l130_57da4bd172_28
        value_469 = local_t2p_l130_57da4bd172_28
        if value_469 is None:
            raise PortableFault(1, None)
        value_470 = value_469._value if not value_469._state else value_469.get()
        value_471 = (value_470._fields[1].get() if value_470._addressed & (1 << 1) else value_470._fields[1])
        value_472 = local_t2p_l130_57da4bd172_28
        value_473 = _Cell(value_472)
        def value_474(capture0):
            def invoke(argument1, argument2):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_475 = capture0._value if not capture0._state else capture0.get()
                value_476 = _Cell(value_475)
                return value_474(value_476)
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35), (state, capture0,))
        value_477 = value_474(value_473)
        value_478 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_468, value_471, "getApplicationMenu", "Menu.getApplicationMenu", value_477, True)
        value_479 = local_t2p_l130_57da4bd172_28
        value_480 = local_t2p_l130_57da4bd172_28
        if value_480 is None:
            raise PortableFault(1, None)
        value_481 = value_480._value if not value_480._state else value_480.get()
        value_482 = (value_481._fields[1].get() if value_481._addressed & (1 << 1) else value_481._fields[1])
        value_483 = local_t2p_l130_57da4bd172_28
        value_484 = _Cell(value_483)
        def value_485(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_486 = capture0._value if not capture0._state else capture0.get()
                value_487 = _Cell(value_486)
                return value_485(value_487)
            return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1), (state, capture0,))
        value_488 = value_485(value_484)
        value_489 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_479, value_482, "setApplicationMenu", "Menu.setApplicationMenu", value_488, True)
        value_490 = local_t2p_l130_57da4bd172_28
        value_491 = local_t2p_l130_57da4bd172_28
        if value_491 is None:
            raise PortableFault(1, None)
        value_492 = value_491._value if not value_491._state else value_491.get()
        value_493 = (value_492._fields[1].get() if value_492._addressed & (1 << 1) else value_492._fields[1])
        value_494 = local_t2p_l130_57da4bd172_28
        value_495 = _Cell(value_494)
        def value_496(capture0):
            def invoke(argument1, argument2):
                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_497 = capture0._value if not capture0._state else capture0.get()
                value_498 = _Cell(value_497)
                return value_496(value_498)
            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a), (state, capture0,))
        value_499 = value_496(value_495)
        value_500 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_490, value_493, "buildFromTemplate", "Menu.buildFromTemplate", value_499, True)
        value_501 = local_t2p_l130_57da4bd172_28
        value_502 = local_t2p_l130_57da4bd172_28
        if value_502 is None:
            raise PortableFault(1, None)
        value_503 = value_502._value if not value_502._state else value_502.get()
        value_504 = (value_503._fields[1].get() if value_503._addressed & (1 << 1) else value_503._fields[1])
        value_505 = local_t2p_l130_57da4bd172_28
        value_506 = _Cell(value_505)
        def value_507(capture0):
            def invoke(argument1, argument2):
                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_508 = capture0._value if not capture0._state else capture0.get()
                value_509 = _Cell(value_508)
                return value_507(value_509)
            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4), (state, capture0,))
        value_510 = value_507(value_506)
        value_511 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_install_20596____d82aab2df1(state, value_501, value_504, "sendActionToFirstResponder", "Menu.sendActionToFirstResponder", value_510, True)
        value_512 = local_t2p_l130_57da4bd172_28
        if value_512 is None:
            raise PortableFault(1, None)
        value_513 = value_512._value if not value_512._state else value_512.get()
        value_514 = (value_513._fields[1].get() if value_513._addressed & (1 << 1) else value_513._fields[1])
        value_515 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, "Menu", True)
        value_516 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_514, value_515, True)
        value_517 = local_t2p_l126_a538c967b7_5
        value_518 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, "Menu.prototype", True)
        value_519 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_517, value_518, True)
        value_520 = local_t2p_l130_57da4bd172_28
        if value_520 is None:
            raise PortableFault(1, None)
        value_521 = value_520._value if not value_520._state else value_520.get()
        value_522 = (value_521._fields[2].get() if value_521._addressed & (1 << 2) else value_521._fields[2])
        value_523 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, "MenuItem", True)
        value_524 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_522, value_523, True)
        value_525 = local_t2p_l142_7614050236_244
        value_526 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuP_60a3c58706(state, "MenuItem.prototype", True)
        value_527 = unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_orderProperties__517dd7817a(state, value_525, value_526, True)
        value_528 = local_t2p_l130_57da4bd172_28
        return value_528
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_73_2a0cb5c2a3 = True
    try:
        value_4 = local_t2p_l208_22c452a454_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l209_724b6680cc_1
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l210_0f00f135c2_2
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_8, value_10], 3)
        local_t2p_l211_804722c2e7_11 = _Cell(value_11)
        value_13 = local_t2p_l211_804722c2e7_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11(state, local_t2p_l281_864fd093f5_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_439ac98f11"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
    try:
        value_2 = local_t2p_l281_864fd093f5_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l282_eccd916f33_4 = _Cell(value_4)
        value_6 = local_t2p_l282_eccd916f33_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, local_t2p_l302_10e8864d93_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705"
    if not _by_value:
        local_t2p_l302_10e8864d93_0 = local_t2p_l302_10e8864d93_0._value if not local_t2p_l302_10e8864d93_0._state else local_t2p_l302_10e8864d93_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705 = True
    try:
        value_2 = local_t2p_l302_10e8864d93_0
        value_3 = _Cell(value_2)
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_3, value_5], 2)
        local_t2p_l303_3e82642130_6 = _Cell(value_6)
        value_8 = local_t2p_l303_3e82642130_6
        value_9 = value_8
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5(state, local_t2p_l323_ed570822ba_0, local_t2p_l324_b4cf9a5979_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5"
    if not _by_value:
        local_t2p_l323_ed570822ba_0 = local_t2p_l323_ed570822ba_0._value if not local_t2p_l323_ed570822ba_0._state else local_t2p_l323_ed570822ba_0.get()
        local_t2p_l324_b4cf9a5979_1 = local_t2p_l324_b4cf9a5979_1._value if not local_t2p_l324_b4cf9a5979_1._state else local_t2p_l324_b4cf9a5979_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_add6d0bda5 = True
    try:
        value_3 = local_t2p_l323_ed570822ba_0
        value_4 = _Cell(value_3)
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l324_b4cf9a5979_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_4, value_6, value_8], 3)
        local_t2p_l325_70cef00322_9 = _Cell(value_9)
        value_11 = local_t2p_l325_70cef00322_9
        value_12 = value_11
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, local_t2p_l341_e05c5baa67_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd"
    if not _by_value:
        local_t2p_l341_e05c5baa67_0 = local_t2p_l341_e05c5baa67_0._value if not local_t2p_l341_e05c5baa67_0._state else local_t2p_l341_e05c5baa67_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd = True
    try:
        value_2 = local_t2p_l341_e05c5baa67_0
        value_3 = _Cell(value_2)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "label", True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_3, value_5], 2)
        local_t2p_l342_b343c6b969_6 = _Cell(value_6)
        value_8 = local_t2p_l342_b343c6b969_6
        value_9 = value_8
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, local_t2p_l354_3cc7795cc5_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe"
    if not _by_value:
        local_t2p_l354_3cc7795cc5_0 = local_t2p_l354_3cc7795cc5_0._value if not local_t2p_l354_3cc7795cc5_0._state else local_t2p_l354_3cc7795cc5_0.get()
    try:
        value_2 = local_t2p_l354_3cc7795cc5_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l355_f589554cb5_5 = _Cell(value_5)
        value_7 = local_t2p_l355_f589554cb5_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f(state, local_t2p_l387_4172b1a838_0, local_t2p_l388_6f31287587_1, local_t2p_l389_3da7494dc8_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f"
    if not _by_value:
        local_t2p_l387_4172b1a838_0 = local_t2p_l387_4172b1a838_0._value if not local_t2p_l387_4172b1a838_0._state else local_t2p_l387_4172b1a838_0.get()
        local_t2p_l388_6f31287587_1 = local_t2p_l388_6f31287587_1._value if not local_t2p_l388_6f31287587_1._state else local_t2p_l388_6f31287587_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f, unit_42844f8c6129, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_cc26592d2f = True
    try:
        value_4 = local_t2p_l387_4172b1a838_0
        value_5 = local_t2p_l388_6f31287587_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "role", True)
        value_7 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_4, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9, unit_628c875e6a60, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_95f89f91a9 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9), (state, ))
        value_2 = value_1()
        value_3 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "", 1.0, "e=>e.checked", value_2, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l427_7597dba74e_5 = _Cell(value_5)
        value_7 = local_t2p_l427_7597dba74e_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1"
    if not _by_value:
        local_t2p_l470_0dc2b312c2_0 = local_t2p_l470_0dc2b312c2_0._value if not local_t2p_l470_0dc2b312c2_0._state else local_t2p_l470_0dc2b312c2_0.get()
        local_t2p_l472_0e053d156a_2 = local_t2p_l472_0e053d156a_2._value if not local_t2p_l472_0e053d156a_2._state else local_t2p_l472_0e053d156a_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1, unit_51fda80c043a, unit_628c875e6a60, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_78b8cf01b1 = True
    try:
        value_4 = local_t2p_l472_0e053d156a_2
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        local_t2p_l473_c953517ffb_5 = value_5
        value_7 = local_t2p_l473_c953517ffb_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l473_c953517ffb_5
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "constructor", True)
            value_12 = local_t2p_l470_0dc2b312c2_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
            value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_11, value_14, True)
            value_16 = not (value_15)
            value_9 = value_16
        if value_9:
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Invalid menu", True)
            return value_17
        else:
            pass
        value_18 = None
        try:
            value_20 = local_t2p_l470_0dc2b312c2_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l473_c953517ffb_5
        if value_18 is not None:
            raise value_18
        value_19._cell(5).value = value_23
        value_24 = local_t2p_l470_0dc2b312c2_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_30 = _Vector([], 0)
        local_t2p_l474_1c07885d0b_30 = _Cell(value_30)
        value_32 = local_t2p_l474_1c07885d0b_30
        value_33 = value_32
        if value_28 is None:
            raise PortableFault(1, None)
        value_34 = value_28.invoke("applicationMenuWasSet", value_29, value_33)
        value_35 = local_t2p_l473_c953517ffb_5
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = local_t2p_l473_c953517ffb_5
            def value_38():
                def invoke():
                    return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae(state)
                def clone():
                    return value_38()
                return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae), (state, ))
            value_39 = value_38()
            value_40 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_37, "_callMenuWillShow", value_39, True)
            value_41 = local_t2p_l470_0dc2b312c2_0
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
            value_46 = local_t2p_l473_c953517ffb_5
            value_47 = _Vector([], 0)
            local_t2p_l475_7e914a0058_47 = _Cell(value_47)
            value_49 = local_t2p_l475_7e914a0058_47
            value_50 = value_49
            if value_45 is None:
                raise PortableFault(1, None)
            value_51 = value_45.invoke("setApplicationMenu", value_46, value_50)
        else:
            pass
        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
