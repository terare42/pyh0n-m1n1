# Bit & the Bugs - a small platform game that runs on Pyh0n m1n1.
#
# This is the readable source. game/build.py expands the "#array", "#sprites"
# and "#levels" lines and writes bit_and_the_bugs.py; pm1 py2pm1 turns that
# file into bit_and_the_bugs.p01, which is what actually runs.
#
# Pyh0n m1n1 has no lists, no graphics and no key events. So:
#   - an "#array name size" line becomes one variable per element plus
#     name_get(i) and name_set(i, value), which search with nested ifs;
#   - every frame the program reads one line (which keys are down) and prints
#     drawing commands. See game/README.md for the commands.
#
# Positions are whole numbers: 16 units = 1 pixel, 256 units = 1 tile.
# A level is 160 columns by 15 rows. A column is one number, 4 bits per tile.

col_0 = 0
col_1 = 0
col_2 = 0
col_3 = 0
col_4 = 0
col_5 = 0
col_6 = 0
col_7 = 0
col_8 = 0
col_9 = 0
col_10 = 0
col_11 = 0
col_12 = 0
col_13 = 0
col_14 = 0
col_15 = 0
col_16 = 0
col_17 = 0
col_18 = 0
col_19 = 0
col_20 = 0
col_21 = 0
col_22 = 0
col_23 = 0
col_24 = 0
col_25 = 0
col_26 = 0
col_27 = 0
col_28 = 0
col_29 = 0
col_30 = 0
col_31 = 0
col_32 = 0
col_33 = 0
col_34 = 0
col_35 = 0
col_36 = 0
col_37 = 0
col_38 = 0
col_39 = 0
col_40 = 0
col_41 = 0
col_42 = 0
col_43 = 0
col_44 = 0
col_45 = 0
col_46 = 0
col_47 = 0
col_48 = 0
col_49 = 0
col_50 = 0
col_51 = 0
col_52 = 0
col_53 = 0
col_54 = 0
col_55 = 0
col_56 = 0
col_57 = 0
col_58 = 0
col_59 = 0
col_60 = 0
col_61 = 0
col_62 = 0
col_63 = 0
col_64 = 0
col_65 = 0
col_66 = 0
col_67 = 0
col_68 = 0
col_69 = 0
col_70 = 0
col_71 = 0
col_72 = 0
col_73 = 0
col_74 = 0
col_75 = 0
col_76 = 0
col_77 = 0
col_78 = 0
col_79 = 0
col_80 = 0
col_81 = 0
col_82 = 0
col_83 = 0
col_84 = 0
col_85 = 0
col_86 = 0
col_87 = 0
col_88 = 0
col_89 = 0
col_90 = 0
col_91 = 0
col_92 = 0
col_93 = 0
col_94 = 0
col_95 = 0
col_96 = 0
col_97 = 0
col_98 = 0
col_99 = 0
col_100 = 0
col_101 = 0
col_102 = 0
col_103 = 0
col_104 = 0
col_105 = 0
col_106 = 0
col_107 = 0
col_108 = 0
col_109 = 0
col_110 = 0
col_111 = 0
col_112 = 0
col_113 = 0
col_114 = 0
col_115 = 0
col_116 = 0
col_117 = 0
col_118 = 0
col_119 = 0
col_120 = 0
col_121 = 0
col_122 = 0
col_123 = 0
col_124 = 0
col_125 = 0
col_126 = 0
col_127 = 0
col_128 = 0
col_129 = 0
col_130 = 0
col_131 = 0
col_132 = 0
col_133 = 0
col_134 = 0
col_135 = 0
col_136 = 0
col_137 = 0
col_138 = 0
col_139 = 0
col_140 = 0
col_141 = 0
col_142 = 0
col_143 = 0
col_144 = 0
col_145 = 0
col_146 = 0
col_147 = 0
col_148 = 0
col_149 = 0
col_150 = 0
col_151 = 0
col_152 = 0
col_153 = 0
col_154 = 0
col_155 = 0
col_156 = 0
col_157 = 0
col_158 = 0
col_159 = 0

def col_get(i):
    if i < 80:
        if i < 40:
            if i < 20:
                if i < 10:
                    if i < 5:
                        if i < 2:
                            if i < 1:
                                return col_0
                            else:
                                return col_1
                        else:
                            if i < 3:
                                return col_2
                            else:
                                if i < 4:
                                    return col_3
                                else:
                                    return col_4
                    else:
                        if i < 7:
                            if i < 6:
                                return col_5
                            else:
                                return col_6
                        else:
                            if i < 8:
                                return col_7
                            else:
                                if i < 9:
                                    return col_8
                                else:
                                    return col_9
                else:
                    if i < 15:
                        if i < 12:
                            if i < 11:
                                return col_10
                            else:
                                return col_11
                        else:
                            if i < 13:
                                return col_12
                            else:
                                if i < 14:
                                    return col_13
                                else:
                                    return col_14
                    else:
                        if i < 17:
                            if i < 16:
                                return col_15
                            else:
                                return col_16
                        else:
                            if i < 18:
                                return col_17
                            else:
                                if i < 19:
                                    return col_18
                                else:
                                    return col_19
            else:
                if i < 30:
                    if i < 25:
                        if i < 22:
                            if i < 21:
                                return col_20
                            else:
                                return col_21
                        else:
                            if i < 23:
                                return col_22
                            else:
                                if i < 24:
                                    return col_23
                                else:
                                    return col_24
                    else:
                        if i < 27:
                            if i < 26:
                                return col_25
                            else:
                                return col_26
                        else:
                            if i < 28:
                                return col_27
                            else:
                                if i < 29:
                                    return col_28
                                else:
                                    return col_29
                else:
                    if i < 35:
                        if i < 32:
                            if i < 31:
                                return col_30
                            else:
                                return col_31
                        else:
                            if i < 33:
                                return col_32
                            else:
                                if i < 34:
                                    return col_33
                                else:
                                    return col_34
                    else:
                        if i < 37:
                            if i < 36:
                                return col_35
                            else:
                                return col_36
                        else:
                            if i < 38:
                                return col_37
                            else:
                                if i < 39:
                                    return col_38
                                else:
                                    return col_39
        else:
            if i < 60:
                if i < 50:
                    if i < 45:
                        if i < 42:
                            if i < 41:
                                return col_40
                            else:
                                return col_41
                        else:
                            if i < 43:
                                return col_42
                            else:
                                if i < 44:
                                    return col_43
                                else:
                                    return col_44
                    else:
                        if i < 47:
                            if i < 46:
                                return col_45
                            else:
                                return col_46
                        else:
                            if i < 48:
                                return col_47
                            else:
                                if i < 49:
                                    return col_48
                                else:
                                    return col_49
                else:
                    if i < 55:
                        if i < 52:
                            if i < 51:
                                return col_50
                            else:
                                return col_51
                        else:
                            if i < 53:
                                return col_52
                            else:
                                if i < 54:
                                    return col_53
                                else:
                                    return col_54
                    else:
                        if i < 57:
                            if i < 56:
                                return col_55
                            else:
                                return col_56
                        else:
                            if i < 58:
                                return col_57
                            else:
                                if i < 59:
                                    return col_58
                                else:
                                    return col_59
            else:
                if i < 70:
                    if i < 65:
                        if i < 62:
                            if i < 61:
                                return col_60
                            else:
                                return col_61
                        else:
                            if i < 63:
                                return col_62
                            else:
                                if i < 64:
                                    return col_63
                                else:
                                    return col_64
                    else:
                        if i < 67:
                            if i < 66:
                                return col_65
                            else:
                                return col_66
                        else:
                            if i < 68:
                                return col_67
                            else:
                                if i < 69:
                                    return col_68
                                else:
                                    return col_69
                else:
                    if i < 75:
                        if i < 72:
                            if i < 71:
                                return col_70
                            else:
                                return col_71
                        else:
                            if i < 73:
                                return col_72
                            else:
                                if i < 74:
                                    return col_73
                                else:
                                    return col_74
                    else:
                        if i < 77:
                            if i < 76:
                                return col_75
                            else:
                                return col_76
                        else:
                            if i < 78:
                                return col_77
                            else:
                                if i < 79:
                                    return col_78
                                else:
                                    return col_79
    else:
        if i < 120:
            if i < 100:
                if i < 90:
                    if i < 85:
                        if i < 82:
                            if i < 81:
                                return col_80
                            else:
                                return col_81
                        else:
                            if i < 83:
                                return col_82
                            else:
                                if i < 84:
                                    return col_83
                                else:
                                    return col_84
                    else:
                        if i < 87:
                            if i < 86:
                                return col_85
                            else:
                                return col_86
                        else:
                            if i < 88:
                                return col_87
                            else:
                                if i < 89:
                                    return col_88
                                else:
                                    return col_89
                else:
                    if i < 95:
                        if i < 92:
                            if i < 91:
                                return col_90
                            else:
                                return col_91
                        else:
                            if i < 93:
                                return col_92
                            else:
                                if i < 94:
                                    return col_93
                                else:
                                    return col_94
                    else:
                        if i < 97:
                            if i < 96:
                                return col_95
                            else:
                                return col_96
                        else:
                            if i < 98:
                                return col_97
                            else:
                                if i < 99:
                                    return col_98
                                else:
                                    return col_99
            else:
                if i < 110:
                    if i < 105:
                        if i < 102:
                            if i < 101:
                                return col_100
                            else:
                                return col_101
                        else:
                            if i < 103:
                                return col_102
                            else:
                                if i < 104:
                                    return col_103
                                else:
                                    return col_104
                    else:
                        if i < 107:
                            if i < 106:
                                return col_105
                            else:
                                return col_106
                        else:
                            if i < 108:
                                return col_107
                            else:
                                if i < 109:
                                    return col_108
                                else:
                                    return col_109
                else:
                    if i < 115:
                        if i < 112:
                            if i < 111:
                                return col_110
                            else:
                                return col_111
                        else:
                            if i < 113:
                                return col_112
                            else:
                                if i < 114:
                                    return col_113
                                else:
                                    return col_114
                    else:
                        if i < 117:
                            if i < 116:
                                return col_115
                            else:
                                return col_116
                        else:
                            if i < 118:
                                return col_117
                            else:
                                if i < 119:
                                    return col_118
                                else:
                                    return col_119
        else:
            if i < 140:
                if i < 130:
                    if i < 125:
                        if i < 122:
                            if i < 121:
                                return col_120
                            else:
                                return col_121
                        else:
                            if i < 123:
                                return col_122
                            else:
                                if i < 124:
                                    return col_123
                                else:
                                    return col_124
                    else:
                        if i < 127:
                            if i < 126:
                                return col_125
                            else:
                                return col_126
                        else:
                            if i < 128:
                                return col_127
                            else:
                                if i < 129:
                                    return col_128
                                else:
                                    return col_129
                else:
                    if i < 135:
                        if i < 132:
                            if i < 131:
                                return col_130
                            else:
                                return col_131
                        else:
                            if i < 133:
                                return col_132
                            else:
                                if i < 134:
                                    return col_133
                                else:
                                    return col_134
                    else:
                        if i < 137:
                            if i < 136:
                                return col_135
                            else:
                                return col_136
                        else:
                            if i < 138:
                                return col_137
                            else:
                                if i < 139:
                                    return col_138
                                else:
                                    return col_139
            else:
                if i < 150:
                    if i < 145:
                        if i < 142:
                            if i < 141:
                                return col_140
                            else:
                                return col_141
                        else:
                            if i < 143:
                                return col_142
                            else:
                                if i < 144:
                                    return col_143
                                else:
                                    return col_144
                    else:
                        if i < 147:
                            if i < 146:
                                return col_145
                            else:
                                return col_146
                        else:
                            if i < 148:
                                return col_147
                            else:
                                if i < 149:
                                    return col_148
                                else:
                                    return col_149
                else:
                    if i < 155:
                        if i < 152:
                            if i < 151:
                                return col_150
                            else:
                                return col_151
                        else:
                            if i < 153:
                                return col_152
                            else:
                                if i < 154:
                                    return col_153
                                else:
                                    return col_154
                    else:
                        if i < 157:
                            if i < 156:
                                return col_155
                            else:
                                return col_156
                        else:
                            if i < 158:
                                return col_157
                            else:
                                if i < 159:
                                    return col_158
                                else:
                                    return col_159

def col_set(i, value):
    global col_0, col_1, col_2, col_3, col_4, col_5, col_6, col_7, col_8, col_9, col_10, col_11, col_12, col_13, col_14, col_15, col_16, col_17, col_18, col_19, col_20, col_21, col_22, col_23, col_24, col_25, col_26, col_27, col_28, col_29, col_30, col_31, col_32, col_33, col_34, col_35, col_36, col_37, col_38, col_39, col_40, col_41, col_42, col_43, col_44, col_45, col_46, col_47, col_48, col_49, col_50, col_51, col_52, col_53, col_54, col_55, col_56, col_57, col_58, col_59, col_60, col_61, col_62, col_63, col_64, col_65, col_66, col_67, col_68, col_69, col_70, col_71, col_72, col_73, col_74, col_75, col_76, col_77, col_78, col_79, col_80, col_81, col_82, col_83, col_84, col_85, col_86, col_87, col_88, col_89, col_90, col_91, col_92, col_93, col_94, col_95, col_96, col_97, col_98, col_99, col_100, col_101, col_102, col_103, col_104, col_105, col_106, col_107, col_108, col_109, col_110, col_111, col_112, col_113, col_114, col_115, col_116, col_117, col_118, col_119, col_120, col_121, col_122, col_123, col_124, col_125, col_126, col_127, col_128, col_129, col_130, col_131, col_132, col_133, col_134, col_135, col_136, col_137, col_138, col_139, col_140, col_141, col_142, col_143, col_144, col_145, col_146, col_147, col_148, col_149, col_150, col_151, col_152, col_153, col_154, col_155, col_156, col_157, col_158, col_159
    if i < 80:
        if i < 40:
            if i < 20:
                if i < 10:
                    if i < 5:
                        if i < 2:
                            if i < 1:
                                col_0 = value
                            else:
                                col_1 = value
                        else:
                            if i < 3:
                                col_2 = value
                            else:
                                if i < 4:
                                    col_3 = value
                                else:
                                    col_4 = value
                    else:
                        if i < 7:
                            if i < 6:
                                col_5 = value
                            else:
                                col_6 = value
                        else:
                            if i < 8:
                                col_7 = value
                            else:
                                if i < 9:
                                    col_8 = value
                                else:
                                    col_9 = value
                else:
                    if i < 15:
                        if i < 12:
                            if i < 11:
                                col_10 = value
                            else:
                                col_11 = value
                        else:
                            if i < 13:
                                col_12 = value
                            else:
                                if i < 14:
                                    col_13 = value
                                else:
                                    col_14 = value
                    else:
                        if i < 17:
                            if i < 16:
                                col_15 = value
                            else:
                                col_16 = value
                        else:
                            if i < 18:
                                col_17 = value
                            else:
                                if i < 19:
                                    col_18 = value
                                else:
                                    col_19 = value
            else:
                if i < 30:
                    if i < 25:
                        if i < 22:
                            if i < 21:
                                col_20 = value
                            else:
                                col_21 = value
                        else:
                            if i < 23:
                                col_22 = value
                            else:
                                if i < 24:
                                    col_23 = value
                                else:
                                    col_24 = value
                    else:
                        if i < 27:
                            if i < 26:
                                col_25 = value
                            else:
                                col_26 = value
                        else:
                            if i < 28:
                                col_27 = value
                            else:
                                if i < 29:
                                    col_28 = value
                                else:
                                    col_29 = value
                else:
                    if i < 35:
                        if i < 32:
                            if i < 31:
                                col_30 = value
                            else:
                                col_31 = value
                        else:
                            if i < 33:
                                col_32 = value
                            else:
                                if i < 34:
                                    col_33 = value
                                else:
                                    col_34 = value
                    else:
                        if i < 37:
                            if i < 36:
                                col_35 = value
                            else:
                                col_36 = value
                        else:
                            if i < 38:
                                col_37 = value
                            else:
                                if i < 39:
                                    col_38 = value
                                else:
                                    col_39 = value
        else:
            if i < 60:
                if i < 50:
                    if i < 45:
                        if i < 42:
                            if i < 41:
                                col_40 = value
                            else:
                                col_41 = value
                        else:
                            if i < 43:
                                col_42 = value
                            else:
                                if i < 44:
                                    col_43 = value
                                else:
                                    col_44 = value
                    else:
                        if i < 47:
                            if i < 46:
                                col_45 = value
                            else:
                                col_46 = value
                        else:
                            if i < 48:
                                col_47 = value
                            else:
                                if i < 49:
                                    col_48 = value
                                else:
                                    col_49 = value
                else:
                    if i < 55:
                        if i < 52:
                            if i < 51:
                                col_50 = value
                            else:
                                col_51 = value
                        else:
                            if i < 53:
                                col_52 = value
                            else:
                                if i < 54:
                                    col_53 = value
                                else:
                                    col_54 = value
                    else:
                        if i < 57:
                            if i < 56:
                                col_55 = value
                            else:
                                col_56 = value
                        else:
                            if i < 58:
                                col_57 = value
                            else:
                                if i < 59:
                                    col_58 = value
                                else:
                                    col_59 = value
            else:
                if i < 70:
                    if i < 65:
                        if i < 62:
                            if i < 61:
                                col_60 = value
                            else:
                                col_61 = value
                        else:
                            if i < 63:
                                col_62 = value
                            else:
                                if i < 64:
                                    col_63 = value
                                else:
                                    col_64 = value
                    else:
                        if i < 67:
                            if i < 66:
                                col_65 = value
                            else:
                                col_66 = value
                        else:
                            if i < 68:
                                col_67 = value
                            else:
                                if i < 69:
                                    col_68 = value
                                else:
                                    col_69 = value
                else:
                    if i < 75:
                        if i < 72:
                            if i < 71:
                                col_70 = value
                            else:
                                col_71 = value
                        else:
                            if i < 73:
                                col_72 = value
                            else:
                                if i < 74:
                                    col_73 = value
                                else:
                                    col_74 = value
                    else:
                        if i < 77:
                            if i < 76:
                                col_75 = value
                            else:
                                col_76 = value
                        else:
                            if i < 78:
                                col_77 = value
                            else:
                                if i < 79:
                                    col_78 = value
                                else:
                                    col_79 = value
    else:
        if i < 120:
            if i < 100:
                if i < 90:
                    if i < 85:
                        if i < 82:
                            if i < 81:
                                col_80 = value
                            else:
                                col_81 = value
                        else:
                            if i < 83:
                                col_82 = value
                            else:
                                if i < 84:
                                    col_83 = value
                                else:
                                    col_84 = value
                    else:
                        if i < 87:
                            if i < 86:
                                col_85 = value
                            else:
                                col_86 = value
                        else:
                            if i < 88:
                                col_87 = value
                            else:
                                if i < 89:
                                    col_88 = value
                                else:
                                    col_89 = value
                else:
                    if i < 95:
                        if i < 92:
                            if i < 91:
                                col_90 = value
                            else:
                                col_91 = value
                        else:
                            if i < 93:
                                col_92 = value
                            else:
                                if i < 94:
                                    col_93 = value
                                else:
                                    col_94 = value
                    else:
                        if i < 97:
                            if i < 96:
                                col_95 = value
                            else:
                                col_96 = value
                        else:
                            if i < 98:
                                col_97 = value
                            else:
                                if i < 99:
                                    col_98 = value
                                else:
                                    col_99 = value
            else:
                if i < 110:
                    if i < 105:
                        if i < 102:
                            if i < 101:
                                col_100 = value
                            else:
                                col_101 = value
                        else:
                            if i < 103:
                                col_102 = value
                            else:
                                if i < 104:
                                    col_103 = value
                                else:
                                    col_104 = value
                    else:
                        if i < 107:
                            if i < 106:
                                col_105 = value
                            else:
                                col_106 = value
                        else:
                            if i < 108:
                                col_107 = value
                            else:
                                if i < 109:
                                    col_108 = value
                                else:
                                    col_109 = value
                else:
                    if i < 115:
                        if i < 112:
                            if i < 111:
                                col_110 = value
                            else:
                                col_111 = value
                        else:
                            if i < 113:
                                col_112 = value
                            else:
                                if i < 114:
                                    col_113 = value
                                else:
                                    col_114 = value
                    else:
                        if i < 117:
                            if i < 116:
                                col_115 = value
                            else:
                                col_116 = value
                        else:
                            if i < 118:
                                col_117 = value
                            else:
                                if i < 119:
                                    col_118 = value
                                else:
                                    col_119 = value
        else:
            if i < 140:
                if i < 130:
                    if i < 125:
                        if i < 122:
                            if i < 121:
                                col_120 = value
                            else:
                                col_121 = value
                        else:
                            if i < 123:
                                col_122 = value
                            else:
                                if i < 124:
                                    col_123 = value
                                else:
                                    col_124 = value
                    else:
                        if i < 127:
                            if i < 126:
                                col_125 = value
                            else:
                                col_126 = value
                        else:
                            if i < 128:
                                col_127 = value
                            else:
                                if i < 129:
                                    col_128 = value
                                else:
                                    col_129 = value
                else:
                    if i < 135:
                        if i < 132:
                            if i < 131:
                                col_130 = value
                            else:
                                col_131 = value
                        else:
                            if i < 133:
                                col_132 = value
                            else:
                                if i < 134:
                                    col_133 = value
                                else:
                                    col_134 = value
                    else:
                        if i < 137:
                            if i < 136:
                                col_135 = value
                            else:
                                col_136 = value
                        else:
                            if i < 138:
                                col_137 = value
                            else:
                                if i < 139:
                                    col_138 = value
                                else:
                                    col_139 = value
            else:
                if i < 150:
                    if i < 145:
                        if i < 142:
                            if i < 141:
                                col_140 = value
                            else:
                                col_141 = value
                        else:
                            if i < 143:
                                col_142 = value
                            else:
                                if i < 144:
                                    col_143 = value
                                else:
                                    col_144 = value
                    else:
                        if i < 147:
                            if i < 146:
                                col_145 = value
                            else:
                                col_146 = value
                        else:
                            if i < 148:
                                col_147 = value
                            else:
                                if i < 149:
                                    col_148 = value
                                else:
                                    col_149 = value
                else:
                    if i < 155:
                        if i < 152:
                            if i < 151:
                                col_150 = value
                            else:
                                col_151 = value
                        else:
                            if i < 153:
                                col_152 = value
                            else:
                                if i < 154:
                                    col_153 = value
                                else:
                                    col_154 = value
                    else:
                        if i < 157:
                            if i < 156:
                                col_155 = value
                            else:
                                col_156 = value
                        else:
                            if i < 158:
                                col_157 = value
                            else:
                                if i < 159:
                                    col_158 = value
                                else:
                                    col_159 = value

ex_0 = 0
ex_1 = 0
ex_2 = 0
ex_3 = 0
ex_4 = 0
ex_5 = 0
ex_6 = 0
ex_7 = 0
ex_8 = 0
ex_9 = 0
ex_10 = 0
ex_11 = 0
ex_12 = 0
ex_13 = 0
ex_14 = 0
ex_15 = 0
ex_16 = 0
ex_17 = 0
ex_18 = 0
ex_19 = 0
ex_20 = 0
ex_21 = 0
ex_22 = 0
ex_23 = 0
ex_24 = 0
ex_25 = 0
ex_26 = 0
ex_27 = 0
ex_28 = 0
ex_29 = 0
ex_30 = 0
ex_31 = 0

def ex_get(i):
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        return ex_0
                    else:
                        return ex_1
                else:
                    if i < 3:
                        return ex_2
                    else:
                        return ex_3
            else:
                if i < 6:
                    if i < 5:
                        return ex_4
                    else:
                        return ex_5
                else:
                    if i < 7:
                        return ex_6
                    else:
                        return ex_7
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        return ex_8
                    else:
                        return ex_9
                else:
                    if i < 11:
                        return ex_10
                    else:
                        return ex_11
            else:
                if i < 14:
                    if i < 13:
                        return ex_12
                    else:
                        return ex_13
                else:
                    if i < 15:
                        return ex_14
                    else:
                        return ex_15
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        return ex_16
                    else:
                        return ex_17
                else:
                    if i < 19:
                        return ex_18
                    else:
                        return ex_19
            else:
                if i < 22:
                    if i < 21:
                        return ex_20
                    else:
                        return ex_21
                else:
                    if i < 23:
                        return ex_22
                    else:
                        return ex_23
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        return ex_24
                    else:
                        return ex_25
                else:
                    if i < 27:
                        return ex_26
                    else:
                        return ex_27
            else:
                if i < 30:
                    if i < 29:
                        return ex_28
                    else:
                        return ex_29
                else:
                    if i < 31:
                        return ex_30
                    else:
                        return ex_31

def ex_set(i, value):
    global ex_0, ex_1, ex_2, ex_3, ex_4, ex_5, ex_6, ex_7, ex_8, ex_9, ex_10, ex_11, ex_12, ex_13, ex_14, ex_15, ex_16, ex_17, ex_18, ex_19, ex_20, ex_21, ex_22, ex_23, ex_24, ex_25, ex_26, ex_27, ex_28, ex_29, ex_30, ex_31
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        ex_0 = value
                    else:
                        ex_1 = value
                else:
                    if i < 3:
                        ex_2 = value
                    else:
                        ex_3 = value
            else:
                if i < 6:
                    if i < 5:
                        ex_4 = value
                    else:
                        ex_5 = value
                else:
                    if i < 7:
                        ex_6 = value
                    else:
                        ex_7 = value
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        ex_8 = value
                    else:
                        ex_9 = value
                else:
                    if i < 11:
                        ex_10 = value
                    else:
                        ex_11 = value
            else:
                if i < 14:
                    if i < 13:
                        ex_12 = value
                    else:
                        ex_13 = value
                else:
                    if i < 15:
                        ex_14 = value
                    else:
                        ex_15 = value
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        ex_16 = value
                    else:
                        ex_17 = value
                else:
                    if i < 19:
                        ex_18 = value
                    else:
                        ex_19 = value
            else:
                if i < 22:
                    if i < 21:
                        ex_20 = value
                    else:
                        ex_21 = value
                else:
                    if i < 23:
                        ex_22 = value
                    else:
                        ex_23 = value
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        ex_24 = value
                    else:
                        ex_25 = value
                else:
                    if i < 27:
                        ex_26 = value
                    else:
                        ex_27 = value
            else:
                if i < 30:
                    if i < 29:
                        ex_28 = value
                    else:
                        ex_29 = value
                else:
                    if i < 31:
                        ex_30 = value
                    else:
                        ex_31 = value

ey_0 = 0
ey_1 = 0
ey_2 = 0
ey_3 = 0
ey_4 = 0
ey_5 = 0
ey_6 = 0
ey_7 = 0
ey_8 = 0
ey_9 = 0
ey_10 = 0
ey_11 = 0
ey_12 = 0
ey_13 = 0
ey_14 = 0
ey_15 = 0
ey_16 = 0
ey_17 = 0
ey_18 = 0
ey_19 = 0
ey_20 = 0
ey_21 = 0
ey_22 = 0
ey_23 = 0
ey_24 = 0
ey_25 = 0
ey_26 = 0
ey_27 = 0
ey_28 = 0
ey_29 = 0
ey_30 = 0
ey_31 = 0

def ey_get(i):
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        return ey_0
                    else:
                        return ey_1
                else:
                    if i < 3:
                        return ey_2
                    else:
                        return ey_3
            else:
                if i < 6:
                    if i < 5:
                        return ey_4
                    else:
                        return ey_5
                else:
                    if i < 7:
                        return ey_6
                    else:
                        return ey_7
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        return ey_8
                    else:
                        return ey_9
                else:
                    if i < 11:
                        return ey_10
                    else:
                        return ey_11
            else:
                if i < 14:
                    if i < 13:
                        return ey_12
                    else:
                        return ey_13
                else:
                    if i < 15:
                        return ey_14
                    else:
                        return ey_15
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        return ey_16
                    else:
                        return ey_17
                else:
                    if i < 19:
                        return ey_18
                    else:
                        return ey_19
            else:
                if i < 22:
                    if i < 21:
                        return ey_20
                    else:
                        return ey_21
                else:
                    if i < 23:
                        return ey_22
                    else:
                        return ey_23
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        return ey_24
                    else:
                        return ey_25
                else:
                    if i < 27:
                        return ey_26
                    else:
                        return ey_27
            else:
                if i < 30:
                    if i < 29:
                        return ey_28
                    else:
                        return ey_29
                else:
                    if i < 31:
                        return ey_30
                    else:
                        return ey_31

def ey_set(i, value):
    global ey_0, ey_1, ey_2, ey_3, ey_4, ey_5, ey_6, ey_7, ey_8, ey_9, ey_10, ey_11, ey_12, ey_13, ey_14, ey_15, ey_16, ey_17, ey_18, ey_19, ey_20, ey_21, ey_22, ey_23, ey_24, ey_25, ey_26, ey_27, ey_28, ey_29, ey_30, ey_31
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        ey_0 = value
                    else:
                        ey_1 = value
                else:
                    if i < 3:
                        ey_2 = value
                    else:
                        ey_3 = value
            else:
                if i < 6:
                    if i < 5:
                        ey_4 = value
                    else:
                        ey_5 = value
                else:
                    if i < 7:
                        ey_6 = value
                    else:
                        ey_7 = value
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        ey_8 = value
                    else:
                        ey_9 = value
                else:
                    if i < 11:
                        ey_10 = value
                    else:
                        ey_11 = value
            else:
                if i < 14:
                    if i < 13:
                        ey_12 = value
                    else:
                        ey_13 = value
                else:
                    if i < 15:
                        ey_14 = value
                    else:
                        ey_15 = value
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        ey_16 = value
                    else:
                        ey_17 = value
                else:
                    if i < 19:
                        ey_18 = value
                    else:
                        ey_19 = value
            else:
                if i < 22:
                    if i < 21:
                        ey_20 = value
                    else:
                        ey_21 = value
                else:
                    if i < 23:
                        ey_22 = value
                    else:
                        ey_23 = value
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        ey_24 = value
                    else:
                        ey_25 = value
                else:
                    if i < 27:
                        ey_26 = value
                    else:
                        ey_27 = value
            else:
                if i < 30:
                    if i < 29:
                        ey_28 = value
                    else:
                        ey_29 = value
                else:
                    if i < 31:
                        ey_30 = value
                    else:
                        ey_31 = value

ev_0 = 0
ev_1 = 0
ev_2 = 0
ev_3 = 0
ev_4 = 0
ev_5 = 0
ev_6 = 0
ev_7 = 0
ev_8 = 0
ev_9 = 0
ev_10 = 0
ev_11 = 0
ev_12 = 0
ev_13 = 0
ev_14 = 0
ev_15 = 0
ev_16 = 0
ev_17 = 0
ev_18 = 0
ev_19 = 0
ev_20 = 0
ev_21 = 0
ev_22 = 0
ev_23 = 0
ev_24 = 0
ev_25 = 0
ev_26 = 0
ev_27 = 0
ev_28 = 0
ev_29 = 0
ev_30 = 0
ev_31 = 0

def ev_get(i):
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        return ev_0
                    else:
                        return ev_1
                else:
                    if i < 3:
                        return ev_2
                    else:
                        return ev_3
            else:
                if i < 6:
                    if i < 5:
                        return ev_4
                    else:
                        return ev_5
                else:
                    if i < 7:
                        return ev_6
                    else:
                        return ev_7
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        return ev_8
                    else:
                        return ev_9
                else:
                    if i < 11:
                        return ev_10
                    else:
                        return ev_11
            else:
                if i < 14:
                    if i < 13:
                        return ev_12
                    else:
                        return ev_13
                else:
                    if i < 15:
                        return ev_14
                    else:
                        return ev_15
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        return ev_16
                    else:
                        return ev_17
                else:
                    if i < 19:
                        return ev_18
                    else:
                        return ev_19
            else:
                if i < 22:
                    if i < 21:
                        return ev_20
                    else:
                        return ev_21
                else:
                    if i < 23:
                        return ev_22
                    else:
                        return ev_23
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        return ev_24
                    else:
                        return ev_25
                else:
                    if i < 27:
                        return ev_26
                    else:
                        return ev_27
            else:
                if i < 30:
                    if i < 29:
                        return ev_28
                    else:
                        return ev_29
                else:
                    if i < 31:
                        return ev_30
                    else:
                        return ev_31

def ev_set(i, value):
    global ev_0, ev_1, ev_2, ev_3, ev_4, ev_5, ev_6, ev_7, ev_8, ev_9, ev_10, ev_11, ev_12, ev_13, ev_14, ev_15, ev_16, ev_17, ev_18, ev_19, ev_20, ev_21, ev_22, ev_23, ev_24, ev_25, ev_26, ev_27, ev_28, ev_29, ev_30, ev_31
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        ev_0 = value
                    else:
                        ev_1 = value
                else:
                    if i < 3:
                        ev_2 = value
                    else:
                        ev_3 = value
            else:
                if i < 6:
                    if i < 5:
                        ev_4 = value
                    else:
                        ev_5 = value
                else:
                    if i < 7:
                        ev_6 = value
                    else:
                        ev_7 = value
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        ev_8 = value
                    else:
                        ev_9 = value
                else:
                    if i < 11:
                        ev_10 = value
                    else:
                        ev_11 = value
            else:
                if i < 14:
                    if i < 13:
                        ev_12 = value
                    else:
                        ev_13 = value
                else:
                    if i < 15:
                        ev_14 = value
                    else:
                        ev_15 = value
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        ev_16 = value
                    else:
                        ev_17 = value
                else:
                    if i < 19:
                        ev_18 = value
                    else:
                        ev_19 = value
            else:
                if i < 22:
                    if i < 21:
                        ev_20 = value
                    else:
                        ev_21 = value
                else:
                    if i < 23:
                        ev_22 = value
                    else:
                        ev_23 = value
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        ev_24 = value
                    else:
                        ev_25 = value
                else:
                    if i < 27:
                        ev_26 = value
                    else:
                        ev_27 = value
            else:
                if i < 30:
                    if i < 29:
                        ev_28 = value
                    else:
                        ev_29 = value
                else:
                    if i < 31:
                        ev_30 = value
                    else:
                        ev_31 = value

et_0 = 0
et_1 = 0
et_2 = 0
et_3 = 0
et_4 = 0
et_5 = 0
et_6 = 0
et_7 = 0
et_8 = 0
et_9 = 0
et_10 = 0
et_11 = 0
et_12 = 0
et_13 = 0
et_14 = 0
et_15 = 0
et_16 = 0
et_17 = 0
et_18 = 0
et_19 = 0
et_20 = 0
et_21 = 0
et_22 = 0
et_23 = 0
et_24 = 0
et_25 = 0
et_26 = 0
et_27 = 0
et_28 = 0
et_29 = 0
et_30 = 0
et_31 = 0

def et_get(i):
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        return et_0
                    else:
                        return et_1
                else:
                    if i < 3:
                        return et_2
                    else:
                        return et_3
            else:
                if i < 6:
                    if i < 5:
                        return et_4
                    else:
                        return et_5
                else:
                    if i < 7:
                        return et_6
                    else:
                        return et_7
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        return et_8
                    else:
                        return et_9
                else:
                    if i < 11:
                        return et_10
                    else:
                        return et_11
            else:
                if i < 14:
                    if i < 13:
                        return et_12
                    else:
                        return et_13
                else:
                    if i < 15:
                        return et_14
                    else:
                        return et_15
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        return et_16
                    else:
                        return et_17
                else:
                    if i < 19:
                        return et_18
                    else:
                        return et_19
            else:
                if i < 22:
                    if i < 21:
                        return et_20
                    else:
                        return et_21
                else:
                    if i < 23:
                        return et_22
                    else:
                        return et_23
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        return et_24
                    else:
                        return et_25
                else:
                    if i < 27:
                        return et_26
                    else:
                        return et_27
            else:
                if i < 30:
                    if i < 29:
                        return et_28
                    else:
                        return et_29
                else:
                    if i < 31:
                        return et_30
                    else:
                        return et_31

def et_set(i, value):
    global et_0, et_1, et_2, et_3, et_4, et_5, et_6, et_7, et_8, et_9, et_10, et_11, et_12, et_13, et_14, et_15, et_16, et_17, et_18, et_19, et_20, et_21, et_22, et_23, et_24, et_25, et_26, et_27, et_28, et_29, et_30, et_31
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        et_0 = value
                    else:
                        et_1 = value
                else:
                    if i < 3:
                        et_2 = value
                    else:
                        et_3 = value
            else:
                if i < 6:
                    if i < 5:
                        et_4 = value
                    else:
                        et_5 = value
                else:
                    if i < 7:
                        et_6 = value
                    else:
                        et_7 = value
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        et_8 = value
                    else:
                        et_9 = value
                else:
                    if i < 11:
                        et_10 = value
                    else:
                        et_11 = value
            else:
                if i < 14:
                    if i < 13:
                        et_12 = value
                    else:
                        et_13 = value
                else:
                    if i < 15:
                        et_14 = value
                    else:
                        et_15 = value
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        et_16 = value
                    else:
                        et_17 = value
                else:
                    if i < 19:
                        et_18 = value
                    else:
                        et_19 = value
            else:
                if i < 22:
                    if i < 21:
                        et_20 = value
                    else:
                        et_21 = value
                else:
                    if i < 23:
                        et_22 = value
                    else:
                        et_23 = value
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        et_24 = value
                    else:
                        et_25 = value
                else:
                    if i < 27:
                        et_26 = value
                    else:
                        et_27 = value
            else:
                if i < 30:
                    if i < 29:
                        et_28 = value
                    else:
                        et_29 = value
                else:
                    if i < 31:
                        et_30 = value
                    else:
                        et_31 = value

es_0 = 0
es_1 = 0
es_2 = 0
es_3 = 0
es_4 = 0
es_5 = 0
es_6 = 0
es_7 = 0
es_8 = 0
es_9 = 0
es_10 = 0
es_11 = 0
es_12 = 0
es_13 = 0
es_14 = 0
es_15 = 0
es_16 = 0
es_17 = 0
es_18 = 0
es_19 = 0
es_20 = 0
es_21 = 0
es_22 = 0
es_23 = 0
es_24 = 0
es_25 = 0
es_26 = 0
es_27 = 0
es_28 = 0
es_29 = 0
es_30 = 0
es_31 = 0

def es_get(i):
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        return es_0
                    else:
                        return es_1
                else:
                    if i < 3:
                        return es_2
                    else:
                        return es_3
            else:
                if i < 6:
                    if i < 5:
                        return es_4
                    else:
                        return es_5
                else:
                    if i < 7:
                        return es_6
                    else:
                        return es_7
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        return es_8
                    else:
                        return es_9
                else:
                    if i < 11:
                        return es_10
                    else:
                        return es_11
            else:
                if i < 14:
                    if i < 13:
                        return es_12
                    else:
                        return es_13
                else:
                    if i < 15:
                        return es_14
                    else:
                        return es_15
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        return es_16
                    else:
                        return es_17
                else:
                    if i < 19:
                        return es_18
                    else:
                        return es_19
            else:
                if i < 22:
                    if i < 21:
                        return es_20
                    else:
                        return es_21
                else:
                    if i < 23:
                        return es_22
                    else:
                        return es_23
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        return es_24
                    else:
                        return es_25
                else:
                    if i < 27:
                        return es_26
                    else:
                        return es_27
            else:
                if i < 30:
                    if i < 29:
                        return es_28
                    else:
                        return es_29
                else:
                    if i < 31:
                        return es_30
                    else:
                        return es_31

def es_set(i, value):
    global es_0, es_1, es_2, es_3, es_4, es_5, es_6, es_7, es_8, es_9, es_10, es_11, es_12, es_13, es_14, es_15, es_16, es_17, es_18, es_19, es_20, es_21, es_22, es_23, es_24, es_25, es_26, es_27, es_28, es_29, es_30, es_31
    if i < 16:
        if i < 8:
            if i < 4:
                if i < 2:
                    if i < 1:
                        es_0 = value
                    else:
                        es_1 = value
                else:
                    if i < 3:
                        es_2 = value
                    else:
                        es_3 = value
            else:
                if i < 6:
                    if i < 5:
                        es_4 = value
                    else:
                        es_5 = value
                else:
                    if i < 7:
                        es_6 = value
                    else:
                        es_7 = value
        else:
            if i < 12:
                if i < 10:
                    if i < 9:
                        es_8 = value
                    else:
                        es_9 = value
                else:
                    if i < 11:
                        es_10 = value
                    else:
                        es_11 = value
            else:
                if i < 14:
                    if i < 13:
                        es_12 = value
                    else:
                        es_13 = value
                else:
                    if i < 15:
                        es_14 = value
                    else:
                        es_15 = value
    else:
        if i < 24:
            if i < 20:
                if i < 18:
                    if i < 17:
                        es_16 = value
                    else:
                        es_17 = value
                else:
                    if i < 19:
                        es_18 = value
                    else:
                        es_19 = value
            else:
                if i < 22:
                    if i < 21:
                        es_20 = value
                    else:
                        es_21 = value
                else:
                    if i < 23:
                        es_22 = value
                    else:
                        es_23 = value
        else:
            if i < 28:
                if i < 26:
                    if i < 25:
                        es_24 = value
                    else:
                        es_25 = value
                else:
                    if i < 27:
                        es_26 = value
                    else:
                        es_27 = value
            else:
                if i < 30:
                    if i < 29:
                        es_28 = value
                    else:
                        es_29 = value
                else:
                    if i < 31:
                        es_30 = value
                    else:
                        es_31 = value

p16_0 = 0
p16_1 = 0
p16_2 = 0
p16_3 = 0
p16_4 = 0
p16_5 = 0
p16_6 = 0
p16_7 = 0
p16_8 = 0
p16_9 = 0
p16_10 = 0
p16_11 = 0
p16_12 = 0
p16_13 = 0
p16_14 = 0

def p16_get(i):
    if i < 7:
        if i < 3:
            if i < 1:
                return p16_0
            else:
                if i < 2:
                    return p16_1
                else:
                    return p16_2
        else:
            if i < 5:
                if i < 4:
                    return p16_3
                else:
                    return p16_4
            else:
                if i < 6:
                    return p16_5
                else:
                    return p16_6
    else:
        if i < 11:
            if i < 9:
                if i < 8:
                    return p16_7
                else:
                    return p16_8
            else:
                if i < 10:
                    return p16_9
                else:
                    return p16_10
        else:
            if i < 13:
                if i < 12:
                    return p16_11
                else:
                    return p16_12
            else:
                if i < 14:
                    return p16_13
                else:
                    return p16_14

def p16_set(i, value):
    global p16_0, p16_1, p16_2, p16_3, p16_4, p16_5, p16_6, p16_7, p16_8, p16_9, p16_10, p16_11, p16_12, p16_13, p16_14
    if i < 7:
        if i < 3:
            if i < 1:
                p16_0 = value
            else:
                if i < 2:
                    p16_1 = value
                else:
                    p16_2 = value
        else:
            if i < 5:
                if i < 4:
                    p16_3 = value
                else:
                    p16_4 = value
            else:
                if i < 6:
                    p16_5 = value
                else:
                    p16_6 = value
    else:
        if i < 11:
            if i < 9:
                if i < 8:
                    p16_7 = value
                else:
                    p16_8 = value
            else:
                if i < 10:
                    p16_9 = value
                else:
                    p16_10 = value
        else:
            if i < 13:
                if i < 12:
                    p16_11 = value
                else:
                    p16_12 = value
            else:
                if i < 14:
                    p16_13 = value
                else:
                    p16_14 = value


# Tiles: 1 ground, 2 brick, 3 bit box, 4 empty box, 5 bit, 6 spikes, 7 goal,
# 8 bug, 9 spiky bug, 10 stone, 11 shield box, 12 flying bug, 13 plank,
# 14 spring, 15 checkpoint

LEVELS = 3
PW = 160
PH = 224

mode = 0        # 0 title, 1 intro, 2 playing, 3 dying, 4 cleared, 5 game over, 6 won
timer = 0
frame = 0
paused = 0
level = 1
lives = 3
score = 0
best = 0
bits = 0
clock = 0
px = 0
py = 0
vx = 0
vy = 0
face = 0
ground = 0
coyote = 0
buffer = 0
rising = 0
shield = 0
safe = 0
chain = 0
start_c = 2
start_r = 12
goal_c = 150
goal_r = 12
enemies = 0
cam = 0
k_left = 0
k_right = 0
k_jump = 0
k_start = 0
k_pause = 0
hit_jump = 0
hit_start = 0
hit_pause = 0
bump_c = 0
bump_r = 0
bump_t = 0
pop_x = 0
pop_y = 0
pop_t = 0
pop_kind = 0
beat = 0

def define_sprites():
    print("COLOR 1 #1b1f3b")
    print("COLOR 2 #f4f4f4")
    print("COLOR 3 #2ec4b6")
    print("COLOR 4 #1a8a80")
    print("COLOR 5 #ffbf3f")
    print("COLOR 6 #d9822b")
    print("COLOR 7 #e5484d")
    print("COLOR 8 #8f2d3a")
    print("COLOR 13 #8d99ae")
    print("COLOR 14 #565f7a")
    print("SPRITE 1 16 16")
    print(".......55.......")
    print(".......11.......")
    print("...1111111111...")
    print("..133333333331..")
    print("..133311111111..")
    print("..133112211221..")
    print("..133112211221..")
    print("..133311111111..")
    print("..143333333341..")
    print("...1111111111...")
    print("....13355331....")
    print("...1133553311...")
    print("...1.133331.1...")
    print("....14444441....")
    print("....144..441....")
    print("....111..111....")
    print("SPRITE 2 16 16")
    print(".......55.......")
    print(".......11.......")
    print("...1111111111...")
    print("..133333333331..")
    print("..133311111111..")
    print("..133112211221..")
    print("..133112211221..")
    print("..133311111111..")
    print("..143333333341..")
    print("...1111111111...")
    print("....13355331....")
    print("..11335533111...")
    print("..1.13333311....")
    print("...144444441....")
    print("..1441..1441....")
    print("..111....111....")
    print("SPRITE 3 16 16")
    print(".......55.......")
    print(".......11.......")
    print("...1111111111...")
    print("..133333333331..")
    print("..133311111111..")
    print("..133112211221..")
    print("..133112211221..")
    print("..133311111111..")
    print("..143333333341..")
    print("...1111111111...")
    print("....13355331....")
    print("...113355331....")
    print("....13333311....")
    print("....1444441.....")
    print(".....14441......")
    print(".....11111......")
    print("SPRITE 4 16 16")
    print(".......55.......")
    print(".......11.......")
    print("...1111111111...")
    print("..133333333331..")
    print("..133311111111..")
    print("..133112211221..")
    print("..133112211221..")
    print("..133311111111..")
    print("..143333333341..")
    print("...1111111111...")
    print(".1..13355331..1.")
    print("..1113355331111.")
    print("....13333331....")
    print("...1444114441...")
    print("...144....441...")
    print("...11......11...")
    print("SPRITE 5 16 16")
    print(".......77.......")
    print(".......11.......")
    print("...1111111111...")
    print("..133333333331..")
    print("..111111111111..")
    print("..117171171711..")
    print("..111711117111..")
    print("..117171171711..")
    print("..111111111111..")
    print(".1.1444444441.1.")
    print("..1113377331111.")
    print("....13377331....")
    print("....13333331....")
    print("...1444444441...")
    print("...144....441...")
    print("...11......11...")
    print("SPRITE 6 16 16")
    print(".....555555.....")
    print("...55......55...")
    print("..5..........5..")
    print(".5............5.")
    print(".5............5.")
    print("5..............5")
    print("5..............5")
    print("5..............5")
    print("5..............5")
    print("5..............5")
    print("5..............5")
    print(".5............5.")
    print(".5............5.")
    print("..5..........5..")
    print("...55......55...")
    print(".....555555.....")
    print("SPRITE 20 16 16")
    print("................")
    print("................")
    print("......1111......")
    print(".....155551.....")
    print("....15555551....")
    print("....15222251....")
    print("....15255251....")
    print("....15255251....")
    print("....15255251....")
    print("....15255251....")
    print("....15222251....")
    print("....15555551....")
    print(".....166661.....")
    print("......1111......")
    print("................")
    print("................")
    print("SPRITE 21 16 16")
    print("................")
    print("................")
    print(".......11.......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1551......")
    print("......1661......")
    print(".......11.......")
    print("................")
    print("................")
    print("SPRITE 22 16 16")
    print(".......11.......")
    print("......1dd1......")
    print(".....1deed1.....")
    print(".....1deed1.....")
    print("......1dd1......")
    print(".......11.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".....111d11.....")
    print("....1dddddd1....")
    print("...1dddddddd1...")
    print("...1111111111...")
    print("SPRITE 23 16 16")
    print("......1111......")
    print(".....133331.....")
    print("....13322331....")
    print("....13322331....")
    print(".....133331.....")
    print("......1111......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".......1d.......")
    print(".....111d11.....")
    print("....13333331....")
    print("...1333333331...")
    print("...1111111111...")
    print("SPRITE 24 20 14")
    print("11111111111111......")
    print("13333333333333111111")
    print("13333223333333333331")
    print("13332332333323333331")
    print("13332332333223333331")
    print("13332332333323333331")
    print("13332332333323333331")
    print("13332332333323333331")
    print("13333223333222333331")
    print("13333333333333333331")
    print("14444433333333333331")
    print("11111144444444444441")
    print("......11111111111111")
    print("....................")
    print("SPRITE 25 20 14")
    print("......11111111......")
    print("111111333333331.....")
    print("13333333333333311111")
    print("13333223333333333331")
    print("13332332333323333331")
    print("13332332333223333331")
    print("13332332333323333331")
    print("13332332333323333331")
    print("13333223333323333331")
    print("13333333333222333331")
    print("13333333333333333331")
    print("14444444333333444441")
    print("11111111444444111111")
    print("........111111......")
    print("SPRITE 26 16 16")
    print("................")
    print("................")
    print(".......11.......")
    print("..11111dd11111..")
    print("..133333333331..")
    print("..132233332231..")
    print("..132333333231..")
    print("..133333333331..")
    print("..133333333331..")
    print("..133333333331..")
    print("...1433333341...")
    print("...1443333441...")
    print("....14433441....")
    print(".....144441.....")
    print("......1111......")
    print("................")
    print("SPRITE 27 16 16")
    print("................")
    print("................")
    print(".......55.......")
    print(".......11.......")
    print("..111111111111..")
    print(".13333333333331.")
    print(".13311111111331.")
    print(".13112211221131.")
    print(".13112211221131.")
    print(".13311111111331.")
    print(".14333333333341.")
    print("..111111111111..")
    print("................")
    print("................")
    print("................")
    print("................")
    print("SPRITE 30 16 16")
    print("................")
    print("...1........1...")
    print("....1......1....")
    print(".....1....1.....")
    print(".....111111.....")
    print("...1177777711...")
    print("..177777777771..")
    print(".17722177122771.")
    print(".17721177112771.")
    print("1777221771227771")
    print("1777777777777771")
    print("1887777777777881")
    print(".18888888888881.")
    print("..111111111111..")
    print("..1..1....1..1..")
    print(".11.11....11.11.")
    print("SPRITE 31 16 16")
    print("................")
    print("...1........1...")
    print("....1......1....")
    print(".....1....1.....")
    print(".....111111.....")
    print("...1177777711...")
    print("..177777777771..")
    print(".17722177122771.")
    print(".17721177112771.")
    print("1777221771227771")
    print("1777777777777771")
    print("1887777777777881")
    print(".18888888888881.")
    print("..111111111111..")
    print("...1..1..1..1...")
    print("..11.11..11.11..")
    print("SPRITE 32 16 16")
    print(".......22.......")
    print("...2..1221..2...")
    print("...22.1221.22...")
    print(".2.1221221221.2.")
    print(".22126666662122.")
    print("..126666666621..")
    print(".21666666666612.")
    print("2266666666666622")
    print(".16666666666661.")
    print("1662216666122661")
    print("1662116666112661")
    print("1666666666666661")
    print(".15555555555551.")
    print("..111111111111..")
    print("..1..1....1..1..")
    print(".11.11....11.11.")
    print("SPRITE 33 16 16")
    print(".......22.......")
    print("...2..1221..2...")
    print("...22.1221.22...")
    print(".2.1221221221.2.")
    print(".22126666662122.")
    print("..126666666621..")
    print(".21666666666612.")
    print("2266666666666622")
    print(".16666666666661.")
    print("1662216666122661")
    print("1662116666112661")
    print("1666666666666661")
    print(".15555555555551.")
    print("..111111111111..")
    print("...1..1..1..1...")
    print("..11.11..11.11..")
    print("SPRITE 34 16 16")
    print(".222........222.")
    print("1222d......d2221")
    print("12222d....d22221")
    print(".12222d..d22221.")
    print("..122221122221..")
    print("...1115555111...")
    print("....15555551....")
    print("...1555555551...")
    print("...1522112251...")
    print("...1521111251...")
    print("...1555555551...")
    print("...1111111111...")
    print("...1555555551...")
    print("....11111111....")
    print(".....155551.....")
    print("......1111......")
    print("SPRITE 35 16 16")
    print("................")
    print("................")
    print("................")
    print("................")
    print("......1111......")
    print("....11555511....")
    print(".11115555551111.")
    print("1222555555552221")
    print("2222d221122d2222")
    print("222dd211112dd222")
    print(".11d55555555d11.")
    print("...1111111111...")
    print("...1555555551...")
    print("....11111111....")
    print(".....155551.....")
    print("......1111......")
    print("SPRITE 36 16 16")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("...1111111111...")
    print(".11777777777711.")
    print("1771717777171771")
    print("1888888888888881")
    print("1111111111111111")
    print("SPRITE 40 16 16")
    print("bbbbbbbbbbbbbbbb")
    print("bbbbbbbbbbbbbbbb")
    print("bbbbbbbbbbbbbbbb")
    print("bcbbbccbbbbcbbbb")
    print("ccbbccccbbccbbcc")
    print("9ccbc99ccbc9ccc9")
    print("999c9999cc999999")
    print("9999999999999999")
    print("99aaa99999999a99")
    print("99a9a99999999a99")
    print("99aaaaaaa9999a99")
    print("99999999a999aaa9")
    print("99999999a999a9a9")
    print("999a9999aaaaaaa9")
    print("999a999999999999")
    print("999a999999999999")
    print("SPRITE 41 16 16")
    print("999a999999999999")
    print("999a999999999999")
    print("9aaaaa9999999999")
    print("9a999a999aaa9999")
    print("9a999aaaaa9a9999")
    print("9aaaaa999aaa9999")
    print("999a999999999999")
    print("999a999999999999")
    print("999aaaaaa9999999")
    print("99999999a9999999")
    print("9aaa9999a9999999")
    print("9a9aaaaaa9999a99")
    print("9aaa9999999aaaaa")
    print("999999999999a999")
    print("9999999999999999")
    print("999a999999999999")
    print("SPRITE 42 16 16")
    print("666666616666666e")
    print("6555566165555661")
    print("6666666166666661")
    print("6666688166666881")
    print("1111111111111111")
    print("6661666666616666")
    print("6661655566616555")
    print("6661666666616666")
    print("6881666688816666")
    print("1111111111111111")
    print("6666666166666661")
    print("6555566165555661")
    print("6666666166666661")
    print("6666688166666881")
    print("1111111111111111")
    print("1111111111111111")
    print("SPRITE 43 16 16")
    print(".11111111111111.")
    print("1555555555555551")
    print("1515555555555151")
    print("1555511111155551")
    print("1555122222215551")
    print("1555122222215551")
    print("1555122222215551")
    print("1555511221155551")
    print("1555551221555551")
    print("1555551221555551")
    print("1555551221555551")
    print("1555551111555551")
    print("1555555555555551")
    print("1516666666666151")
    print("1666666666666661")
    print(".11111111111111.")
    print("SPRITE 44 16 16")
    print(".11111111111111.")
    print("1dddddddddddddd1")
    print("1d1dddddddddd1d1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1dddddddddddddd1")
    print("1d1eeeeeeeeee1d1")
    print("1eeeeeeeeeeeeee1")
    print(".11111111111111.")
    print("SPRITE 46 16 16")
    print("................")
    print("................")
    print("................")
    print("................")
    print("...1........1...")
    print("...1...11...1...")
    print("..121..11..121..")
    print("..12d112211d21..")
    print("..12d112211d21..")
    print(".12dd12dd21dd21.")
    print(".12dd12dd21dd21.")
    print(".12dde2dd2edd21.")
    print("12ddde2dd2eddd21")
    print("12dddeddddeddd21")
    print("1eeeeeeeeeeeeee1")
    print("1111111111111111")
    print("SPRITE 47 16 16")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("......1dd1......")
    print("...1111111111...")
    print("..1dddddddddd1..")
    print("..1dddddddddd1..")
    print("..1eeeeeeeeee1..")
    print(".11111111111111.")
    print("1dddddddddddddd1")
    print("1eeeeeeeeeeeeee1")
    print("1111111111111111")
    print("SPRITE 50 16 16")
    print("2222222222222221")
    print("2dddddddddddddde")
    print("2dddddddddddddee")
    print("2ddeedddddeeddee")
    print("2ddeedddddeeddee")
    print("2dddddddddddddee")
    print("2dddddddddddddee")
    print("2dddddddddddddee")
    print("2dddddddddddddee")
    print("2dddddddddddddee")
    print("2dddddddddddddee")
    print("2ddeedddddeeddee")
    print("2ddeedddddeeddee")
    print("2dddddddddddddee")
    print("2eeeeeeeeeeeeeee")
    print("1eeeeeeeeeeeeeee")
    print("SPRITE 53 16 16")
    print("1111111111111111")
    print("bbbbbbbbbbbbbbbb")
    print("cccccccccccccccc")
    print("1ccc11111111ccc1")
    print("11111......11111")
    print(".1............1.")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("................")
    print("SPRITE 54 16 16")
    print(".11111111111111.")
    print("1777777777777771")
    print("1777777777777771")
    print(".11111111111111.")
    print("...1222222221...")
    print("...1dddddddd1...")
    print("....11111111....")
    print("...1222222221...")
    print("...1dddddddd1...")
    print("....11111111....")
    print("...1222222221...")
    print("...1dddddddd1...")
    print(".11111111111111.")
    print("1eeeeeeeeeeeeee1")
    print("1eeeeeeeeeeeeee1")
    print("1111111111111111")

def load_columns(number):
    global col_0, col_1, col_2, col_3, col_4, col_5, col_6, col_7, col_8, col_9, col_10, col_11, col_12, col_13, col_14, col_15, col_16, col_17, col_18, col_19, col_20, col_21, col_22, col_23, col_24, col_25, col_26, col_27, col_28, col_29, col_30, col_31, col_32, col_33, col_34, col_35, col_36, col_37, col_38, col_39, col_40, col_41, col_42, col_43, col_44, col_45, col_46, col_47, col_48, col_49, col_50, col_51, col_52, col_53, col_54, col_55, col_56, col_57, col_58, col_59, col_60, col_61, col_62, col_63, col_64, col_65, col_66, col_67, col_68, col_69, col_70, col_71, col_72, col_73, col_74, col_75, col_76, col_77, col_78, col_79, col_80, col_81, col_82, col_83, col_84, col_85, col_86, col_87, col_88, col_89, col_90, col_91, col_92, col_93, col_94, col_95, col_96, col_97, col_98, col_99, col_100, col_101, col_102, col_103, col_104, col_105, col_106, col_107, col_108, col_109, col_110, col_111, col_112, col_113, col_114, col_115, col_116, col_117, col_118, col_119, col_120, col_121, col_122, col_123, col_124, col_125, col_126, col_127, col_128, col_129, col_130, col_131, col_132, col_133, col_134, col_135, col_136, col_137, col_138, col_139, col_140, col_141, col_142, col_143, col_144, col_145, col_146, col_147, col_148, col_149, col_150, col_151, col_152, col_153, col_154, col_155, col_156, col_157, col_158, col_159
    if number == 1:
        col_0 = 76561193665298432
        col_1 = 76561193665298432
        col_2 = 76561193665298432
        col_3 = 76561193665298432
        col_4 = 76561193665298432
        col_5 = 76561193665298432
        col_6 = 76561193665298432
        col_7 = 76561193665298432
        col_8 = 76561193665298432
        col_9 = 76561193665298432
        col_10 = 76561193665298432
        col_11 = 76561193665298432
        col_12 = 76561399823728640
        col_13 = 76561193665298432
        col_14 = 76561193665298432
        col_15 = 76561193665298432
        col_16 = 76561331104251904
        col_17 = 76561399823728640
        col_18 = 76561331107397632
        col_19 = 76561949579542528
        col_20 = 76561331104251904
        col_21 = 76561193665298432
        col_22 = 78812993478983680
        col_23 = 76561193665298432
        col_24 = 76561193665298432
        col_25 = 76561193665298432
        col_26 = 79375943432404992
        col_27 = 76561193665298432
        col_28 = 76561193665298432
        col_29 = 21474836480
        col_30 = 21474836480
        col_31 = 21474836480
        col_32 = 76561193665298432
        col_33 = 76561193665298432
        col_34 = 76561193665298432
        col_35 = 78812993478983680
        col_36 = 76561537262682112
        col_37 = 76561537262682112
        col_38 = 78813337076367360
        col_39 = 76561193665298432
        col_40 = 76561193665298432
        col_41 = 76561193665298432
        col_42 = 79381440990543872
        col_43 = 79381440990543872
        col_44 = 76561193665298432
        col_45 = 76561193665298432
        col_46 = 79552208890232832
        col_47 = 79552208890232832
        col_48 = 76561193665298432
        col_49 = 76561193665298432
        col_50 = 76561193665298432
        col_51 = 76561537262682112
        col_52 = 0
        col_53 = 21474836480
        col_54 = 0
        col_55 = 76561537262682112
        col_56 = 76561193665298432
        col_57 = 76561193665298432
        col_58 = 76561331109494784
        col_59 = 78813130923180032
        col_60 = 76561399828971520
        col_61 = 76561331109494784
        col_62 = 76561331109494784
        col_63 = 78812993478983680
        col_64 = 76561193665298432
        col_65 = 76561193665298432
        col_66 = 76561193665298432
        col_67 = 78250387122946048
        col_68 = 78250387122946048
        col_69 = 76561193665298432
        col_70 = 76561193665298432
        col_71 = 76561193665298432
        col_72 = 80783318315958272
        col_73 = 76561193665298432
        col_74 = 76561193665298432
        col_75 = 76561193665298432
        col_76 = 0
        col_77 = 229042015961088
        col_78 = 229042015961088
        col_79 = 229042015961088
        col_80 = 0
        col_81 = 14315125997568
        col_82 = 14315125997568
        col_83 = 0
        col_84 = 76561193665298432
        col_85 = 76561193665298432
        col_86 = 76561193665298432
        col_87 = 79094468455694336
        col_88 = 76561193665298432
        col_89 = 76561193665298432
        col_90 = 76561193665298432
        col_91 = 76561399823728640
        col_92 = 76561331104251904
        col_93 = 76561399823728640
        col_94 = 76561193665298432
        col_95 = 76561193665298432
        col_96 = 76561193665298432
        col_97 = 80501843344490496
        col_98 = 76561193665298432
        col_99 = 76561193888645120
        col_100 = 78812993702330368
        col_101 = 76561193888645120
        col_102 = 76561193888645120
        col_103 = 76561193888645120
        col_104 = 78812993702330368
        col_105 = 76561193665298432
        col_106 = 76561193665298432
        col_107 = 76561193665298432
        col_108 = 76561193665298432
        col_109 = 343597383680
        col_110 = 343597383680
        col_111 = 343597383680
        col_112 = 76561193665298432
        col_113 = 76561193665298432
        col_114 = 76561193665298432
        col_115 = 76561245204905984
        col_116 = 76561193665298432
        col_117 = 76561193665298432
        col_118 = 76561193665298432
        col_119 = 78250043525562368
        col_120 = 76561193665298432
        col_121 = 76561193665298432
        col_122 = 76561331104251904
        col_123 = 76561949579542528
        col_124 = 76561331104251904
        col_125 = 76561193665298432
        col_126 = 78812993478983680
        col_127 = 76561193665298432
        col_128 = 78812993478983680
        col_129 = 76561193665298432
        col_130 = 76561193665298432
        col_131 = 76561193665298432
        col_132 = 76561193665298432
        col_133 = 79375943432404992
        col_134 = 79551865292849152
        col_135 = 79562860409126912
        col_136 = 79563547603894272
        col_137 = 79563547603894272
        col_138 = 76561193665298432
        col_139 = 76561193665298432
        col_140 = 76561215140134912
        col_141 = 76561215140134912
        col_142 = 76561215140134912
        col_143 = 76561193665298432
        col_144 = 76561193665298432
        col_145 = 76561193665298432
        col_146 = 76561193665298432
        col_147 = 76561193665298432
        col_148 = 76561193665298432
        col_149 = 76561193665298432
        col_150 = 78531518502273024
        col_151 = 76561193665298432
        col_152 = 76561193665298432
        col_153 = 76561193665298432
        col_154 = 76561193665298432
        col_155 = 76561193665298432
        col_156 = 76561193665298432
        col_157 = 76561193665298432
        col_158 = 76561193665298432
        col_159 = 76561193665298432
    elif number == 2:
        col_0 = 76561193665298593
        col_1 = 76561193665298593
        col_2 = 76561193665298593
        col_3 = 76561193665298593
        col_4 = 76561193665298593
        col_5 = 76561193665298593
        col_6 = 76561193665298593
        col_7 = 76561193665298593
        col_8 = 76561193665298593
        col_9 = 76561399823728801
        col_10 = 76561949579542689
        col_11 = 76561399823728801
        col_12 = 76561193665298593
        col_13 = 76561193665298593
        col_14 = 79094468455694497
        col_15 = 76561193665298593
        col_16 = 76561193665298593
        col_17 = 76561193665298593
        col_18 = 79551868156160673
        col_19 = 79551868156160673
        col_20 = 76561193665298593
        col_21 = 76561193665298593
        col_22 = 76561193665298593
        col_23 = 78250387122946209
        col_24 = 78250387122946209
        col_25 = 76561193665298593
        col_26 = 76561193665298593
        col_27 = 78812993478983841
        col_28 = 76561193665298593
        col_29 = 76561193665298593
        col_30 = 161
        col_31 = 14315125997729
        col_32 = 14315125997729
        col_33 = 161
        col_34 = 76561193665298593
        col_35 = 76561193665298593
        col_36 = 76561193665298593
        col_37 = 79551865292849313
        col_38 = 79551865292849313
        col_39 = 79551865292849313
        col_40 = 79563569078730913
        col_41 = 79563569078730913
        col_42 = 79563569078730913
        col_43 = 76561193665298593
        col_44 = 76561193665298593
        col_45 = 76561193665298593
        col_46 = 79094468455694497
        col_47 = 76561193665298593
        col_48 = 76561193665298593
        col_49 = 78812993478983841
        col_50 = 76561193665298593
        col_51 = 76561193665298593
        col_52 = 76561193665298593
        col_53 = 161
        col_54 = 229042015961249
        col_55 = 229042015961249
        col_56 = 161
        col_57 = 894695375009
        col_58 = 894695375009
        col_59 = 161
        col_60 = 228698418577569
        col_61 = 228698418577569
        col_62 = 76561193665298593
        col_63 = 76561193665298593
        col_64 = 76561193665298593
        col_65 = 76561245204906145
        col_66 = 76561193665298593
        col_67 = 76561193665298593
        col_68 = 76561331104252065
        col_69 = 76561399823728801
        col_70 = 79094605894647969
        col_71 = 76561399823728801
        col_72 = 76561331104252065
        col_73 = 76561193665298593
        col_74 = 76561193665298593
        col_75 = 80783318315958433
        col_76 = 76561193665298593
        col_77 = 76561193665298593
        col_78 = 76561193665298593
        col_79 = 80501843339247777
        col_80 = 76561193665298593
        col_81 = 76561193665298593
        col_82 = 79563593321808033
        col_83 = 78250089243476129
        col_84 = 78250089243476129
        col_85 = 78250089243476129
        col_86 = 78250089159590049
        col_87 = 78250089293807777
        col_88 = 78250089159590049
        col_89 = 78250089159590049
        col_90 = 79563593237921953
        col_91 = 76561193665298593
        col_92 = 76561193665298593
        col_93 = 76561193665298593
        col_94 = 76561193665298593
        col_95 = 78812993478983841
        col_96 = 76561399823728801
        col_97 = 76561331104252065
        col_98 = 78813199637414049
        col_99 = 76561193665298593
        col_100 = 76561193665298593
        col_101 = 76561193665298593
        col_102 = 21474836641
        col_103 = 21474836641
        col_104 = 21474836641
        col_105 = 76561193665298593
        col_106 = 76561193665298593
        col_107 = 78250043525562529
        col_108 = 76561193665298593
        col_109 = 76561193665298593
        col_110 = 161
        col_111 = 161
        col_112 = 161
        col_113 = 76561193665298593
        col_114 = 76561193665298593
        col_115 = 79094468455694497
        col_116 = 76561193665298593
        col_117 = 76561193665298593
        col_118 = 76561193665298593
        col_119 = 79375989245389473
        col_120 = 79375989245389473
        col_121 = 76561193665298593
        col_122 = 76561193665298593
        col_123 = 76561193665298593
        col_124 = 161
        col_125 = 228698418577569
        col_126 = 228698418577569
        col_127 = 161
        col_128 = 14315125997729
        col_129 = 14315125997729
        col_130 = 3221225633
        col_131 = 228698418577569
        col_132 = 228698418577569
        col_133 = 161
        col_134 = 76561193665298593
        col_135 = 76561193665298593
        col_136 = 76561193665298593
        col_137 = 76561331104252065
        col_138 = 76561949579542689
        col_139 = 76561331104252065
        col_140 = 79094468455694497
        col_141 = 76561193665298593
        col_142 = 76561193665298593
        col_143 = 78812993478983841
        col_144 = 76561193665298593
        col_145 = 76561193665298593
        col_146 = 76561193665298593
        col_147 = 76561193665298593
        col_148 = 76561193665298593
        col_149 = 76561193665298593
        col_150 = 78531518502273185
        col_151 = 76561193665298593
        col_152 = 76561193665298593
        col_153 = 76561193665298593
        col_154 = 76561193665298593
        col_155 = 76561193665298593
        col_156 = 76561193665298593
        col_157 = 76561193665298593
        col_158 = 76561193665298593
        col_159 = 76561193665298593
    else:
        col_0 = 76561193665298432
        col_1 = 76561193665298432
        col_2 = 76561193665298432
        col_3 = 76561193665298432
        col_4 = 76561193665298432
        col_5 = 76561193665298432
        col_6 = 76561193665298432
        col_7 = 76561193665298432
        col_8 = 76561399823728640
        col_9 = 76561331104251904
        col_10 = 76561399823728640
        col_11 = 76561193665298432
        col_12 = 76561193665298432
        col_13 = 76561193665298432
        col_14 = 78812993478983680
        col_15 = 76561193665298432
        col_16 = 76561193665298432
        col_17 = 79094468455694336
        col_18 = 76561193665298432
        col_19 = 76561193665298432
        col_20 = 76561193665298432
        col_21 = 0
        col_22 = 228698418577408
        col_23 = 228698418577408
        col_24 = 0
        col_25 = 0
        col_26 = 894695374848
        col_27 = 894695374848
        col_28 = 201326592
        col_29 = 0
        col_30 = 55918460928
        col_31 = 55918460928
        col_32 = 0
        col_33 = 228698418577408
        col_34 = 228698418577408
        col_35 = 0
        col_36 = 76561193665298432
        col_37 = 76561193665298432
        col_38 = 76561193665298432
        col_39 = 76561949579542528
        col_40 = 76561193665298432
        col_41 = 76561193665298432
        col_42 = 76561193665298432
        col_43 = 78250065000398848
        col_44 = 78250065000398848
        col_45 = 78250065000398848
        col_46 = 76561193665298432
        col_47 = 76561193665298432
        col_48 = 79094468455694336
        col_49 = 76561193665298432
        col_50 = 76561193665298432
        col_51 = 79094468455694336
        col_52 = 76561193665298432
        col_53 = 76561193665298432
        col_54 = 76561193665298432
        col_55 = 21474836480
        col_56 = 21474836480
        col_57 = 21474836480
        col_58 = 21474836480
        col_59 = 76561193665298432
        col_60 = 76561193665298432
        col_61 = 80501843339247616
        col_62 = 76561193665298432
        col_63 = 76561193665298432
        col_64 = 79563593410936832
        col_65 = 79563593410936832
        col_66 = 79563593410936832
        col_67 = 0
        col_68 = 0
        col_69 = 55918460928
        col_70 = 55918460928
        col_71 = 0
        col_72 = 0
        col_73 = 14315125997568
        col_74 = 14315125997568
        col_75 = 0
        col_76 = 0
        col_77 = 76561193665298432
        col_78 = 76561193665298432
        col_79 = 76561193665298432
        col_80 = 80783318315958272
        col_81 = 76561193665298432
        col_82 = 76561193665298432
        col_83 = 76561193665298432
        col_84 = 76561245204905984
        col_85 = 76561193665298432
        col_86 = 76561193665298432
        col_87 = 76561331104251904
        col_88 = 78813199637413888
        col_89 = 76561949579542528
        col_90 = 76561399823728640
        col_91 = 78813130917937152
        col_92 = 76561193665298432
        col_93 = 76561193665298432
        col_94 = 76561193665298432
        col_95 = 79375943432404992
        col_96 = 78264337176723456
        col_97 = 78264337176723456
        col_98 = 78250043525562368
        col_99 = 78250043525562368
        col_100 = 78250938220937216
        col_101 = 78250938220937216
        col_102 = 78250043525562368
        col_103 = 79375943432404992
        col_104 = 76561193665298432
        col_105 = 76561193665298432
        col_106 = 76561193665298432
        col_107 = 0
        col_108 = 234195976716288
        col_109 = 234195976716288
        col_110 = 234195976716288
        col_111 = 0
        col_112 = 893353197568
        col_113 = 893353197568
        col_114 = 893554524160
        col_115 = 0
        col_116 = 3573547008
        col_117 = 3573547008
        col_118 = 0
        col_119 = 893353197568
        col_120 = 893353197568
        col_121 = 3221225472
        col_122 = 228698418577408
        col_123 = 228698418577408
        col_124 = 228698418577408
        col_125 = 0
        col_126 = 0
        col_127 = 76561193665298432
        col_128 = 76561193665298432
        col_129 = 76561193665298432
        col_130 = 79094468455694336
        col_131 = 76561399823728640
        col_132 = 76561399823728640
        col_133 = 78813199637413888
        col_134 = 76561193665298432
        col_135 = 76561193665298432
        col_136 = 0
        col_137 = 0
        col_138 = 0
        col_139 = 76561193665298432
        col_140 = 79375943432404992
        col_141 = 79551865292849152
        col_142 = 79562860409126912
        col_143 = 79563547603894272
        col_144 = 76561193665298432
        col_145 = 76561193665298432
        col_146 = 76561537262682112
        col_147 = 76561537262682112
        col_148 = 76561193665298432
        col_149 = 76561193665298432
        col_150 = 76561193665298432
        col_151 = 78531518502273024
        col_152 = 76561193665298432
        col_153 = 76561193665298432
        col_154 = 76561193665298432
        col_155 = 76561193665298432
        col_156 = 76561193665298432
        col_157 = 76561193665298432
        col_158 = 76561193665298432
        col_159 = 76561193665298432


def note(freq, ms, wave, volume):
    print("NOTE", freq, ms, wave, volume)

def text(x, y, size, color, words):
    print("TEXT", x + size, y + size, size, 1, words)
    print("TEXT", x, y, size, color, words)

def center(y, size, color, words):
    text(208 - len(words) * 3 * size, y, size, color, words)

def tile(c, r):
    if c < 0 or c > 159:
        return 10
    if r < 0 or r > 14:
        return 0
    return col_get(c) // p16_get(r) % 16

def set_tile(c, r, t):
    old = tile(c, r)
    col_set(c, col_get(c) + (t - old) * p16_get(r))

def solid(t):
    return t > 0 and (t < 5 or t == 10 or t == 11)

def theme():
    if level == 1:
        print("COLOR 9 #b5713c")
        print("COLOR 10 #8a4f2a")
        print("COLOR 11 #7ed957")
        print("COLOR 12 #3f9b45")
        print("COLOR 15 #8fd3ff")
        print("COLOR 16 #a9e0c4")
        print("COLOR 17 #79c7a0")
        print("COLOR 18 #ffffff")
    elif level == 2:
        print("COLOR 9 #6b4a8c")
        print("COLOR 10 #4c3168")
        print("COLOR 11 #ff9f5a")
        print("COLOR 12 #c4623a")
        print("COLOR 15 #241a3d")
        print("COLOR 16 #352657")
        print("COLOR 17 #46336f")
        print("COLOR 18 #5a4488")
    else:
        print("COLOR 9 #4a6fa5")
        print("COLOR 10 #34507d")
        print("COLOR 11 #e8f1ff")
        print("COLOR 12 #a9c3e8")
        print("COLOR 15 #ff9e80")
        print("COLOR 16 #f57f86")
        print("COLOR 17 #c95d8b")
        print("COLOR 18 #ffd9c2")

def place_player():
    global px, py, vx, vy, face, ground, coyote, buffer, rising, safe, chain, cam
    px = start_c * 256 + 48
    py = start_r * 256 + 32
    vx = 0
    vy = 0
    face = 0
    ground = 1
    coyote = 0
    buffer = 0
    rising = 0
    safe = 0
    chain = 0
    move_camera()

# Unpacks the level and turns enemy tiles into enemies.
def open_level():
    global enemies, goal_c, goal_r, clock, bump_t, pop_t
    load_columns(level)
    enemies = 0
    bump_t = 0
    pop_t = 0
    clock = 200 * 60
    for c in range(160):
        v = col_get(c)
        r = 0
        while v > 0:
            t = v % 16
            v = v // 16
            if t == 7:
                goal_c = c
                goal_r = r
            elif t == 8 or t == 9 or t == 12:
                set_tile(c, r, 0)
                ex_set(enemies, c * 256)
                ey_set(enemies, r * 256)
                es_set(enemies, 0)
                if t == 8:
                    et_set(enemies, 1)
                    ev_set(enemies, -9)
                elif t == 9:
                    et_set(enemies, 2)
                    ev_set(enemies, -7)
                else:
                    et_set(enemies, 3)
                    ev_set(enemies, 10)
                enemies += 1
            r += 1

def begin_level():
    global mode, timer, start_c, start_r, shield
    start_c = 2
    start_r = 12
    shield = 0
    theme()
    open_level()
    place_player()
    mode = 1
    timer = 110

def move_camera():
    global cam
    cam = px // 16 - 180
    if cam < 0:
        cam = 0
    if cam > 2144:
        cam = 2144

def die():
    global mode, timer, vy, vx, lives, shield
    mode = 3
    timer = 100
    vx = 0
    vy = -80
    shield = 0
    lives -= 1
    note(330, 120, 0, 25)
    note(110, 400, 2, 20)

def hurt():
    global shield, safe
    if safe > 0:
        return 0
    if shield == 1:
        shield = 0
        safe = 100
        note(180, 200, 2, 25)
    else:
        die()
    return 0

def pop(kind, x, y):
    global pop_kind, pop_x, pop_y, pop_t
    pop_kind = kind
    pop_x = x
    pop_y = y
    pop_t = 24

def add_bit():
    global bits, score, lives
    bits += 1
    score += 100
    note(988, 60, 0, 14)
    note(1319, 160, 0, 10)
    if bits >= 50:
        bits -= 50
        lives += 1
        note(784, 500, 1, 30)

def bump(c, r):
    global bump_c, bump_r, bump_t, shield, score
    t = tile(c, r)
    note(140, 70, 0, 18)
    if t == 2:
        set_tile(c, r, 0)
        score += 10
        pop(2, c * 16, r * 16)
        note(90, 140, 3, 25)
    elif t == 3:
        set_tile(c, r, 4)
        add_bit()
        pop(1, c * 16, r * 16 - 16)
    elif t == 11:
        set_tile(c, r, 4)
        shield = 1
        score += 500
        pop(3, c * 16, r * 16 - 16)
        note(523, 90, 1, 30)
        note(1047, 350, 1, 25)
    if t != 2:
        bump_c = c
        bump_r = r
        bump_t = 8

def move_x():
    global px, vx
    px += vx
    r1 = py // 256
    r2 = (py + PH - 1) // 256
    if vx > 0:
        c = (px + PW - 1) // 256
        if solid(tile(c, r1)) or solid(tile(c, r2)):
            px = c * 256 - PW
            vx = 0
    elif vx < 0:
        c = px // 256
        if solid(tile(c, r1)) or solid(tile(c, r2)):
            px = c * 256 + 256
            vx = 0

def move_y():
    global py, vy, ground, coyote, rising, chain
    feet = py + PH
    py += vy
    c1 = px // 256
    c2 = (px + PW - 1) // 256
    ground = 0
    if vy < 0:
        r = py // 256
        a = solid(tile(c1, r))
        b = solid(tile(c2, r))
        if a or b:
            py = r * 256 + 256
            vy = 0
            rising = 0
            c = (px + PW // 2) // 256
            if not solid(tile(c, r)):
                if a:
                    c = c1
                else:
                    c = c2
            bump(c, r)
    else:
        r = (py + PH - 1) // 256
        a = tile(c1, r)
        b = tile(c2, r)
        if solid(a) or solid(b) or (feet <= r * 256 and (a == 13 or b == 13)):
            py = r * 256 - PH
            vy = 0
            ground = 1
            chain = 0
            coyote = 6

def touch(c, r):
    global start_c, start_r, score, vy, rising, chain, ground, coyote
    t = tile(c, r)
    if t == 5:
        set_tile(c, r, 0)
        add_bit()
    elif t == 6:
        if py + PH > r * 256 + 128:
            hurt()
    elif t == 14 and vy >= 0:
        vy = -110
        rising = 2
        chain = 0
        ground = 0
        coyote = 0
        note(400, 60, 1, 30)
        note(800, 200, 1, 25)
    elif t == 15 and start_c != c:
        start_c = c
        start_r = r
        score += 200
        note(659, 100, 1, 30)
        note(880, 300, 1, 25)

def move_player():
    global vx, vy, face, buffer, coyote, rising, safe
    push = k_right - k_left
    if push != 0:
        vx += push * 2
        if vx * push < 0:
            vx += push * 2
        if vx > 32:
            vx = 32
        if vx < -32:
            vx = -32
        face = 0
        if push < 0:
            face = 1
    elif vx > 2:
        vx -= 3
        if vx < 0:
            vx = 0
    elif vx < -2:
        vx += 3
        if vx > 0:
            vx = 0
    else:
        vx = 0
    if hit_jump:
        buffer = 7
    if buffer > 0 and coyote > 0:
        vy = -80
        rising = 1
        buffer = 0
        coyote = 0
        note(260, 70, 0, 16)
        note(520, 110, 1, 22)
    if buffer > 0:
        buffer -= 1
    if coyote > 0:
        coyote -= 1
    if vy >= 0:
        rising = 0
    if rising == 2 or (rising == 1 and k_jump == 1):
        vy += 3
    else:
        vy += 7
    if vy > 72:
        vy = 72
    if safe > 0:
        safe -= 1
    move_x()
    move_y()
    c1 = px // 256
    c2 = (px + PW - 1) // 256
    r1 = py // 256
    r2 = (py + PH - 1) // 256
    touch(c1, r1)
    if c2 != c1:
        touch(c2, r1)
    if r2 != r1:
        touch(c1, r2)
        if c2 != c1:
            touch(c2, r2)

def move_enemies():
    global vy, score, chain, rising
    for i in range(enemies):
        t = et_get(i)
        x = ex_get(i)
        far = x // 16 - cam
        if t > 0 and far > -80 and far < 480:
            y = ey_get(i)
            v = ev_get(i)
            s = es_get(i) + 1
            if t == 4:
                if s > 25:
                    et_set(i, 0)
            elif t == 3:
                y += v
                if s >= 90:
                    s = 0
                    ev_set(i, 0 - v)
                ey_set(i, y)
            else:
                x += v
                r = y // 256
                if v > 0:
                    c = (x + 255) // 256
                else:
                    c = x // 256
                under = tile(c, r + 1)
                if solid(tile(c, r)) or not (solid(under) or under == 13):
                    x -= v
                    ev_set(i, 0 - v)
                ex_set(i, x)
            es_set(i, s)
            if t < 4 and mode == 2 and px + PW > x + 24 and px < x + 232 and py + PH > y + 64 and py < y + 240:
                if t != 2 and vy > 0 and py + PH < y + 190:
                    et_set(i, 4)
                    es_set(i, 0)
                    chain += 1
                    score += 100 * chain
                    vy = -48
                    rising = 0
                    if k_jump:
                        vy = -76
                        rising = 1
                    note(200, 60, 3, 25)
                    note(300 + 90 * chain, 120, 0, 18)
                else:
                    hurt()

def play():
    global clock, mode, timer, score
    move_player()
    if mode == 2:
        move_enemies()
    move_camera()
    clock -= 1
    if mode == 2:
        if py > 3840:
            die()
        elif clock <= 0:
            die()
        elif px // 256 >= goal_c:
            mode = 4
            timer = 200
            score += 1000 + clock // 60 * 10
            note(523, 150, 0, 20)
            note(784, 700, 1, 30)

# ---------------------------------------------------------------- drawing

def draw_background():
    print("CLEAR 15")
    if level == 2:
        shift = cam // 6
        for i in range(24):
            x = (i * 67 - shift) % 440 - 12
            print("RECT", x, i * 53 % 190 + 14, 2, 2, 18)
    else:
        shift = cam // 8 + frame // 12
        for i in range(5):
            x = (i * 97 - shift) % 485 - 48
            y = 34 + i * 37 % 60
            print("RECT", x + 8, y, 22, 6, 18)
            print("RECT", x, y + 6, 42, 7, 18)
    shift = cam // 4
    for i in range(5):
        x = (i * 120 - shift) % 600 - 130
        h = 60 + i * 41 % 50
        for s in range(5):
            print("RECT", x + s * 11, 208 - h * (s + 1) // 5, 118 - s * 22, h, 16)
    shift = cam // 2
    for i in range(7):
        x = (i * 90 - shift) % 630 - 100
        h = 24 + i * 29 % 30
        for s in range(4):
            print("RECT", x + s * 9, 208 - h * (s + 1) // 4, 88 - s * 18, h, 17)
    print("RECT 0 200 416 40 17")

def draw_tiles():
    first = cam // 16
    for k in range(27):
        c = first + k
        if c < 160:
            x = c * 16 - cam
            v = col_get(c)
            r = 0
            above = 0
            while v > 0:
                t = v % 16
                v = v // 16
                y = r * 16
                if t == 1:
                    if above == 1:
                        print("DRAW 41", x, y, 0)
                    else:
                        print("DRAW 40", x, y, 0)
                elif t == 5:
                    if (frame // 10 + c) % 4 == 0:
                        print("DRAW 21", x, y, 0)
                    else:
                        print("DRAW 20", x, y, 0)
                elif t == 7:
                    print("RECT", x + 6, y - 64, 4, 80, 13)
                    print("RECT", x + 6, y - 64, 1, 80, 2)
                    print("DRAW", 24 + frame // 14 % 2, x + 10, y - 64, 0)
                    print("DRAW 47", x, y, 0)
                elif t == 15:
                    if c == start_c:
                        print("DRAW 23", x, y, 0)
                    else:
                        print("DRAW 22", x, y, 0)
                elif t > 0:
                    if bump_t > 0 and c == bump_c and r == bump_r:
                        y -= bump_t // 2
                    if t == 11:
                        t = 3
                    print("DRAW", 40 + t, x, y, 0)
                above = t
                r += 1

def draw_enemies():
    for i in range(enemies):
        t = et_get(i)
        x = ex_get(i) // 16 - cam
        if t > 0 and x > -16 and x < 416:
            y = ey_get(i) // 16
            turn = 0
            if ev_get(i) < 0:
                turn = 1
            step = frame // 8 % 2
            if t == 1:
                print("DRAW", 30 + step, x, y, turn)
            elif t == 2:
                print("DRAW", 32 + step, x, y, turn)
            elif t == 3:
                turn = 0
                if px // 16 - cam < x:
                    turn = 1
                print("DRAW", 34 + frame // 4 % 2, x, y, turn)
            else:
                print("DRAW 36", x, y, 0)

def draw_player():
    if safe // 4 % 2 == 0:
        x = px // 16 - cam - 3
        y = py // 16 - 2
        pose = 1
        if mode == 3:
            pose = 5
        elif ground == 0:
            pose = 4
        elif vx != 0:
            pose = 2 + frame // 5 % 2
        print("DRAW", pose, x, y, face)
        if shield == 1:
            print("DRAW 6", x, y, frame // 8 % 2)

def draw_pop():
    global pop_t
    if pop_t > 0:
        x = pop_x - cam
        d = 24 - pop_t
        if pop_kind == 1:
            print("DRAW 20", x, pop_y - d, 0)
        elif pop_kind == 3:
            print("DRAW 26", x, pop_y - d, 0)
        else:
            y = pop_y - 14 + d * d // 6
            print("RECT", x - d, y, 6, 6, 6)
            print("RECT", x + 10 + d, y, 6, 6, 6)
            print("RECT", x - d // 2, y + 8, 5, 5, 5)
            print("RECT", x + 10 + d // 2, y + 8, 5, 5, 5)
        pop_t -= 1

def pad(n, size):
    s = str(n)
    while len(s) < size:
        s = "0" + s
    return s

def draw_status():
    text(8, 6, 1, 2, "SCORE")
    text(8, 16, 1, 2, pad(score, 6))
    print("DRAW 20 96 7 0")
    text(114, 12, 1, 2, "x" + pad(bits, 2))
    text(196, 6, 1, 2, "LEVEL")
    text(202, 16, 1, 2, f"{level}-{LEVELS}")
    print("DRAW 27 284 7 0")
    text(302, 12, 1, 2, f"x{lives}")
    text(384, 6, 1, 2, "TIME")
    shade = 2
    if clock < 1800 and clock // 30 % 2 == 0:
        shade = 7
    text(387, 16, 1, shade, pad((clock + 59) // 60, 3))

def draw_world():
    draw_background()
    draw_tiles()
    draw_enemies()
    draw_player()
    draw_pop()

def draw_title():
    draw_background()
    draw_tiles()
    draw_enemies()
    print("RECT 66 139 284 28 1")
    print("RECT 72 34 272 62 1")
    print("RECT 74 36 268 58 14")
    center(44, 3, 5, "BIT & THE BUGS")
    center(76, 1, 2, "A PLATFORM GAME WRITTEN IN PYH0N M1N1")
    if frame // 30 % 2 == 0:
        center(116, 2, 2, "PRESS ENTER")
    center(144, 1, 2, "ARROWS OR A/D: MOVE    SPACE, UP OR W: JUMP")
    center(156, 1, 2, "P: PAUSE    M: SOUND    F11: FULL SCREEN")
    if best > 0:
        center(12, 1, 2, "BEST SCORE " + pad(best, 6))

# ----------------------------------------------------------------- music

def pitch(n):
    if n < 5:
        if n < 3:
            if n == 1:
                return 262
            return 294
        if n == 3:
            return 330
        return 392
    if n < 7:
        if n == 5:
            return 440
        return 523
    if n == 7:
        return 587
    if n == 8:
        return 659
    return 784

# Every digit is one note, 0 is a rest. A number holds one bar.
def tune(bar):
    if level == 2:
        if bar == 0:
            return 1030503010305030
        if bar == 1:
            return 2040604020406040
        if bar == 2:
            return 1030503060504030
        return 2040203010000000
    if bar == 0:
        return 3045064050403020
    if bar == 1:
        return 1030405043020000
    if bar == 2:
        return 6070806050604030
    return 5040302031010000

def music():
    global beat
    speed = 8
    if level == 2:
        speed = 9
    if frame % speed == 0:
        step = beat % 16
        n = tune(beat // 16 % 4)
        for i in range(15 - step):
            n = n // 10
        n = n % 10
        if n > 0:
            note(pitch(n), 130, 1, 14)
        if step % 4 == 0:
            low = 131
            if beat // 16 % 2 == 1:
                low = 98
            if step == 8:
                low = low * 3 // 2
            note(low, 160, 1, 18)
        beat += 1

# ------------------------------------------------------------- main loop

def read_keys():
    global k_left, k_right, k_jump, k_start, k_pause, hit_jump, hit_start, hit_pause
    keys = int(input())
    k_left = keys % 2
    k_right = keys // 2 % 2
    now = keys // 4 % 2
    hit_jump = now > k_jump
    k_jump = now
    now = keys // 8 % 2
    hit_start = now > k_start
    k_start = now
    now = keys // 16 % 2
    hit_pause = now > k_pause
    k_pause = now

def show_title():
    global mode, level, timer, cam
    mode = 0
    level = 1
    timer = 0
    theme()
    open_level()
    cam = 0

def next_life():
    global mode, timer, best
    if lives > 0:
        open_level()
        place_player()
        mode = 2
    else:
        mode = 5
        timer = 0
        if score > best:
            best = score
        note(196, 300, 1, 30)
        note(98, 900, 1, 30)

def step_title():
    global cam, score, lives, bits, level
    cam = frame // 2 % 2000
    move_enemies()
    draw_title()
    music()
    if hit_start or hit_jump:
        score = 0
        lives = 3
        bits = 0
        level = 1
        begin_level()

def step_intro():
    global mode, timer
    print("CLEAR 1")
    center(84, 2, 5, f"LEVEL {level}")
    if level == 1:
        center(110, 1, 2, "GREEN CIRCUIT")
    elif level == 2:
        center(110, 1, 2, "COPPER CAVES")
    else:
        center(110, 1, 2, "SUNSET SERVER")
    print("DRAW 1 186 136 0")
    text(206, 141, 1, 2, f"x {lives}")
    timer -= 1
    if timer <= 0 or (timer < 90 and (hit_start or hit_jump)):
        mode = 2

def step_play():
    global paused, bump_t
    if hit_pause:
        paused = 1 - paused
        note(440, 80, 1, 25)
    if paused == 0:
        play()
        music()
        if bump_t > 0:
            bump_t -= 1
    draw_world()
    draw_status()
    if paused == 1:
        print("RECT 138 92 140 44 1")
        center(100, 2, 5, "PAUSED")
        center(122, 1, 2, "PRESS P TO CONTINUE")

def step_dying():
    global timer, py, vy
    timer -= 1
    if timer < 85:
        py += vy
        vy += 4
    draw_world()
    draw_status()
    if timer <= 0:
        next_life()

def step_cleared():
    global timer, level, mode, best, px, vx, py, ground, shield
    timer -= 1
    vx = 0
    if timer > 60:
        py += 32
        ground = 1
        if py + PH > goal_r * 256 + 256:
            py = goal_r * 256 + 256 - PH
            vx = 16
            px += 16
    draw_world()
    draw_status()
    center(70, 2, 5, "LEVEL CLEAR!")
    center(92, 1, 2, f"TIME BONUS {clock // 60 * 10}")
    if timer == 170:
        note(1047, 500, 1, 28)
    if timer <= 0:
        if level < LEVELS:
            level += 1
            begin_level()
        else:
            mode = 6
            if score > best:
                best = score

def step_over():
    global timer
    timer += 1
    print("CLEAR 1")
    if mode == 5:
        center(80, 3, 7, "GAME OVER")
        print("DRAW 5 200 112 0")
    else:
        center(60, 3, 5, "YOU DID IT!")
        center(92, 1, 2, "EVERY BUG IN THE SYSTEM HAS BEEN FIXED.")
        center(104, 1, 2, "FOR NOW.")
        print("DRAW", 1 + timer // 20 % 2 * 3, 200, 118 - timer // 20 % 2 * 6, 0)
    center(146, 1, 2, "SCORE " + pad(score, 6))
    if timer > 60 and timer // 30 % 2 == 0:
        center(170, 1, 2, "PRESS ENTER")
    if timer > 60 and (hit_start or hit_jump):
        show_title()

power = 1
for i in range(15):
    p16_set(i, power)
    power = power * 16
define_sprites()
show_title()
while True:
    read_keys()
    frame += 1
    if mode == 0:
        step_title()
    elif mode == 1:
        step_intro()
    elif mode == 2:
        step_play()
    elif mode == 3:
        step_dying()
    elif mode == 4:
        step_cleared()
    else:
        step_over()
