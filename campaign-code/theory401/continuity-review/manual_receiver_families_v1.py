"""Manually reviewed literal-facet routes; no historical ordinal inheritance.

Each explicit integer addresses literal-facet-inventory-v1.json, sorted by its
stable facet ID. Multiple routes preserve independent receiver obligations.
"""
FAMILIES={
'cm11-rational-cycle-and-marking':[0,1,11,18,33,312,313,314,315,387],
'cm15-same-surface-exceptional':[2,19,34,35,36,37,38,41,42,43,46,316,317,318,319,350,351,352,353,354,385,388,389,390,391,392,393,394,395,418,419,445,446,447,448,449,490,529,530],
'cm19-proper-mixed-cycle':[484,485,486,491,492,493,494,495,496,531,532,533,534],
'fermat-integral-SNC-target':[7,14,45,51,52,53,54,55,56,57,60,65,77,83,90,94,97,104,105,106,107,108,111,112,131,134,135,140,152,156,157,187,197,205,250,251,253,320,392,420,441],
'affine-marks-and-native-comparison':[78,147,199,201,202,203,223,249,250,252,254,341,417,435,489,497,526],
'degeneration-and-filtered-strictness':[6,15,66,124,154,155,160,226,254,294,300,342,349,451,482],
'genus-gluing-and-conductor':[4,13,81,170,205,476],
'moment-brane-and-Floer':[10,16,17,44,47,129,164,174,211,215,233,374,408,421,488,533],
'AS-Witt-and-prismatic-coefficients':[58,76,146,161,179,188,202,216,218,234,245,294,300,333,367,407,450],
'integral-syzygies-and-higher-relations':[5,59,62,72,84,99,110,113,125,142,169,176,193,204,208,247,248,258,275,305,309,321,338,381,409,452,475,551],
'native-cellular-higher-and-coefficient-variance':[138,144,184,189,190,199,201,203,228,232,241,246,260,263,264,265,270,271,283,295,340,341,348,372,429,436,437,479,483,487,510,521,522,523,524,525,526,547,549,550,551],
'Work2-full-metric-and-sector':[79,80,101,122,153,163,183,198,212,240,296,336,366,379,383,410,411,433,473,474,478,518,519,520,545,546,548],
'initialized-recorder-and-retained-history':[67,91,120,127,133,143,150,171,207,214,236,262,274,287,337,372,380,384,396,398,412,434,528,549],
'prescribed-force-and-whole-box':[69,121,136,143,150,195,207,214,224,273,274,302,311,374,382,396,421,439,453,454,455,456,480,504,514,543,550,553],
'EML-Fold-operation-and-raw-branch':[49,63,68,89,92,93,102,119,123,148,151,181,209,221,268,281,299,306,332,335,345,370,373,375,376,377,378,406,414,528,552],
'full-jet-density-connection-and-object':[3,8,12,39,40,44,47,61,86,95,109,114,185,229,232,257,266,278,279,292,297,306,331,346,374,375,408,413,416,424,477,512,535,554],
'original-Thorin-law-and-Stein':[28,32,64,73,75,85,100,115,116,117,126,128,130,132,141,145,149,167,168,175,180,186,191,200,217,220,227,243,255,269,284,289,301,304,308,330,339,343,344,355,363,364,371,399,400,404,425,426,431,463,464,501,509,511,539,540,552],
'normal-CP-state-and-core':[9,20,25,26,48,71,82,88,96,98,103,118,165,166,177,178,192,196,213,230,231,242,244,259,261,276,280,282,288,291,293,303,307,310,322,327,328,356,357,358,359,360,361,362,368,369,397,398,401,402,403,405,412,427,428,430,432,434,438,444,457,458,459,460,461,462,465,466,467,468,469,470,480,498,499,500,502,503,505,513,514,515,516,517,527,538,541,542,544],
'original-entropy-and-support':[24,82,88,96,98,103,118,177,178,186,213,231,244,259,277,282,290,303,310,326,357,358,403,430,444,499,502,505,515,517,542,544],
'geometric-metric-and-closed-domain':[21,29,47,69,118,136,137,139,159,162,182,185,192,196,213,225,229,235,242,261,266,267,272,302,323,331,386,413,422,427,432,439,455,456,469,470,503,504,514,543],
'contact-Ricci-spectral-and-Gamma':[22,23,27,47,237,238,239,256,272,285,286,324,325,329,423,442,443,471,472,506,507,508,536,537],
'building-group-and-arithmetic-action':[50,70,74,84,99,110,113,125,193,194,238,246,258,260,275,298,305,309,338,452,475,549],
'search-and-trajectory-verification':[30,87,206,219,222,334,347,365,415],
}
# Associated current tests name actual new producers. They are not proof of
# arbitrary transport: each profile below states the construction/guard test.
TESTS={
'cm11-rational-cycle-and-marking':[15,31,50,57,66,68,69],
'cm15-same-surface-exceptional':[17,29,50,57,68,69],
'cm19-proper-mixed-cycle':[18,29,68,69],
'fermat-integral-SNC-target':[19,23,24,32,33,39,47,57],
'affine-marks-and-native-comparison':[3,16,39,43,46,51,60,73],
'degeneration-and-filtered-strictness':[21,22,27,31,39,48],
'genus-gluing-and-conductor':[21,22,31,57],
'moment-brane-and-Floer':[7,20,21,29,52],
'AS-Witt-and-prismatic-coefficients':[26,27,31,42,48,67],
'integral-syzygies-and-higher-relations':[2,5,16,38,43,46,51,58,67,73],
'native-cellular-higher-and-coefficient-variance':[2,3,16,37,38,43,46,51,54,58,60,66,67,73],
'Work2-full-metric-and-sector':[1,37,54,55,56,60,61,72,75],
'initialized-recorder-and-retained-history':[6,28,30,36,40,44,53,63,65,75],
'prescribed-force-and-whole-box':[6,30,36,40,52,53,61,63,65,75],
'EML-Fold-operation-and-raw-branch':[4,6,7,28,30,40,44,49,53,63],
'full-jet-density-connection-and-object':[4,7,20,30,44,52,56,61,63,75],
'original-Thorin-law-and-Stein':[8,11,13,14,30,34,41,49,52,64],
'normal-CP-state-and-core':[9,10,34,35,45,59,62,65,66,70,71,74],
'original-entropy-and-support':[9,10,34,35,45,59,62,70,71,74],
'geometric-metric-and-closed-domain':[7,9,10,34,36,52,56,59,61,62,65,70,71,72,75],
'contact-Ricci-spectral-and-Gamma':[9,12,34,36,52,59,64,65,71,74],
'building-group-and-arithmetic-action':[2,16,25,37,38,43,58,66,67,73],
'search-and-trajectory-verification':[],
}
FAMILIES['EML-Fold-operation-and-raw-branch'] += [31]
FAMILIES['geometric-metric-and-closed-domain'] += [158]
FAMILIES['integral-syzygies-and-higher-relations'] += [172]
FAMILIES['native-cellular-higher-and-coefficient-variance'] += [440]
FAMILIES['hodge-cubic-and-K3-target'] = [173,210,481]
TESTS['hodge-cubic-and-K3-target'] = [19,23,24,32,33]
