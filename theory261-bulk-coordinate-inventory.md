# Theory261 frozen coordinate inventory

Advisory allocation only; values and meanings not yet reviewed here. All 47 rows are from the frozen fifth selection.

## coord-elliptic-ns-v4-character

```json
{
  "record_id": "coord-elliptic-ns-v4-character",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory196-coordinate-delta.json",
      "segment_line": 6
    },
    "ordinal": 30,
    "path": "theory196-coordinate-delta.jsonl",
    "sha256": "a95e66ce2924fd3c0470cec681dca47fdafa46ba478f86dd3d214ea36967a567"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 6
  },
  "payload_sha256": "b951c526323c1bd5f9e3abd75436239ca5ec2744e33de976ff363a7b11a34275",
  "payload": {
    "authority": "inherited-exact",
    "axes": [
      {
        "labels": [
          "1",
          "swap",
          "inversion",
          "product"
        ],
        "name": "V4 class"
      }
    ],
    "carrier": "NS(E^2)",
    "coefficient": "Q",
    "coordinate_type": "FiniteGroupCharacter",
    "exact": true,
    "guards": [],
    "id": "coord-elliptic-ns-v4-character",
    "normalization": "declared order",
    "observer": "derived exact",
    "provenance": {
      "extractor": "Theory196CoordinateExtractor/v1",
      "path": "theory196-equivariant-cycle-coordinates.json",
      "source_digest": "8c5cbee6c3864da19e8a731016f3472f60c3268b3869d7f116c2cb9a08a7cfa6"
    },
    "raw_value_hash": "8ce87671c952e649af874cf5b4ad4373694c7d4797e7ec25b31805666b5990f7",
    "schema": "Theory196-coordinate-object-v1",
    "semantic_hash": "6c2051817da80d98f278ece8b6926141e391e3d03a0e6f01a0c4afcd17fdd4cd",
    "shape": [
      4
    ],
    "shape_hash": "e18d6b7d5f670fa30f2ac4f577ab7261f414f2498eb29eecef71188bdc6bdd3d",
    "symmetry": [],
    "typed_value_hash": "f197fd914c047258f874c5d96420fb54e22a2ecbda0539ad81960383cef4fe7b",
    "values": [
      3,
      1,
      1,
      -1
    ]
  }
}
```

## coord-perfect-euler-k3

```json
{
  "record_id": "coord-perfect-euler-k3",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory196-coordinate-delta.json",
      "segment_line": 16
    },
    "ordinal": 40,
    "path": "theory196-coordinate-delta.jsonl",
    "sha256": "a95e66ce2924fd3c0470cec681dca47fdafa46ba478f86dd3d214ea36967a567"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 16
  },
  "payload_sha256": "c7693cca3908b40974a7460ecc4ef1d0347f95929e11bbca1e1ec8e3bdc49ba4",
  "payload": {
    "authority": "inherited-exact",
    "axes": [
      {
        "labels": [
          "Euler rank"
        ],
        "name": "scalar"
      }
    ],
    "carrier": "K3",
    "coefficient": "Z",
    "coordinate_type": "EulerRank",
    "exact": true,
    "guards": [],
    "id": "coord-perfect-euler-k3",
    "normalization": "declared order",
    "observer": "derived exact",
    "provenance": {
      "extractor": "Theory196CoordinateExtractor/v1",
      "path": "theory196-perfect-complex-coordinates.json",
      "source_digest": "5d11b0a38e6766e1dd76def3d561ed7e05aa1dd5e2ae20f1764b85a1b3d9ac79"
    },
    "raw_value_hash": "d0bca111f8628137adc4c16f123496dcdd1d590d06cb5d9acd68b39fe656fb97",
    "schema": "Theory196-coordinate-object-v1",
    "semantic_hash": "87195dbaca2b11dac73ac4d174fd8e9819893b7fb12872ab89206c670a0d00a7",
    "shape": [
      1
    ],
    "shape_hash": "f4e3cabcff595586c880e763d20e277afa23303e799d73bd3c5e8cda40827870",
    "symmetry": [],
    "typed_value_hash": "28f7c6798844050c71112e1adc59d4f1bd292c61a0eede2d680737e0c092295c",
    "values": [
      0
    ]
  }
}
```

## coord-t197-small-diagonal-algebraic-s3-character

```json
{
  "record_id": "coord-t197-small-diagonal-algebraic-s3-character",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory197-coordinate-delta.json",
      "segment_line": 11
    },
    "ordinal": 54,
    "path": "theory197-coordinate-delta.jsonl",
    "sha256": "6869fef4ff29d25d2c02bd38f685e4b059d2f76bb9c5082fd6bd11bc6df7686d"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 11
  },
  "payload_sha256": "af613f54cdc55ca21543eef59a851538dff86f67fe8a87a0e03778e89959a58c",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          0,
          1,
          2,
          3
        ],
        "name": "codimension"
      },
      {
        "labels": [
          "1",
          "2-cycle",
          "3-cycle"
        ],
        "name": "S3 class"
      }
    ],
    "carrier": "algebraic Hodge packet of Bl_Delta(E^3)",
    "coefficient": "Q",
    "coordinate_type": "ClassCharacter",
    "exact": true,
    "guards": [
      "E is a complex elliptic curve",
      "End(E)_Q=Q for the stated full rational Hodge-class rank",
      "small diagonal",
      "Q coefficients"
    ],
    "id": "coord-t197-small-diagonal-algebraic-s3-character",
    "normalization": "S3 class order",
    "observer": "cycle-class character",
    "provenance": {
      "extractor": "Theory197DemandedCoordinate/v1",
      "path": "theory197-small-diagonal-equivariant-chow.json",
      "source_digest": "1d615e029c7ad9ff8e048752415730c82d6072ea3e2bb2a24bc5fd5ae778924d"
    },
    "raw_value_hash": "586b8af20948021ac58c9360138504827c030077f75db68c028ae798d084d16e",
    "schema": "Theory197-coordinate-object-v1",
    "semantic_hash": "69c3a1216b0dd34651c8a34160e6685d96142f0665feccb6dd6a87faf0f23f79",
    "shape": [
      4,
      3
    ],
    "shape_hash": "7495569123359f3ed4ce6a9d951054a6bb797e5e9c71d3a7edc4be61584b6391",
    "symmetry": [],
    "typed_value_hash": "b3dbb6506620355bbafc6236d08d7d34fad2dc58e52fda739ede8de136ada37f",
    "values": [
      [
        1,
        1,
        1
      ],
      [
        7,
        3,
        1
      ],
      [
        7,
        3,
        1
      ],
      [
        1,
        1,
        1
      ]
    ]
  }
}
```

## coord-t197-small-diagonal-algebraic-s3-multiplicity

```json
{
  "record_id": "coord-t197-small-diagonal-algebraic-s3-multiplicity",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory197-coordinate-delta.json",
      "segment_line": 12
    },
    "ordinal": 55,
    "path": "theory197-coordinate-delta.jsonl",
    "sha256": "6869fef4ff29d25d2c02bd38f685e4b059d2f76bb9c5082fd6bd11bc6df7686d"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 12
  },
  "payload_sha256": "a9550317fdda317f080cb80c1f4429d2987ac817957f1790230530d20cd86a26",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          0,
          1,
          2,
          3
        ],
        "name": "codimension"
      },
      {
        "labels": [
          "trivial",
          "sign",
          "standard"
        ],
        "name": "S3 irrep"
      }
    ],
    "carrier": "algebraic Hodge packet of Bl_Delta(E^3)",
    "coefficient": "Q",
    "coordinate_type": "IrreducibleMultiplicity",
    "exact": true,
    "guards": [
      "E is a complex elliptic curve",
      "End(E)_Q=Q for the stated full rational Hodge-class rank",
      "small diagonal",
      "Q coefficients"
    ],
    "id": "coord-t197-small-diagonal-algebraic-s3-multiplicity",
    "normalization": "S3 irreducible order",
    "observer": "character decomposition",
    "provenance": {
      "extractor": "Theory197DemandedCoordinate/v1",
      "path": "theory197-small-diagonal-equivariant-chow.json",
      "source_digest": "1d615e029c7ad9ff8e048752415730c82d6072ea3e2bb2a24bc5fd5ae778924d"
    },
    "raw_value_hash": "f7980fda207f27821f40b934d8e0853ffe306eb25c28d3c29bee464198a8ae62",
    "schema": "Theory197-coordinate-object-v1",
    "semantic_hash": "a9c8985b6d7e4f094857fc5e6b2911c4fbd89cd6b2492fbaf37c7eb9fb19002d",
    "shape": [
      4,
      3
    ],
    "shape_hash": "19290cdb2a8ad69875a1ead0919bc5b8d31c85eeffeac5e5038781af5f8f1241",
    "symmetry": [],
    "typed_value_hash": "16c9eb0c777094d9698cc1ca12184628d9b101a0d5abb652aeb7cc1e6f056fc0",
    "values": [
      [
        1,
        0,
        0
      ],
      [
        3,
        0,
        2
      ],
      [
        3,
        0,
        2
      ],
      [
        1,
        0,
        0
      ]
    ]
  }
}
```

## coord-rdic-forman-d3

```json
{
  "record_id": "coord-rdic-forman-d3",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory198-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 75,
    "path": "theory198-coordinate-delta.jsonl",
    "sha256": "b37fa63f9ba1d8c2baf17d6e4d2e8c879830c5ec4e151306bab57e1d2e3d4b7b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "f0b96350f4602aaa884b9f5881620026cbc775c0b5d56cadb31851353d86cc27",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "-7",
          "-5",
          "-3"
        ],
        "name": "class"
      },
      {
        "labels": [
          "multiplicity"
        ],
        "name": "field"
      }
    ],
    "carrier": "B_3",
    "coefficient": "Z",
    "coordinate_type": "CurvatureMultiplicityProfile",
    "guards": [
      "uniform unweighted graph"
    ],
    "id": "coord-rdic-forman-d3",
    "normalization": "literal",
    "observer": "Forman",
    "provenance": {
      "extractor": "Theory198TypedCoordinate/v1",
      "path": "theory198-divisor-box-all-d.json",
      "source_digest": "bebc9711ae5dec94bac2bc7088c5edb6ef47ddb6df0e56341ba873c8a6d91bda"
    },
    "raw_value_hash": "01b44c5a8fa7bfd15b75ab4d9097feefa872926c5ee73686d221e85b06516bbe",
    "schema": "Theory198-coordinate-object-v1",
    "semantic_hash": "885dc66218f77da3e25d3db0cc423920d72f554a809bfb1fb21bba2df02e0964",
    "shape": [
      3,
      2
    ],
    "shape_hash": "7763dcc4d5c2b0dbdd424286d2b78283e9e24128c8b12971ff614200711bae9c",
    "symmetry": [],
    "typed_value_hash": "3bcc407c2b6bc2bea526599c1aa9b0946af272664d469a427896c709db934348",
    "values": [
      [
        -7,
        6
      ],
      [
        -5,
        24
      ],
      [
        -3,
        24
      ]
    ]
  }
}
```

## coord-c6-flow-defect

```json
{
  "record_id": "coord-c6-flow-defect",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory198-coordinate-delta.json",
      "segment_line": 14
    },
    "ordinal": 86,
    "path": "theory198-coordinate-delta.jsonl",
    "sha256": "b37fa63f9ba1d8c2baf17d6e4d2e8c879830c5ec4e151306bab57e1d2e3d4b7b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 14
  },
  "payload_sha256": "cf74a1f3a596185757c1fe4cdd604cbd3b5b8e97e914791bb5c3d64e34cc6e15",
  "payload": {
    "authority": "computational-probe",
    "axes": [
      {
        "labels": [
          0,
          1,
          2,
          5,
          10,
          25,
          50,
          100,
          200,
          300
        ],
        "name": "checkpoint"
      }
    ],
    "carrier": "C6",
    "coefficient": "R-approx",
    "coordinate_type": "FlowDefectTrajectory",
    "guards": [],
    "id": "coord-c6-flow-defect",
    "normalization": "literal",
    "observer": "curvature L2 defect",
    "provenance": {
      "extractor": "Theory198TypedCoordinate/v1",
      "path": "theory198-high-girth-flow-clients.json",
      "source_digest": "73b7fe4ccb415ba74dafb808a2604e00de63725b0b7f8515ec0d623711164a5c"
    },
    "raw_value_hash": "590c172e3fe4228917b357b63cb8833a6b88913c9195814809d276fbed47206e",
    "schema": "Theory198-coordinate-object-v1",
    "semantic_hash": "37a9d37808ef1780da8c2eec9d45b0928866363099067b0fa2ca4ae12ecf9d08",
    "shape": [
      10
    ],
    "shape_hash": "da82c2ddd5fe014e088653aa719f5c26b37e4ee8087cfe88c8eb767c9a1a8ae7",
    "symmetry": [],
    "typed_value_hash": "f21ae9cd75ee0e99864cd13262a9df439f96f819962da5f81ef9841a29f03fd0",
    "values": [
      0.02952230811933767,
      0.02609130214350743,
      0.02306970955407221,
      0.015995636449665715,
      0.00879273559306344,
      0.0016747239223161366,
      0.0002258284336599062,
      2.300520859214239e-05,
      4.0271565265961706e-07,
      7.082934088217654e-09
    ]
  }
}
```

## coord-heawood-curvature

```json
{
  "record_id": "coord-heawood-curvature",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory198-coordinate-delta.json",
      "segment_line": 16
    },
    "ordinal": 88,
    "path": "theory198-coordinate-delta.jsonl",
    "sha256": "b37fa63f9ba1d8c2baf17d6e4d2e8c879830c5ec4e151306bab57e1d2e3d4b7b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 16
  },
  "payload_sha256": "1a084d22b20c423020688a8609c27f5e0a934b0c00698e2748476475a1255100",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "uniform"
        ],
        "name": "field"
      }
    ],
    "carrier": "Heawood",
    "coefficient": "Q",
    "coordinate_type": "CurvatureScalar",
    "guards": [
      "girth at least six",
      "uniform conductance"
    ],
    "id": "coord-heawood-curvature",
    "normalization": "literal",
    "observer": "Lin-Lu-Yau",
    "provenance": {
      "extractor": "Theory198TypedCoordinate/v1",
      "path": "theory198-high-girth-flow-clients.json",
      "source_digest": "73b7fe4ccb415ba74dafb808a2604e00de63725b0b7f8515ec0d623711164a5c"
    },
    "raw_value_hash": "157a5b554773c981cf06cca041bef4011b27e6109133caeda54eccd60907a469",
    "schema": "Theory198-coordinate-object-v1",
    "semantic_hash": "b78f0c82be584ad5290cc12a0705243d845bdb37c33d6d454becd4e0f8e948ef",
    "shape": [
      1
    ],
    "shape_hash": "5ee27390c681144555ca7cde1eb233608452f22db63e7aeff7c57829021bd218",
    "symmetry": [],
    "typed_value_hash": "5a6bf97a7a610eb8a19a7d750eb844923e2d6d3a3ecd0548c4c9f04e62d58384",
    "values": [
      "-2/3"
    ]
  }
}
```

## coord-t3-ball-r3

```json
{
  "record_id": "coord-t3-ball-r3",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory198-coordinate-delta.json",
      "segment_line": 28
    },
    "ordinal": 100,
    "path": "theory198-coordinate-delta.jsonl",
    "sha256": "b37fa63f9ba1d8c2baf17d6e4d2e8c879830c5ec4e151306bab57e1d2e3d4b7b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 28
  },
  "payload_sha256": "5cd5b009e08e1533900bd87363c7b83b881c9ba9d5b5df0a475e314e23da483e",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          1,
          3
        ],
        "name": "degree"
      }
    ],
    "carrier": "T3 ball radius 3",
    "coefficient": "Z",
    "coordinate_type": "BoundaryDegreeProfile",
    "guards": [],
    "id": "coord-t3-ball-r3",
    "normalization": "literal",
    "observer": "finite exhaustion degree",
    "provenance": {
      "extractor": "Theory198TypedCoordinate/v1",
      "path": "theory198-tree-exhaustion-hostile.json",
      "source_digest": "a26d33b59e1df98c3b8a641a05814f36540ada5896c1103307f11899c1311b92"
    },
    "raw_value_hash": "3255e6123544d4ca6a2c4a6688553962b8b15bec5962f68c3684874f2908bf0c",
    "schema": "Theory198-coordinate-object-v1",
    "semantic_hash": "3540de5f761aa512f977c2bac55090de1e8fdabdae61c5e69f7ef80f140b6fb1",
    "shape": [
      2,
      2
    ],
    "shape_hash": "71d0c9c449835c8ffc47515c5814f155372adae76a80fbd6e795999412d9b98c",
    "symmetry": [],
    "typed_value_hash": "5d3a51b41b519e0b35b987f8411d56ca431c416c7ffe74dc9e2028d022e37084",
    "values": [
      [
        1,
        12
      ],
      [
        3,
        10
      ]
    ]
  }
}
```

## coord-t199-rdic-curvature-d3

```json
{
  "record_id": "coord-t199-rdic-curvature-d3",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 107,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "58fe4822c8bf14b1bf60dc8a2cb4c29fb96dd93a49b4c28976ceaea1d1d86633",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          -7,
          -5,
          -3
        ],
        "name": "curvature_class"
      }
    ],
    "carrier": "B_3",
    "coefficient": "Z",
    "coordinate_type": "CurvatureMultiplicityProfile",
    "guards": [
      "unweighted product graph"
    ],
    "id": "coord-t199-rdic-curvature-d3",
    "normalization": "literal",
    "observer": "Forman",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-all-dimensional-rdic-reconstruction.json",
      "source_digest": "5434d3624a6c4eee74ae1cc1ff28db9c2c0d644d6edf61ac27cb0adc14c1146d"
    },
    "raw_value_hash": "01b44c5a8fa7bfd15b75ab4d9097feefa872926c5ee73686d221e85b06516bbe",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "d7bbb05950cea5dbac99c19860855f41b6237e2f73ba01992edad3f315cdbf00",
    "shape": [
      3,
      2
    ],
    "shape_hash": "7763dcc4d5c2b0dbdd424286d2b78283e9e24128c8b12971ff614200711bae9c",
    "symmetry": [],
    "typed_value_hash": "94eeaabaa788d818aa804d4985502383ccecc650f7f9dc79c8f705cc6807c2d8",
    "values": [
      [
        -7,
        6
      ],
      [
        -5,
        24
      ],
      [
        -3,
        24
      ]
    ]
  }
}
```

## coord-t199-finite-groupoid-mass

```json
{
  "record_id": "coord-t199-finite-groupoid-mass",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 15
    },
    "ordinal": 119,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 15
  },
  "payload_sha256": "5d66afc2d0809030f4da9e405eb3a188a44bf9cec512eae67d953aecc8d3b3c4",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "mass"
        ],
        "name": "field"
      }
    ],
    "carrier": "C2 action groupoid",
    "coefficient": "Q",
    "coordinate_type": "GroupoidCardinality",
    "guards": [],
    "id": "coord-t199-finite-groupoid-mass",
    "normalization": "literal",
    "observer": "groupoid mass",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-finite-action-groupoid.json",
      "source_digest": "2a432c6ca7b69dae8c252032e4c4d97efccc8a06a7f3ccd20bed5cee682874c5"
    },
    "raw_value_hash": "c7b9f8c26d201bb0861a3596913c4c9584d2cb6ab2c609be3238850463429c2e",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "f83eafe7e17b5d6373dccebfc47d3788f63b7c18e80e99a74a02dd3bdcbe1ce6",
    "shape": [
      1
    ],
    "shape_hash": "b68918e40b657aacf1bce168fda2c74953d06ba8c1e54da02694d1404d139622",
    "symmetry": [],
    "typed_value_hash": "efef7a75c7ef886adbe63fa991e6d2107d9c565ad90740984cb65914d6c3788d",
    "values": [
      "3/2"
    ]
  }
}
```

## coord-t199-fano-spectrum

```json
{
  "record_id": "coord-t199-fano-spectrum",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 19
    },
    "ordinal": 123,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 19
  },
  "payload_sha256": "43670681e7eea0143aef91527a9a6a33a1dc77d7235b11b38310b86b5c10fbf5",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "0",
          "3-sqrt(2)",
          "3+sqrt(2)",
          "6"
        ],
        "name": "class"
      }
    ],
    "carrier": "PG(2,2) incidence graph",
    "coefficient": "Q(sqrt2)",
    "coordinate_type": "LaplacianSpectrum",
    "guards": [],
    "id": "coord-t199-fano-spectrum",
    "normalization": "literal",
    "observer": "combinatorial Laplacian",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-fano-spectral-stability.json",
      "source_digest": "79f3c1bbb9c36da2a097f281bbe655b4f7eab2fb7124d00f7bdf85965767c72a"
    },
    "raw_value_hash": "099dfd056e7f0535cc760b2f7ff1659937772dc35aae74304ebc6d7a2ee4a082",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "7615a2a5d7424e03dab0800ff94d917541700a36bac0a0880b6751c7668f482a",
    "shape": [
      4,
      2
    ],
    "shape_hash": "c89512dff826910bb0082a08b7d0051850883ed4e08eca9fed77a7dedb0d757e",
    "symmetry": [],
    "typed_value_hash": "3134aaf8351bfd729abde9414ef4599a673f61c2a9b4f33529a4e10c67e2f1f6",
    "values": [
      [
        "0",
        1
      ],
      [
        "3-sqrt(2)",
        6
      ],
      [
        "3+sqrt(2)",
        6
      ],
      [
        "6",
        1
      ]
    ]
  }
}
```

## coord-t199-padic-p5

```json
{
  "record_id": "coord-t199-padic-p5",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 27
    },
    "ordinal": 131,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 27
  },
  "payload_sha256": "a52ab14905f1a994a1cb63eb246e244eae5aa0765613e8f79bc13fe90f21b394",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          0,
          1,
          2,
          3,
          4
        ],
        "name": "radius"
      }
    ],
    "carrier": "PGL2(Q_5) tree",
    "coefficient": "Z",
    "coordinate_type": "BuildingBallProfile",
    "guards": [],
    "id": "coord-t199-padic-p5",
    "normalization": "literal",
    "observer": "ball vertex count",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-padic-building-balls.json",
      "source_digest": "6441bbb74f5787da5d85fa1c08955aa4a7b779a8554e2c31812edeed09c9f5e2"
    },
    "raw_value_hash": "f64c79d1c7d9085b50e2ea6f890440caafe997367a8722667c332f9889d423c3",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "7d65e64fe5a754eb5ca923d31419d7544dacf1754ca653a5cb9091430200999e",
    "shape": [
      5
    ],
    "shape_hash": "4e9520137bb86850f58205a9a140bcbe91360e833246d6d03718812c8846d9f2",
    "symmetry": [],
    "typed_value_hash": "8bf4aac0a54da64094f386fdc9e851f8de5c2125afbfe102b1bdf70dd15dd8e7",
    "values": [
      1,
      7,
      37,
      187,
      937
    ]
  }
}
```

## coord-t199-superrigidity-obligations

```json
{
  "record_id": "coord-t199-superrigidity-obligations",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 33
    },
    "ordinal": 137,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 33
  },
  "payload_sha256": "adc3f7979884cfdb19a32e16e6fbfe0f6ae503a90b2d047170db0980ae26efe1",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "stages"
        ],
        "name": "field"
      }
    ],
    "carrier": "superrigidity ladder",
    "coefficient": "Z",
    "coordinate_type": "ObligationCount",
    "guards": [],
    "id": "coord-t199-superrigidity-obligations",
    "normalization": "literal",
    "observer": "typed obligation census",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-superrigidity-native-filler-ladder.json",
      "source_digest": "cdf6b263cf0d397635db9bfa692a2f7989bb68d4b2cad0bad2c08c6d64b34ec4"
    },
    "raw_value_hash": "fe94b827f0455bee6f4a6a265286f827f18748ede569565ee827058085bad146",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "b2fd08afc35a949965092052113b19bb869b8191679dc5b1a5c0db9280283687",
    "shape": [
      1
    ],
    "shape_hash": "7e0f37b42ece74eb1495fe4b5ef4097f6267dad38c5beaf6d77c39cf47e7576d",
    "symmetry": [],
    "typed_value_hash": "536260796cf9112a7171c9e00f72b0664629c54a49905a78601365609f7f7301",
    "values": [
      6
    ]
  }
}
```

## coord-t199-residuals

```json
{
  "record_id": "coord-t199-residuals",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory199-coordinate-delta.json",
      "segment_line": 36
    },
    "ordinal": 140,
    "path": "theory199-coordinate-delta.jsonl",
    "sha256": "8622a18c853a30c10f55c06cacc34bc703d3564b6c26e07cbd125f386f28061a"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 36
  },
  "payload_sha256": "cf8a8b34df9826f58bfbd5dacb9ee8a098799ea0fb3fd2553569f24454d00d9d",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "open"
        ],
        "name": "field"
      }
    ],
    "carrier": "Theory199 governance",
    "coefficient": "Z",
    "coordinate_type": "ResidualCount",
    "guards": [],
    "id": "coord-t199-residuals",
    "normalization": "literal",
    "observer": "frontier census",
    "provenance": {
      "extractor": "Theory199TypedCoordinate/v1",
      "path": "theory199-governance-residuals.json",
      "source_digest": "8b0956d9db1e9463634c109646c27959ee15f39696194a29c80b349571195e88"
    },
    "raw_value_hash": "41164c427f4cf681cc1b50eaf1a175e3574a1d015c6c90fbdaf77aea39d24086",
    "schema": "Theory199-coordinate-object-v1",
    "semantic_hash": "73e300a93aad80a41cf02b17ad40557507ce8f376e2f25a254d42e77d786eaa9",
    "shape": [
      1
    ],
    "shape_hash": "a4bb37c93bfead3ffb8bc47ca961974cc379950b5850a99ec7a80ce018d7be15",
    "symmetry": [],
    "typed_value_hash": "6705a447a67f2734fabc52c75145421806541c27125616756b5bb8bb4ed5319d",
    "values": [
      10
    ]
  }
}
```

## coord-t201-bass-moments

```json
{
  "record_id": "coord-t201-bass-moments",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory201-coordinate-delta.json",
      "segment_line": 2
    },
    "ordinal": 158,
    "path": "theory201-coordinate-delta.jsonl",
    "sha256": "f10c1587cf0b1e8ae4df7ff0f8b36d30d8d1e1ceb405f3c27ccd031d24881152"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 2
  },
  "payload_sha256": "a08d6b457a07cb0bf31571ce945ddecf291b1988d1ad7b228d7fdadbeda98bd1",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          0,
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8
        ],
        "name": "moment"
      }
    ],
    "carrier": "C2*C3 edge Laplacian",
    "coefficient": "Q",
    "coordinate_type": "TraceMomentVector",
    "guards": [],
    "id": "coord-t201-bass-moments",
    "normalization": "literal",
    "observer": "chain spectral moments",
    "provenance": {
      "extractor": "Theory201TypedCoordinate/v1",
      "path": "theory201-bass-c2c3-spectrum.json",
      "source_digest": "e3a2c128a2bac7cbd9f4ecf96e1e897fbeeb33949fb506e75b559fc35ef1bf19"
    },
    "raw_value_hash": "be0ccbecff5af724628f936bfdfec6e5b786f8d9ff8ff84e378f726dd112e667",
    "schema": "Theory201-coordinate-object-v1",
    "semantic_hash": "ec1f5530eb8175ba7fe23432e26f991a3f430557b74f5fe9ca826202a6658c3b",
    "shape": [
      9
    ],
    "shape_hash": "c175b1f04533cdbca311af03b6be76b552130f3a15f3eb065280302b3fefcb6d",
    "symmetry": [],
    "typed_value_hash": "7182c2c87355c41fa29b16b895b6c9143b734a8b48a9c1223dc9d0200097ab0d",
    "values": [
      1,
      2,
      7,
      28,
      119,
      522,
      2333,
      10558,
      48223
    ]
  }
}
```

## coord-t202-tube-spectrum

```json
{
  "record_id": "coord-t202-tube-spectrum",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory202-coordinate-delta.json",
      "segment_line": 6
    },
    "ordinal": 176,
    "path": "theory202-coordinate-delta.jsonl",
    "sha256": "9b7d9e70228db28abc44bf08044f18baf614d02df14bd55355c9fbd6c914210c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 6
  },
  "payload_sha256": "eb0648549368b41922dd31ebad422bcf96f0fa5ee47ab1f23ee12c0f9fc8273d",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          0,
          4
        ],
        "name": "eigenvalue"
      }
    ],
    "carrier": "D(Z2) rotation Laplacian",
    "coefficient": "R",
    "coordinate_type": "TraceSpectralMeasure",
    "guards": [],
    "id": "coord-t202-tube-spectrum",
    "normalization": "literal",
    "observer": "exact",
    "provenance": {
      "extractor": "Theory202TypedCoordinate/v1",
      "path": "theory202-z2-tube-algebra.json",
      "source_digest": "533149d884e690cc9288adc9d43134680372e01832927b102bd45a79da364cc0"
    },
    "raw_value_hash": "8f7c0d1752a84532e30bd4423a9a7156015fc18436b1e46a123326030e3495cd",
    "schema": "Theory202-coordinate-object-v1",
    "semantic_hash": "764d33b39948562c6a0cf2776a4acb284022eee6345eafc0a69e4c2fea3904ac",
    "shape": [
      2
    ],
    "shape_hash": "7df1dec8bf42edf8857d7746987dffeeec55f4f4fc8efb11a57cfdad395a2bb8",
    "symmetry": [],
    "typed_value_hash": "f3d51aa5437935bd1bb665289593fe1f907e248a0b5c57eb9ca39ab738689a9d",
    "values": [
      "1/2",
      "1/2"
    ]
  }
}
```

## coord-t202-gauss-phase

```json
{
  "record_id": "coord-t202-gauss-phase",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory202-coordinate-delta.json",
      "segment_line": 11
    },
    "ordinal": 181,
    "path": "theory202-coordinate-delta.jsonl",
    "sha256": "9b7d9e70228db28abc44bf08044f18baf614d02df14bd55355c9fbd6c914210c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 11
  },
  "payload_sha256": "52bfe5ffcd21a19544284a4c7f3cd9f82d4ec0af9c764be3b050885f7953f7c0",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          3,
          5,
          7,
          11,
          13
        ],
        "name": "p"
      }
    ],
    "carrier": "quadratic tame residue characters",
    "coefficient": "C",
    "coordinate_type": "EpsilonPhaseProfile",
    "guards": [],
    "id": "coord-t202-gauss-phase",
    "normalization": "literal",
    "observer": "exact",
    "provenance": {
      "extractor": "Theory202TypedCoordinate/v1",
      "path": "theory202-tame-gauss-epsilon.json",
      "source_digest": "0a85171a787e469aea4e24458aa5734d77afe8e69a06919e23137e253d4c951f"
    },
    "raw_value_hash": "fa49070d3191560a3de376c84e39c9883ef5e1cfa9dd04043d6caaf147f3d5b0",
    "schema": "Theory202-coordinate-object-v1",
    "semantic_hash": "3bafb03c5f934e28253cb081df291036c069fc4018eea5dd017580ead76b94d2",
    "shape": [
      5
    ],
    "shape_hash": "ac7d6af1f85843a158a05798a38911c0710494f233a983818a6c407674ca9c0c",
    "symmetry": [],
    "typed_value_hash": "60b4fb7fe91d2d50151c5b51dcfc969df93c6501436f6718bc711c4c379c0013",
    "values": [
      {
        "imag": 1.0,
        "real": 3.845925372767128e-16
      },
      {
        "imag": -1.4895204919483638e-16,
        "real": 0.9999999999999998
      },
      {
        "imag": 1.0,
        "real": 1.363780796381762e-16
      },
      {
        "imag": 0.9999999999999998,
        "real": 5.021172554038838e-17
      },
      {
        "imag": 1.1547017430250159e-16,
        "real": 1.0000000000000004
      }
    ]
  }
}
```

## coord-t202-trace-separation

```json
{
  "record_id": "coord-t202-trace-separation",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory202-coordinate-delta.json",
      "segment_line": 15
    },
    "ordinal": 185,
    "path": "theory202-coordinate-delta.jsonl",
    "sha256": "9b7d9e70228db28abc44bf08044f18baf614d02df14bd55355c9fbd6c914210c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 15
  },
  "payload_sha256": "6db43c8d9a74ab38a58ef8ffc3c1cf63ab9128ba03343d8ab222fae0f0b61794",
  "payload": {
    "authority": "native-exact",
    "axes": [
      {
        "labels": [
          "positive",
          "super"
        ],
        "name": "observer"
      }
    ],
    "carrier": "two-degree identity",
    "coefficient": "Z",
    "coordinate_type": "TraceBranchProfile",
    "guards": [],
    "id": "coord-t202-trace-separation",
    "normalization": "literal",
    "observer": "exact",
    "provenance": {
      "extractor": "Theory202TypedCoordinate/v1",
      "path": "theory202-trace-completion-separation.json",
      "source_digest": "42b70e8449f2db4579f58cd4fc6b791aa7fafdd31ee7f9073fca3b97ec2b3995"
    },
    "raw_value_hash": "c37273e587168bc6b6a2222bac533ec44f3b17ded196033e7f3a236ca93df099",
    "schema": "Theory202-coordinate-object-v1",
    "semantic_hash": "9e61d99969857b96905e70a5353a0e77f995165011db65509c475dd90a5e03f0",
    "shape": [
      2
    ],
    "shape_hash": "771c097c2e945730b0d61669f558f6a735845944511757ee16076ae9905f10fd",
    "symmetry": [],
    "typed_value_hash": "a1500ad381b691c6674ee14bdceac4a67d7a6f994f46f6d2886d564c2a13a2b7",
    "values": [
      2,
      0
    ]
  }
}
```

## coord-t228-karoubi-ranks

```json
{
  "record_id": "coord-t228-karoubi-ranks",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory228-coordinate-delta.json",
      "segment_line": 9
    },
    "ordinal": 195,
    "path": "theory228-coordinate-delta.jsonl",
    "sha256": "19b852ca2e9177dbffeeabdf9d933ca5827cdbca96b295f71d3cc64920a02511"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 9
  },
  "payload_sha256": "947a756e524a1914ddc9f5e98d5ee767a1f87e45eb2fa945ec86c05b281c2204",
  "payload": {
    "authority": "finite-exact-source",
    "axes": [
      {
        "labels": [
          "n2",
          "n3",
          "n4",
          "n5",
          "n6",
          "n7",
          "n8"
        ],
        "name": "component"
      }
    ],
    "carrier": "cyclic regular modules C_n, 2<=n<=8",
    "coefficient": "Q",
    "coordinate_type": "KaroubiHarmonicRankProfile",
    "guards": [],
    "id": "coord-t228-karoubi-ranks",
    "normalization": "literal",
    "observer": "rank(I-P)",
    "provenance": {
      "extractor": "Theory228TypedCoordinate/v1",
      "path": "theory228-hodge-karoubi.json",
      "source_digest": "33452e0642dbdf9880fc03a3bcd5c3e501db946a401cf4349d4d7f8d7fd4a83d"
    },
    "raw_value_hash": "cc9cd81c3110bc37d6c9bfd30bce0267b6cbfc3ffef7fb9abdc8615e42d10575",
    "schema": "Theory228-coordinate-object-v1",
    "semantic_hash": "4b6fbb16860d9176b862b396c8a06406e25d777a6f4c6490a23e3d98c14d1069",
    "shape": [
      7
    ],
    "shape_hash": "589ffd3acf522ae81192579f297589e93b0c41f748b224d1b4bb5c857a2f70cb",
    "symmetry": [
      "cyclic"
    ],
    "typed_value_hash": "3cb7246daf1689b9f760d8a6ab6306065651264e7b68a827dcf5591bd4e04e96",
    "values": [
      1,
      2,
      3,
      4,
      5,
      6,
      7
    ]
  }
}
```

## coord-t228-newton-breakpoint

```json
{
  "record_id": "coord-t228-newton-breakpoint",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory228-coordinate-delta.json",
      "segment_line": 13
    },
    "ordinal": 199,
    "path": "theory228-coordinate-delta.jsonl",
    "sha256": "19b852ca2e9177dbffeeabdf9d933ca5827cdbca96b295f71d3cc64920a02511"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 13
  },
  "payload_sha256": "64401edbdda460af9d0456208da352a79e3c438a4bd2488852bac9daf8b5e066",
  "payload": {
    "authority": "finite-exact-source",
    "axes": [
      {
        "labels": [
          "N",
          "source-half-integral-count",
          "hostile-half-integral-count"
        ],
        "name": "component"
      }
    ],
    "carrier": "rank-eight Newton polygon pilots",
    "coefficient": "Z",
    "coordinate_type": "NewtonBreakpointControl",
    "guards": [],
    "id": "coord-t228-newton-breakpoint",
    "normalization": "literal",
    "observer": "breakpoint integrality",
    "provenance": {
      "extractor": "Theory228TypedCoordinate/v1",
      "path": "theory228-wave31-adapters.json",
      "source_digest": "ced231d860a0563c69cc36ac5a7880848da040572fac51a81b4d5b95e89093a9"
    },
    "raw_value_hash": "5038fafa4f2e3b78a05a5f09a2ab22eb2ef3d252821527ab5ca366947577c66a",
    "schema": "Theory228-coordinate-object-v1",
    "semantic_hash": "6809b430513c9fbcff4ca0d02d86b74d484d62aeae7bcdd7fb30e819cbbbab78",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "8e24526c254973f31908c70a4d91a96d894bd7d11191851f1266496a25ca0eaf",
    "values": [
      8,
      0,
      1
    ]
  }
}
```

## coord-t228-search

```json
{
  "record_id": "coord-t228-search",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory228-coordinate-delta.json",
      "segment_line": 14
    },
    "ordinal": 200,
    "path": "theory228-coordinate-delta.jsonl",
    "sha256": "19b852ca2e9177dbffeeabdf9d933ca5827cdbca96b295f71d3cc64920a02511"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 14
  },
  "payload_sha256": "2183c5a63a32e880bcfe817be96e61e6941e4049739730e4f29027a8c5c8852a",
  "payload": {
    "authority": "checked-proposal",
    "axes": [
      {
        "labels": [
          "inherited-rules",
          "new-rules",
          "total-rules",
          "candidates",
          "masked-recoveries",
          "decisive-holes"
        ],
        "name": "component"
      }
    ],
    "carrier": "Theory228 typed construction grammar",
    "coefficient": "Z",
    "coordinate_type": "RecursiveSearchProfile",
    "guards": [],
    "id": "coord-t228-search",
    "normalization": "literal",
    "observer": "bounded multi-input saturation",
    "provenance": {
      "extractor": "Theory228TypedCoordinate/v1",
      "path": "theory228-search.json",
      "source_digest": "61300610d2d62bd10ea1412f203dad4c94108a0061fec4853a7e083b688c0ed5"
    },
    "raw_value_hash": "d7fe202ac07da1862b0bbaa415d21df2c632089932b5abc549973a30cbe8e4d5",
    "schema": "Theory228-coordinate-object-v1",
    "semantic_hash": "773f2475705bc699d138277c5c0b3967af43bdff0028be48a6772d39d92d1fc0",
    "shape": [
      6
    ],
    "shape_hash": "fe94b827f0455bee6f4a6a265286f827f18748ede569565ee827058085bad146",
    "symmetry": [],
    "typed_value_hash": "d609547acd0e6aefaac28e8c7bfa6e2390c82ea9bf595d485d11a56d7994684b",
    "values": [
      111,
      29,
      140,
      16,
      3,
      4
    ]
  }
}
```

## coord-t229-positroid

```json
{
  "record_id": "coord-t229-positroid",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory229-coordinate-delta.json",
      "segment_line": 9
    },
    "ordinal": 213,
    "path": "theory229-coordinate-delta.jsonl",
    "sha256": "b1116926ff4429c4b941357281114f80a0fb94847c737132a546e7243b2fd91c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 9
  },
  "payload_sha256": "8840b76a0596d6ecb9447ef45f92d08803255658bbf72844d1e7a3e8491c08b7",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "all-planes",
          "open-planes",
          "C4-orbits",
          "D8-orbits"
        ],
        "name": "component"
      }
    ],
    "carrier": "open Gr(2,4)(F3) positroid",
    "coefficient": "Z",
    "coordinate_type": "ContragredientOrbitProfile",
    "guards": [],
    "id": "coord-t229-positroid",
    "normalization": "literal",
    "observer": "contragredient orbit census",
    "provenance": {
      "extractor": "Theory229TypedCoordinate/v1",
      "path": "theory229-deep-adapters.json",
      "source_digest": "52fedd9f15c65dc34bf04c0af41f02ad2d6db3bf9c0a67077fc7a49f177dc2fd"
    },
    "raw_value_hash": "94864290b1594d02ee2d4e66a7e651edb715876976fa0c1d734bbb50cbf881e0",
    "schema": "Theory229-coordinate-object-v1",
    "semantic_hash": "3f5fd06b68ac6c9ba8ef8a5adaa95749386f8dad449e2fad91ea72a93b644c06",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "02c427001bdd166937358893b3da5ef25e15e370537c14a52feaf758294b9f70",
    "values": [
      130,
      28,
      11,
      9
    ]
  }
}
```

## coord-t230-halo

```json
{
  "record_id": "coord-t230-halo",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory230-coordinate-delta.json",
      "segment_line": 16
    },
    "ordinal": 236,
    "path": "theory230-coordinate-delta.jsonl",
    "sha256": "a3c5eb99825c99c797bd9907e5f8777245e549e2718d239b82d53e746fae5d45"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 16
  },
  "payload_sha256": "73a2192884bf5128d93b21a8894ff3e93fba310fa688ace019a2805e7f8dec74",
  "payload": {
    "authority": "manual-advisory",
    "axes": [
      {
        "labels": [
          "hard-obligations",
          "structural-advances",
          "discharges"
        ],
        "name": "component"
      }
    ],
    "carrier": "four-client recurrent halo",
    "coefficient": "Z",
    "coordinate_type": "BenchmarkHaloProfile",
    "guards": [],
    "id": "coord-t230-halo",
    "normalization": "literal",
    "observer": "blind-first halo",
    "provenance": {
      "extractor": "Theory230TypedCoordinate/v1",
      "path": "theory230-halo.json",
      "source_digest": "91ac2bb7e5364cd0e42f39df6f76eba534037aad35642b2167fe1887e9ff9ca2"
    },
    "raw_value_hash": "7239abec1eb1e92cd7b6811813245b4cfb23692cfafb6c48a9fee4e696d2879d",
    "schema": "Theory230-coordinate-object-v1",
    "semantic_hash": "cf9e699ee34229a1e7e96f1ba9be2bef9634de2134906452f603aed32678f89a",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "871defb84aca360b914140380ffed7b38537b40ccc6b1d3b2ca7fd81ac89427d",
    "values": [
      15,
      7,
      0
    ]
  }
}
```

## coord-t231-schober

```json
{
  "record_id": "coord-t231-schober",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory231-coordinate-delta.json",
      "segment_line": 8
    },
    "ordinal": 245,
    "path": "theory231-coordinate-delta.jsonl",
    "sha256": "00a4d3af9939cf826950624836782d58c1177de604cffe49d7b4c806340edeb5"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 8
  },
  "payload_sha256": "8fdb9dadf8fb3abbf181a884f43bbabd9b867b1dcaca5dc605cc72cce82a643e",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "addresses",
          "cuts",
          "lifts",
          "addressed",
          "cut",
          "bare"
        ],
        "name": "component"
      }
    ],
    "carrier": "Z24 x Gr(2,4)(F3)",
    "coefficient": "Z",
    "coordinate_type": "AddressedCutProfile",
    "guards": [],
    "id": "coord-t231-schober",
    "normalization": "literal",
    "observer": "dihedral contragredient shadow",
    "provenance": {
      "extractor": "Theory231TypedCoordinate/v1",
      "path": "theory231-schober-coherence.json",
      "source_digest": "8788b6ed74b4953730576067d9a3f0385e3a38e34fcd2a1bc1dadfd1f95918e4"
    },
    "raw_value_hash": "12e04f9784c4ef2f43df6bdedde068f06f8eae25c2caeb3114ebe4a660411e08",
    "schema": "Theory231-coordinate-object-v1",
    "semantic_hash": "c68ef96bbe51c2597fb21291b99164d966783aa3ded12002e1fb1fb7f69be056",
    "shape": [
      6
    ],
    "shape_hash": "fe94b827f0455bee6f4a6a265286f827f18748ede569565ee827058085bad146",
    "symmetry": [],
    "typed_value_hash": "90d07a551e2e8c8e0e3294a87deb08d43ad19895c39c4052b16a314c740da4db",
    "values": [
      24,
      4,
      6,
      3120,
      520,
      130
    ]
  }
}
```

## coord-t232-db

```json
{
  "record_id": "coord-t232-db",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory232-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 254,
    "path": "theory232-coordinate-delta.jsonl",
    "sha256": "6a6e3746d813bfc0cc02301062b56a1a5575599de89c51949ecfd7d60d36f4f5"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "c73026df675c064fd8296ac0386b6e3f2ebf2c72f7016485f2d8c09fa7d876a2",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "A-basis",
          "contraction-tests",
          "cyclic-generators",
          "b-rank",
          "B-rank",
          "mixed-defect"
        ],
        "name": "component"
      }
    ],
    "carrier": "finite Tate interval path",
    "coefficient": "Q",
    "coordinate_type": "DBPathComparisonProfile",
    "guards": [],
    "id": "coord-t232-db",
    "normalization": "literal",
    "observer": "filtered path contraction",
    "provenance": {
      "extractor": "Theory232TypedCoordinate/v1",
      "path": "theory232-db-path.json",
      "source_digest": "f3fc46c96fb0d7a9289ca32af0e732ac33844009bb7e0793519ff662723caeee"
    },
    "raw_value_hash": "7fe2e51415e4587f3643569e4de05a31da982c0aaaca541ea46aabd0b67ebc1a",
    "schema": "Theory232-coordinate-object-v1",
    "semantic_hash": "1edac2910ee4fa20bb75a7da1120151124a21a7ddb52f49e6670ac0c931e3b7d",
    "shape": [
      6
    ],
    "shape_hash": "fe94b827f0455bee6f4a6a265286f827f18748ede569565ee827058085bad146",
    "symmetry": [],
    "typed_value_hash": "f8bf042f77028bba18c703cf3cfac4234953a09c93d35a98b55d6029aa6a4e1c",
    "values": [
      4,
      18,
      6,
      1,
      1,
      0
    ]
  }
}
```

## coord-t232-adjudication

```json
{
  "record_id": "coord-t232-adjudication",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory232-coordinate-delta.json",
      "segment_line": 9
    },
    "ordinal": 260,
    "path": "theory232-coordinate-delta.jsonl",
    "sha256": "6a6e3746d813bfc0cc02301062b56a1a5575599de89c51949ecfd7d60d36f4f5"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 9
  },
  "payload_sha256": "2dba421017ea7c3e0271238ec44fcb121082918fca5e953a352d80859ffb20dc",
  "payload": {
    "authority": "manual-scoped",
    "axes": [
      {
        "labels": [
          "total",
          "admitted",
          "blocked",
          "false-identifications"
        ],
        "name": "component"
      }
    ],
    "carrier": "Theory232 portfolio",
    "coefficient": "Z",
    "coordinate_type": "CandidateDecisionProfile",
    "guards": [],
    "id": "coord-t232-adjudication",
    "normalization": "literal",
    "observer": "manual adjudication",
    "provenance": {
      "extractor": "Theory232TypedCoordinate/v1",
      "path": "theory232-adjudication.json",
      "source_digest": "090e9eb3adcfc9b818dd511ba8b49fe675e2635a98a425a8858062e99db8dce8"
    },
    "raw_value_hash": "4c1f6ca4c9d56dafa3319014b815505011a914fb38ae0191c1d3935db6ce508d",
    "schema": "Theory232-coordinate-object-v1",
    "semantic_hash": "0f7412d7599d7196fcf12b4b4b4232dfc20ca5f307bb1fd4027edd8239aadde7",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "a9e05766d0331b6ae290687e8b53c16295f7c1a1d079c8baab73d1975c77ba0f",
    "values": [
      41,
      27,
      14,
      16
    ]
  }
}
```

## coord-t232-corpus

```json
{
  "record_id": "coord-t232-corpus",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory232-coordinate-delta.json",
      "segment_line": 11
    },
    "ordinal": 262,
    "path": "theory232-coordinate-delta.jsonl",
    "sha256": "6a6e3746d813bfc0cc02301062b56a1a5575599de89c51949ecfd7d60d36f4f5"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 11
  },
  "payload_sha256": "80810c532b61f67396c23fb052b1eb29de0b9c4bebdab0162c2cf0ceb2de39d2",
  "payload": {
    "authority": "source-audit",
    "axes": [
      {
        "labels": [
          "source-pins",
          "mirrored",
          "pass1",
          "cohort",
          "cards"
        ],
        "name": "component"
      }
    ],
    "carrier": "eight pins and Wave31 mirror",
    "coefficient": "Z",
    "coordinate_type": "CorpusIntakeProfile",
    "guards": [],
    "id": "coord-t232-corpus",
    "normalization": "literal",
    "observer": "exact-source marker audit",
    "provenance": {
      "extractor": "Theory232TypedCoordinate/v1",
      "path": "theory232-corpus.json",
      "source_digest": "e96458078320f392d04b82fa2045d509930e792fbb0335f36973bbb12114cac3"
    },
    "raw_value_hash": "514ee5dcdd7ee1f1edfa9a8fda6fbfc9eb92a7bec37c6f6563d047cae03e4e9a",
    "schema": "Theory232-coordinate-object-v1",
    "semantic_hash": "b550dee91c32ebd09e7c6e207397123f943a2c4cc50fea6d58a1e1e19ab894bb",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "791fd21de781413cd1c15f2546786122d70e4592beadcb64ce1a39bd6f59e753",
    "values": [
      8,
      2002,
      1944,
      806,
      85
    ]
  }
}
```

## coord-t234-cube-response

```json
{
  "record_id": "coord-t234-cube-response",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory234-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 282,
    "path": "theory234-coordinate-delta.jsonl",
    "sha256": "dc9564ddd24413be978e463c38080166245eca4cf660eed9fe70487ff1991658"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "a7bdb4827717dece38f75f225f778b9b5de7a462e8590c561f78257df768e8e3",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "states",
          "retained-coordinate-rank",
          "complement-state-dimension"
        ],
        "name": "component"
      }
    ],
    "carrier": "three-dimensional Boolean cube",
    "coefficient": "Z",
    "coordinate_type": "ResponseFoldProfile",
    "guards": [],
    "id": "coord-t234-cube-response",
    "normalization": "literal",
    "observer": "conditional response",
    "provenance": {
      "extractor": "Theory234TypedCoordinate/v1",
      "path": "theory234-markov.json",
      "source_digest": "2da7abc20cd644336cba2dd4cf35d44b35a9880e8bfa697b15cf0b991d447d70"
    },
    "raw_value_hash": "f8720d29136919066e6593af6cc0efd8b34a89186df79fe377df8ab578703e9d",
    "schema": "Theory234-coordinate-object-v1",
    "semantic_hash": "f3257e59a04e247d1512a4061e14f412cab7516baac053bf733d3dafc7415476",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "b85efe41f29f8a283c8b7dbfb2e5bed759bfa6d6163f720c0bb477a607525d44",
    "values": [
      8,
      1,
      7
    ]
  }
}
```

## coord-t234-Orlov-Betti

```json
{
  "record_id": "coord-t234-Orlov-Betti",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory234-coordinate-delta.json",
      "segment_line": 5
    },
    "ordinal": 284,
    "path": "theory234-coordinate-delta.jsonl",
    "sha256": "dc9564ddd24413be978e463c38080166245eca4cf660eed9fe70487ff1991658"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 5
  },
  "payload_sha256": "e81c69435044d8aa8c582d599d68d7ab27d7eca5280cd7cf68322caed7baa497",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "homological-0",
          "homological-1",
          "homological-2",
          "homological-3"
        ],
        "name": "component"
      }
    ],
    "carrier": "plane Koszul resolution",
    "coefficient": "Z",
    "coordinate_type": "GradedBettiProfile",
    "guards": [
      "common internal shift unresolved"
    ],
    "id": "coord-t234-Orlov-Betti",
    "normalization": "literal",
    "observer": "graded free resolution",
    "provenance": {
      "extractor": "Theory234TypedCoordinate/v1",
      "path": "theory234-frontier.json",
      "source_digest": "0f828f85436e40e4f34904c86a273cbbb1a93a19a0f3592211a58b02a4f5d054"
    },
    "raw_value_hash": "a45aaf310999e1ce335685f7e9a01f83b5fab5b9a92d4d998db03ff5731564bf",
    "schema": "Theory234-coordinate-object-v1",
    "semantic_hash": "bb75fb4b31aabd61cf7ac3a6dc380ba13c15932d1b057e5650555852ab134c90",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "28af4d3682cdcea0da5aeecf128c4a4e9d58289b1aed0bf9853047cd2d1b3edc",
    "values": [
      1,
      3,
      3,
      1
    ]
  }
}
```

## coord-t235-bellman-KL

```json
{
  "record_id": "coord-t235-bellman-KL",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory235-coordinate-delta.json",
      "segment_line": 9
    },
    "ordinal": 305,
    "path": "theory235-coordinate-delta.jsonl",
    "sha256": "f0cfeb48eb10ef428d424ad203e3c685792ff8867d5db6fd4305b6f1752b7024"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 9
  },
  "payload_sha256": "4dc8c417e9e8402ac5a6ce7a22750933f59baceb63aff6a2029c5269ed9e4644",
  "payload": {
    "authority": "analytic-exact",
    "axes": [
      {
        "labels": [
          "exact-samples",
          "dual-variables"
        ],
        "name": "component"
      }
    ],
    "carrier": "Bernoulli entropy",
    "coefficient": "Z",
    "coordinate_type": "ConvexDualProfile",
    "guards": [
      "not a global Courtade--Kumar proof identification"
    ],
    "id": "coord-t235-bellman-KL",
    "normalization": "literal",
    "observer": "Fenchel gap equals Bernoulli KL",
    "provenance": {
      "extractor": "Theory235TypedCoordinate/v1",
      "path": "theory235-frontier.json",
      "source_digest": "8593cf1e25a307d76d4669207549059a48bb47db1a068bbb44823d84355c409b"
    },
    "raw_value_hash": "19db7d2d989a95d4b91f43658fb685f91a1c195fd1b725d817ed8e40e972cb6a",
    "schema": "Theory235-coordinate-object-v1",
    "semantic_hash": "184364f1663fa71c93308decb7c5da9024ba20506d665bc9ec67fbe6e31d6291",
    "shape": [
      2
    ],
    "shape_hash": "038966de9f6b9a901b20b4c6ca8b2a46009feebe031babc842d43690c0bc222b",
    "symmetry": [],
    "typed_value_hash": "f0449a4618adcaa7bc637d54d53184439691f93f49815edf2a219dd60a16ebbd",
    "values": [
      5,
      2
    ]
  }
}
```

## coord-t235-U-Cayley

```json
{
  "record_id": "coord-t235-U-Cayley",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory235-coordinate-delta.json",
      "segment_line": 10
    },
    "ordinal": 306,
    "path": "theory235-coordinate-delta.jsonl",
    "sha256": "f0cfeb48eb10ef428d424ad203e3c685792ff8867d5db6fd4305b6f1752b7024"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 10
  },
  "payload_sha256": "477a9f50b84656b14d23018d2a493917b9da2e36c196cece012fd4c2b4ec2059",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "vertices",
          "directed-edges",
          "undirected-degree",
          "diameter"
        ],
        "name": "component"
      }
    ],
    "carrier": "U(F3) in Sp4(F3)",
    "coefficient": "Z",
    "coordinate_type": "CayleyGraphProfile",
    "guards": [],
    "id": "coord-t235-U-Cayley",
    "normalization": "literal",
    "observer": "root-generator graph",
    "provenance": {
      "extractor": "Theory235TypedCoordinate/v1",
      "path": "theory235-frontier.json",
      "source_digest": "8593cf1e25a307d76d4669207549059a48bb47db1a068bbb44823d84355c409b"
    },
    "raw_value_hash": "be886bab32c91ab6383179cefe7ae8e05bcec44c3b6a5cce11a92e8a0328aefb",
    "schema": "Theory235-coordinate-object-v1",
    "semantic_hash": "ef6ed6023af89e0fd5c681fef7394d6197fb3c3b03c9a4666839dd1a51fb8a01",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "630faf5d8b535029f1e5226a1f9bfdf01dc4f311eb344a2915bd5d5f9727778a",
    "values": [
      81,
      324,
      4,
      6
    ]
  }
}
```

## coord-t235-corpus

```json
{
  "record_id": "coord-t235-corpus",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory235-coordinate-delta.json",
      "segment_line": 17
    },
    "ordinal": 313,
    "path": "theory235-coordinate-delta.jsonl",
    "sha256": "f0cfeb48eb10ef428d424ad203e3c685792ff8867d5db6fd4305b6f1752b7024"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 17
  },
  "payload_sha256": "1f185f54ca58b78ec77f42d939b19e3004aa554200c65c4cd646f5aa705f4805",
  "payload": {
    "authority": "source-audit",
    "axes": [
      {
        "labels": [
          "papers",
          "mirrors",
          "extractions",
          "cards",
          "candidates"
        ],
        "name": "component"
      }
    ],
    "carrier": "assistant SQLite mirror",
    "coefficient": "Z",
    "coordinate_type": "CorpusIntakeProfile",
    "guards": [],
    "id": "coord-t235-corpus",
    "normalization": "literal",
    "observer": "read-only corpus audit",
    "provenance": {
      "extractor": "Theory235TypedCoordinate/v1",
      "path": "theory235-corpus.json",
      "source_digest": "29da8c2c9ae76cb33b88179ad455054d404776de850bdec7d5834f40e22385df"
    },
    "raw_value_hash": "11686b970494765c69b3000e477b01d79e299094ef8c4ef5e524e7c8d287ff0f",
    "schema": "Theory235-coordinate-object-v1",
    "semantic_hash": "5a549b5b0592338f3890f2747974f508c27785d4153a7fc2f2c8d0e11510cbfc",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "05cccbd4848444654c5c96a1497f6a3b25ea182f5249d0e437d1d50e40df20e7",
    "values": [
      38471,
      2006,
      2019,
      36,
      13
    ]
  }
}
```

## coord-t236-search

```json
{
  "record_id": "coord-t236-search",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory236-coordinate-delta.json",
      "segment_line": 16
    },
    "ordinal": 334,
    "path": "theory236-coordinate-delta.jsonl",
    "sha256": "8a127e21a5b080faf4d111dc5c37ae6e22a112d924a4aa14a954e0927cd94186"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 16
  },
  "payload_sha256": "ad79f3609edd821eae0791eb1e27a6d5e615ee6fdddfb70390c33fefc240bed1",
  "payload": {
    "authority": "checked-proposal",
    "axes": [
      {
        "labels": [
          "inherited",
          "new",
          "total",
          "candidates",
          "hostiles"
        ],
        "name": "component"
      }
    ],
    "carrier": "Theory236 grammar",
    "coefficient": "Z or exact count",
    "coordinate_type": "RecursiveSearchProfile",
    "guards": [],
    "id": "coord-t236-search",
    "normalization": "literal",
    "observer": "policy-ranked saturation",
    "provenance": {
      "extractor": "Theory236TypedCoordinate/v1",
      "path": "theory236-search.json",
      "source_digest": "daa26924a8d7276dfdbd21049a9713d7ba5599443089b0d3a66fa63e0a28b9f7"
    },
    "raw_value_hash": "c5427530ff05eeb22cc2903a63bc4d98d1627e0bcc39c515cf4db96ff39db8e7",
    "schema": "Theory236-coordinate-object-v1",
    "semantic_hash": "96173e4914e72bd0a14b2b84dd48ccd93e02c1f1cba5475751fa25473ffea1d3",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "9ef201aa64aad33da1fdf77012364c695bcc2b4912bc199626d4f4187002fc74",
    "values": [
      479,
      63,
      542,
      61,
      18
    ]
  }
}
```

## coord-t236-adjudication

```json
{
  "record_id": "coord-t236-adjudication",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory236-coordinate-delta.json",
      "segment_line": 17
    },
    "ordinal": 335,
    "path": "theory236-coordinate-delta.jsonl",
    "sha256": "8a127e21a5b080faf4d111dc5c37ae6e22a112d924a4aa14a954e0927cd94186"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 17
  },
  "payload_sha256": "245a739e869e74e85c8ac59b737ab1e7540eff2807cdcf2d2eacd9ea16aa3a4d",
  "payload": {
    "authority": "manual-scoped",
    "axes": [
      {
        "labels": [
          "search",
          "literature",
          "admitted-search",
          "retained-search",
          "false-identifications"
        ],
        "name": "component"
      }
    ],
    "carrier": "search and literature portfolio",
    "coefficient": "Z or exact count",
    "coordinate_type": "CandidateDecisionProfile",
    "guards": [],
    "id": "coord-t236-adjudication",
    "normalization": "literal",
    "observer": "manual adjudication",
    "provenance": {
      "extractor": "Theory236TypedCoordinate/v1",
      "path": "theory236-adjudication.json",
      "source_digest": "d9897d157f05c800081061e80bea57f3a922c394fccfcf3da8eabb816fa4ce28"
    },
    "raw_value_hash": "6be9a5609e2e98fddc8f0f6a3aa7e5d472daab0067e7a9cbf089920ad1ed98ea",
    "schema": "Theory236-coordinate-object-v1",
    "semantic_hash": "a965d75118b2de31fe2507bb4f26776a3d34463ed14319b68f4bdf10ae553225",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "83ce7f2f89e0074d7572c851621b93accb8b7bdf498b848746d7327a4de25987",
    "values": [
      61,
      12,
      45,
      16,
      28
    ]
  }
}
```

## coord-t236-halo

```json
{
  "record_id": "coord-t236-halo",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory236-coordinate-delta.json",
      "segment_line": 18
    },
    "ordinal": 336,
    "path": "theory236-coordinate-delta.jsonl",
    "sha256": "8a127e21a5b080faf4d111dc5c37ae6e22a112d924a4aa14a954e0927cd94186"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 18
  },
  "payload_sha256": "d7a06d37e2073e3b0490321cccee60475d0841e468bbcbdf3912188eea902a55",
  "payload": {
    "authority": "manual-advisory",
    "axes": [
      {
        "labels": [
          "obligations",
          "structural-advances",
          "hard-discharges"
        ],
        "name": "component"
      }
    ],
    "carrier": "four standing benchmark clients",
    "coefficient": "Z or exact count",
    "coordinate_type": "BenchmarkHaloProfile",
    "guards": [],
    "id": "coord-t236-halo",
    "normalization": "literal",
    "observer": "blind-first halo",
    "provenance": {
      "extractor": "Theory236TypedCoordinate/v1",
      "path": "theory236-halo.json",
      "source_digest": "175f220633964ea18c781cf74fa7d9c5776023952c69d87a1ff9014a62f91cc0"
    },
    "raw_value_hash": "cc9929570ec0aed9af1af185b18068ca13e898730e6b73fe1aa9f1ac5b7add27",
    "schema": "Theory236-coordinate-object-v1",
    "semantic_hash": "e8532f7f9ff29c8a6a4c34f9448ca7b96b4a96f4cb8f949f047b9a2e3d7b29fb",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "583cec3470fc3d4d0671fd1865852518bd4b6ae24b5ad97ce3edcc2c8d886c54",
    "values": [
      15,
      6,
      0
    ]
  }
}
```

## coord-t237-response

```json
{
  "record_id": "coord-t237-response",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory237-coordinate-delta.json",
      "segment_line": 8
    },
    "ordinal": 346,
    "path": "theory237-coordinate-delta.jsonl",
    "sha256": "b904184b87bc78d56671a4bdbe724a9328a57977fc7bef5c551e84100edab24c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 8
  },
  "payload_sha256": "5b6f02e981378f7da700a2df20104e080b6b6176e35340056afb1d523bf92ae9",
  "payload": {
    "authority": "finite-exact",
    "axes": [
      {
        "labels": [
          "rank",
          "deck-pair-checks",
          "circle-H0",
          "circle-H1"
        ],
        "name": "component"
      }
    ],
    "carrier": "rank-six Pascal response local system",
    "coefficient": "Z or exact count",
    "coordinate_type": "FlatResponseLocalSystemProfile",
    "guards": [
      "not a flat connection for arbitrary EML DAGs"
    ],
    "id": "coord-t237-response",
    "normalization": "literal",
    "observer": "Pascal translation holonomy",
    "provenance": {
      "extractor": "Theory237TypedCoordinate/v1",
      "path": "theory237-mathematics.json",
      "source_digest": "2075672213d746517dcaee15d70b72ee6a80c84654b82a33620104fc3dcb88d3"
    },
    "raw_value_hash": "22ff93063e07ddc85a92c4323ce3292de97e9fb45b3974c5109db463d165270b",
    "schema": "Theory237-coordinate-object-v1",
    "semantic_hash": "8111fa47bf475aac85d7390cced387679d632c68cc1f1d6b7b1e7067b73a3cbc",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "19a19f8799beeee143a74dc31195c54467789fd104bb27ca05be11870680c4ae",
    "values": [
      6,
      49,
      1,
      1
    ]
  }
}
```

## coord-t238-trajectories

```json
{
  "record_id": "coord-t238-trajectories",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory238-coordinate-delta.json",
      "segment_line": 1
    },
    "ordinal": 355,
    "path": "theory238-coordinate-delta.jsonl",
    "sha256": "2be5458114a5dd71f1aeb83c39dae4b83d7a4e7496b291edab002b6e9381439b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 1
  },
  "payload_sha256": "32e985ac8d14fd08e6e418398ba8139ed4423ebec24bf8179d5f2a70eb4d02ee",
  "payload": {
    "authority": "computational",
    "axes": [
      {
        "labels": [
          "records",
          "steps",
          "inherited-rules",
          "prospective-rich-records",
          "rich-fields"
        ],
        "name": "component"
      }
    ],
    "carrier": "Theory228--238 construction trajectories",
    "coefficient": "exact counts",
    "coordinate_type": "RichTrajectoryProfile",
    "guards": [],
    "id": "coord-t238-trajectories",
    "normalization": "literal exact",
    "observer": "censor-preserving ten-field export",
    "provenance": {
      "extractor": "Theory238TypedCoordinate/v1",
      "path": "theory238-trajectories.json",
      "source_digest": "74d299b4f9308529aab9b12c6c1b5c6fdaba23cbff0b09b582b68070eb56ef75"
    },
    "raw_value_hash": "9410a0cac4d29fd9a1c6a3518059cfab9b79fbc36342628c17720d4d2bcb699e",
    "schema": "Theory238-coordinate-object-v1",
    "semantic_hash": "88015b4a5afcee10f568ae279abe74faae0e57e8367a6ee6161225671451ce34",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "f0695e2809d15c0c40b43c0587b995ae3ce998a4052842efb085ea19388fd154",
    "values": [
      426,
      1511,
      491,
      59,
      10
    ]
  }
}
```

## coord-t238-adjudication

```json
{
  "record_id": "coord-t238-adjudication",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory238-coordinate-delta.json",
      "segment_line": 18
    },
    "ordinal": 372,
    "path": "theory238-coordinate-delta.jsonl",
    "sha256": "2be5458114a5dd71f1aeb83c39dae4b83d7a4e7496b291edab002b6e9381439b"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 18
  },
  "payload_sha256": "39b74bfce31358247e49e5780cd33b1b93db18f0d463a0170c71d58df5b90cf5",
  "payload": {
    "authority": "manual-scoped",
    "axes": [
      {
        "labels": [
          "candidate-decisions",
          "macro-decisions",
          "portfolio-reviews",
          "deck-reviews",
          "automatic-promotions"
        ],
        "name": "component"
      }
    ],
    "carrier": "Theory238 search and review portfolios",
    "coefficient": "exact counts",
    "coordinate_type": "ManualAdjudicationProfile",
    "guards": [],
    "id": "coord-t238-adjudication",
    "normalization": "literal exact",
    "observer": "manual authority firewall",
    "provenance": {
      "extractor": "Theory238TypedCoordinate/v1",
      "path": "theory238-adjudication.json",
      "source_digest": "55247b9ffae94dd135aa972f1438c9e686b7327128f2a369cee7617ed93a0d53"
    },
    "raw_value_hash": "208f361532f62176a450385d403d3efffae63bb18369bc7e473a5994a5db95d0",
    "schema": "Theory238-coordinate-object-v1",
    "semantic_hash": "7988029d40948e9ad4879b9da8de38782c4f6b747662b819b613be833e35ee2b",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "55f83f460a68d8444b4aa7fd85bf78f82e983048d3b08cdd177bdd667c33bc7d",
    "values": [
      83,
      8,
      32,
      16,
      0
    ]
  }
}
```

## coord-t239-blowup-chow-hodge

```json
{
  "record_id": "coord-t239-blowup-chow-hodge",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory239-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 378,
    "path": "theory239-coordinate-delta.jsonl",
    "sha256": "52cd2afc3add1bef54bd50af425651c5343c0eb4772ae12f3a758b0dfe26e8d8"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "2137c940b36579c5e4aa03a64a9f9c1312e30d63283a630bdadd520bf96fdb4f",
  "payload": {
    "authority": "mixed-exact-source",
    "axes": [
      {
        "labels": [
          "codimension-0",
          "codimension-1",
          "codimension-2",
          "codimension-3"
        ],
        "name": "component"
      }
    ],
    "carrier": "Bl_{P1}(P3)",
    "coefficient": "Q by codimension / even cohomological degree",
    "coordinate_type": "BlowupChowHodgeProfile",
    "guards": [
      "named orthogonal object",
      "does not discharge the universal Hodge benchmark"
    ],
    "id": "coord-t239-blowup-chow-hodge",
    "normalization": "literal exact",
    "observer": "matching Chow and Tate Hodge dimensions with identity cycle-class map on blow-up summands",
    "provenance": {
      "extractor": "Theory239TypedCoordinate/v1",
      "path": "theory239-hodge-mathematics.json",
      "source_digest": "eb5108903483033ff914e71ab2168b728a8e7112cfaea098485822512aaad08e"
    },
    "raw_value_hash": "e1e1fd09a006251985caf02a14574f7e6a7c37e8997353b83a88b9768076a030",
    "schema": "Theory239-coordinate-object-v1",
    "semantic_hash": "70b77c99290a477d15aaa7a52f27a13df7d027ea953fbac9b116fd4f68a64bab",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "1312f1ae5d31e783ced583f63c7cdb0bdf4001912dee938932ead2612a62ef36",
    "values": [
      1,
      2,
      2,
      1
    ]
  }
}
```

## coord-t240-semistable

```json
{
  "record_id": "coord-t240-semistable",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory240-coordinate-delta.json",
      "segment_line": 4
    },
    "ordinal": 388,
    "path": "theory240-coordinate-delta.jsonl",
    "sha256": "753670647ec8fabaf5ac462bec6c18c03d21096120b57b1efa292347e57a3a0d"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 4
  },
  "payload_sha256": "5f8addba024da91e8df8db999c64e6c8e41bc6f2bc83fc1f323af2eb0333bc09",
  "payload": {
    "authority": "mixed-exact-source",
    "axes": [
      "w-x",
      "w-y1",
      "w-y2",
      "w-y3",
      "w-y4",
      "degree",
      "components",
      "selected-rank"
    ],
    "carrier": "degree-eight weighted model",
    "coefficient": "declared per axis",
    "coordinate_type": "SemistableReceiverProfile",
    "guards": [],
    "id": "coord-t240-semistable",
    "normalization": "literal exact",
    "observer": "SemistableReceiverProfile",
    "provenance": {
      "extractor": "Theory240TypedCoordinate/v1",
      "path": "theory240-semistable.json",
      "source_digest": "2225d7d640f1ea1b226a490fb5ff0a4a0256847f4b633df24ec23e1a11ff8f6c"
    },
    "raw_value_hash": "b7f53211eea90665452f6eecb104edff613f81e09a62e65c891e8d4e35401043",
    "schema": "Theory240-coordinate-object-v1",
    "semantic_hash": "93413cf53b0d96f27997ecc97ed5186c9545363d86fc488060e6710305fcf790",
    "shape": [
      8
    ],
    "shape_hash": "a8f2ecf6c811b67c050190173c8b89ce2c99b7993d29235ff3bf656b6a2c505e",
    "symmetry": [],
    "typed_value_hash": "b2740af902625580b2b8b829e241bb8cfac4c13304f513f9a9eec23c3d039e32",
    "values": [
      4,
      1,
      1,
      1,
      1,
      8,
      2,
      49
    ]
  }
}
```

## coord-t240-categorical

```json
{
  "record_id": "coord-t240-categorical",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory240-coordinate-delta.json",
      "segment_line": 5
    },
    "ordinal": 389,
    "path": "theory240-coordinate-delta.jsonl",
    "sha256": "753670647ec8fabaf5ac462bec6c18c03d21096120b57b1efa292347e57a3a0d"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 5
  },
  "payload_sha256": "803a49c227a6d6bc79d5943f3a76f565c57c1efcd8d385ccbe0bec2a572cdbce",
  "payload": {
    "authority": "source-scoped-partial",
    "axes": [
      "degree",
      "variables",
      "gap",
      "complement-1",
      "complement-2",
      "selected-rank"
    ],
    "carrier": "hyperbolically stabilized split-octic LG family",
    "coefficient": "declared per axis",
    "coordinate_type": "RelativeOrlovProfile",
    "guards": [],
    "id": "coord-t240-categorical",
    "normalization": "literal exact",
    "observer": "RelativeOrlovProfile",
    "provenance": {
      "extractor": "Theory240TypedCoordinate/v1",
      "path": "theory240-categorical-lift.json",
      "source_digest": "a9741bf83467b167aafb4a7418d07758355c085209ebb521f878ce8cea8fc41c"
    },
    "raw_value_hash": "f8244da6416939121797da3da80f609dae71e9a5ae98180a3bd8113247ba2a66",
    "schema": "Theory240-coordinate-object-v1",
    "semantic_hash": "09d501651a37859fddc385085b69752575179853f123276970f31f16ebaba552",
    "shape": [
      6
    ],
    "shape_hash": "fe94b827f0455bee6f4a6a265286f827f18748ede569565ee827058085bad146",
    "symmetry": [],
    "typed_value_hash": "ed311c4b80690565a3740bf5aa25dcb7aa283c9b0c6da24854af5916a26c4bc8",
    "values": [
      8,
      6,
      2,
      -1,
      0,
      49
    ]
  }
}
```

## coord-t246-fermat-hodge

```json
{
  "record_id": "coord-t246-fermat-hodge",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory246-coordinate-delta.json",
      "segment_line": 1
    },
    "ordinal": 426,
    "path": "theory246-coordinate-delta.jsonl",
    "sha256": "3471ef097f082b4e08d231f46ebb53373cffc4591bb92ab3f639afbb2c4d6363"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 1
  },
  "payload_sha256": "294aa1a4b89126a4db52bcba08ef9f19623e1f54e6036e3b0ea9150ebf45df79",
  "payload": {
    "authority": "finite-character-plus-source-proof",
    "axes": [
      "primitive-Q-Hodge",
      "total-Q-Hodge",
      "primitive-C-h22",
      "total-C-h22"
    ],
    "carrier": "fixed Fermat octic fourfold H4",
    "coefficient": "declared per axis",
    "coordinate_type": "FermatOcticRationalHodgeProfile",
    "guards": [
      "same fixed Fermat octic X for the two join geometries and period square",
      "rational Hodge span is not arbitrary-octic Chow realization or nonsplit persistence",
      "prime adaptive normality requires a degree/height-uniform exceptional-mass certificate",
      "integer base and addressed numeral boundaries retained; gamma ratio is not a Fox-H contour",
      "search and learned ranking propose only; automatic_promotions=0"
    ],
    "id": "coord-t246-fermat-hodge",
    "normalization": "literal exact",
    "observer": "FermatOcticRationalHodgeProfile",
    "provenance": {
      "extractor": "Theory246TypedCoordinate/v1",
      "path": "theory246-fermat-characters.json",
      "source_sha256": "7b7ca67b2533190aec072eee368f0c7e7f14de10929a3fb64a2f326042c30af4"
    },
    "raw_value_hash": "b7a8031e699c9bdb8e49e19253e527abee9744a274549df23ed1e4627329a3d0",
    "schema": "Theory246-coordinate-object-v1",
    "semantic_hash": "dbdfa1a3714850267cd75cf4ad17d3bdc127d775130a75e9a786fe28fe17d3e9",
    "shape": [
      4
    ],
    "shape_hash": "46b1884167c4edd308bcf0c04163dd02d05c9742b35e86b57b5f7ed1b82f3850",
    "symmetry": [],
    "typed_value_hash": "33ed93dbba09036ee8be4ae60c914859eb50cb0cf13ec9b14f24423ce6802fd5",
    "values": [
      5881,
      5882,
      9331,
      9332
    ]
  }
}
```

## coord-t248-db-two-cell

```json
{
  "record_id": "coord-t248-db-two-cell",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory248-coordinate-delta.json",
      "segment_line": 4
    },
    "ordinal": 442,
    "path": "theory248-coordinate-delta.jsonl",
    "sha256": "18acdc78788838df02f7487958fdbe638db61e47cff4b5ba8455fc7cf358d695"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 4
  },
  "payload_sha256": "94a7ea44e393f0b030428cd8aaabe1fe89150170853e4377508732e401544f6c",
  "payload": {
    "authority": "receiver-local-restricted",
    "axes": [
      "source-cells",
      "degree-one-companion",
      "full-relative-comparison"
    ],
    "carrier": "chosen DB path-cdga cocycle and relative Hochschild two-cell",
    "coefficient": "declared per axis",
    "coordinate_type": "RestrictedDBMixedMapStatus",
    "guards": [
      "non-Fermat split-sum pencil is not a general nonsplit octic",
      "selected relative class is not the full four-character orbit space",
      "Q Chow coefficients are not Q(t) equation descent or integral saturation",
      "relative constant-unit regulator has zero collision boundary",
      "character transfer and geometric curve require graph pairing and blowup",
      "DB companion is chosen two-cell data, not a full mixed comparison",
      "deck, branch, orientation, Tate and 2-primary information retained",
      "search and policy propose only; automatic_promotions=0"
    ],
    "id": "coord-t248-db-two-cell",
    "normalization": "literal exact",
    "observer": "RestrictedDBMixedMapStatus",
    "provenance": {
      "extractor": "Theory248TypedCoordinate/v1",
      "path": "theory248-db-companion.md",
      "source_sha256": "4a8035d9e3071d0f5ae04824d3412b4993e00f5e85e378106e0eb77286e82827"
    },
    "raw_value_hash": "4618fb980d25a4f13b15ece3799bb61983c678fc1bcf1274183bb16e8a196abc",
    "schema": "Theory248-coordinate-object-v1",
    "semantic_hash": "fa9446c4fdb3b983335498811bc8121e15cd02ad584e87654c453a5423766f36",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "33c3ce1f6da62e40650a6b8cf4490a64dccb207bad6cff6ec916575e8d934175",
    "values": [
      2,
      1,
      0
    ]
  }
}
```

## coord-t248-search

```json
{
  "record_id": "coord-t248-search",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory248-coordinate-delta.json",
      "segment_line": 5
    },
    "ordinal": 443,
    "path": "theory248-coordinate-delta.jsonl",
    "sha256": "18acdc78788838df02f7487958fdbe638db61e47cff4b5ba8455fc7cf358d695"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 5
  },
  "payload_sha256": "6463e158a96ec0083189f92989991bafc0a9126dd986101bd9afe510377c3fea",
  "payload": {
    "authority": "proposal-computation",
    "axes": [
      "exact-checks",
      "automatic-promotions"
    ],
    "carrier": "Theory247 atlas plus Theory248 bounded preview",
    "coefficient": "declared per axis",
    "coordinate_type": "Theory248DrivenSearchProfile",
    "guards": [
      "non-Fermat split-sum pencil is not a general nonsplit octic",
      "selected relative class is not the full four-character orbit space",
      "Q Chow coefficients are not Q(t) equation descent or integral saturation",
      "relative constant-unit regulator has zero collision boundary",
      "character transfer and geometric curve require graph pairing and blowup",
      "DB companion is chosen two-cell data, not a full mixed comparison",
      "deck, branch, orientation, Tate and 2-primary information retained",
      "search and policy propose only; automatic_promotions=0"
    ],
    "id": "coord-t248-search",
    "normalization": "literal exact",
    "observer": "Theory248DrivenSearchProfile",
    "provenance": {
      "extractor": "Theory248TypedCoordinate/v1",
      "path": "theory248-search.json",
      "source_sha256": "3ecd850e02accf76758d6cddb6e30fb5844b53dad1d9e1da6d047373a01be492"
    },
    "raw_value_hash": "f3d4c1aeea46aa1c069574255e66e2d7a260b221fdb536147cc6703bf22f2dc7",
    "schema": "Theory248-coordinate-object-v1",
    "semantic_hash": "fe8081ce1b8ef77fc21c95737ac0142d35a5452bf9faed0f849730c34a63cda7",
    "shape": [
      2
    ],
    "shape_hash": "038966de9f6b9a901b20b4c6ca8b2a46009feebe031babc842d43690c0bc222b",
    "symmetry": [],
    "typed_value_hash": "25f1fc6554281e3110d1ae68bba8df83afa9510bfd8237b2ce88af7c7f28db25",
    "values": [
      19,
      0
    ]
  }
}
```

## coord-t249-mixed-period

```json
{
  "record_id": "coord-t249-mixed-period",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory249-coordinate-delta.json",
      "segment_line": 1
    },
    "ordinal": 444,
    "path": "theory249-coordinate-delta.jsonl",
    "sha256": "e5d8818c61fe148eb6ccfbd75a4f7f81acce708e07b163a460007da8e2f5e28c"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 1
  },
  "payload_sha256": "6a148a7c1f3e4695d75ba14be61bdd1fb91017f577c46a109b9dbef5b41e9153",
  "payload": {
    "authority": "receiver-local-proof-plus-formal-finite",
    "axes": [
      "nonzero-mixed-character-products",
      "zero-products",
      "reduced-split-axis"
    ],
    "carrier": "selected rational class in explicit smooth octic bidisc",
    "coefficient": "declared per axis",
    "coordinate_type": "LabelledMixedPeriodSupport",
    "guards": [
      "selected flat Hodge class is labelled; the obstruction applies only to the stated nonsplit bidisc",
      "curve-factor semistability and elliptic limit are not fourfold exceptional Chow or filtered-period comparison",
      "rank-two Gram Smith factors are not full Hodge-lattice saturation",
      "relative DB two-cell is not a full mixed-complex map",
      "FilteredSPC requires effective quotient, solved horizontal system and uniform positive difference gain",
      "ETP reduction order is not a certified additive filtration; retain all ordered routes and higher cells",
      "coefficient, branch, deck, orientation, Tate, 2-primary and native-realization guards retained",
      "search and policy propose only; automatic_promotions=0"
    ],
    "id": "coord-t249-mixed-period",
    "normalization": "literal exact",
    "observer": "LabelledMixedPeriodSupport",
    "provenance": {
      "extractor": "Theory249TypedCoordinate/v1",
      "path": "theory249-hodge-agent.json",
      "source_sha256": "541624c5f9431edfefd7cfb4620b38e490f1f19ad0b212239e9c541a207b72ec"
    },
    "raw_value_hash": "630b32be6d2eaad268efae2b0d583db7d596a99b12e41ea804352e7cae7c486b",
    "schema": "Theory249-coordinate-object-v1",
    "semantic_hash": "6a219a4fc82eb1d8ce4060f856bee52e5daea39a73ae259bfe0337d13f19c829",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "404a2321f527c8cbb6c585b8635ea3981dc3ed5cfbd7592fbf468f392bc661db",
    "values": [
      1,
      3,
      1
    ]
  }
}
```

## coord-t250-preprobe

```json
{
  "record_id": "coord-t250-preprobe",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory250-coordinate-delta.json",
      "segment_line": 4
    },
    "ordinal": 453,
    "path": "theory250-coordinate-delta.jsonl",
    "sha256": "ea19d58d27fba1605910c362dc0b2b415be22b922600c5a4e20dad7aff323b97"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 4
  },
  "payload_sha256": "2593f67f9b1fafa4979ce94e8d5186fef1399d091283dc04d6fbd29c035e161b",
  "payload": {
    "authority": "proposal-only-no-quality-inference",
    "axes": [
      "frozen-questions",
      "strict-retained-proposals",
      "abductive-retained-proposals"
    ],
    "carrier": "five frozen Theory250 questions under capped strict and abductive proposal arms",
    "coefficient": "integer counts",
    "coordinate_type": "FrozenQuestionProposalProfile",
    "guards": [
      "the Fermat-octic q screen is first-order and necessary only, not Hodge persistence",
      "fixed-fibre algebraic cycles do not supply a native relative cycle on the nonsplit family",
      "rational orbit packets, complex character counts, and integral saturation are distinct",
      "same-family period jets and native-cycle comparison remain open",
      "contract source anchors provide reviewed mechanisms, not transported target theorems",
      "hard coefficient, branch, object, grading, orientation and native-filler mismatches reject",
      "finite checkers act only on supplied matrices or finite spectral atoms",
      "search, feedback, literature and learned ranking never promote; automatic_promotions=0"
    ],
    "id": "coord-t250-preprobe",
    "normalization": "literal exact counts",
    "observer": "FrozenQuestionProposalProfile",
    "provenance": {
      "extractor": "Theory250TypedCoordinate/v1",
      "path": "theory250-preprobe.json",
      "source_sha256": "5530616e72f5c211b2fed87d63698c4c32520d701ffd9bc08a898ab8b65299e5"
    },
    "raw_value_hash": "8de394a2f1cdcce6cdc36fffb9cc29938247c124025676e49b55646779a168e4",
    "schema": "Theory250-coordinate-object-v1",
    "semantic_hash": "961677a49ba71d87e25aff50f1b920f0849f118b3a8d351b23a62bc6b9226a99",
    "shape": [
      3
    ],
    "shape_hash": "06d033ece6645de592db973644cf7357255f24536ff7b03c3b2ace10736f7636",
    "symmetry": [],
    "typed_value_hash": "c129490f38a048d2a393866a5c0cfa760bea0aee7b85d7e2b99e2b33212c37f3",
    "values": [
      5,
      10,
      12
    ]
  }
}
```

## coord-t252-metric-shortcut

```json
{
  "record_id": "coord-t252-metric-shortcut",
  "source_address": {
    "collection": "coordinates",
    "occurrence": {
      "introduced_by": "theory252-coordinate-delta.json",
      "segment_line": 3
    },
    "ordinal": 460,
    "path": "theory252-coordinate-delta.jsonl",
    "sha256": "23c1a55e2a90d255a4aa0d2d9e61c8f8ce42ab48890e35376ec98ecf7881e9f3"
  },
  "source_locator": {
    "json_pointer": "",
    "line": 3
  },
  "payload_sha256": "a2fa475e75f5de470deeac0effa5cb919d837097efbeb4927c12a6d2540d2bd2",
  "payload": {
    "authority": "proved-scoped-and-exact-finite",
    "axes": [
      "charts",
      "pushout-vertices",
      "chart-distance",
      "union-distance",
      "shortcut-residual"
    ],
    "carrier": "three unit-edge charts and five-vertex native union counterexample",
    "coefficient": "integer unit-edge metrics",
    "coordinate_type": "NativeGraphMetricDescentProfile",
    "guards": [
      "finite Sp4(3) apartment-normalizer chain map is not a lattice boundary map",
      "coefficient, orientation, occurrence, action and native receiver are retained",
      "FilteredSPC Hensel client is finite Q[t]/t^A with simple rational root",
      "conditional Lean prefix kernel is not a formal general Hensel theorem",
      "metric descent criterion assumes fixed pushout and original-length retention of chart edges",
      "ETP histories do not inherit an additive grade from leading-term order",
      "search candidates and source proximity do not promote; automatic_promotions=0"
    ],
    "id": "coord-t252-metric-shortcut",
    "normalization": "literal named exact counts/distances",
    "observer": "NativeGraphMetricDescentProfile",
    "provenance": {
      "extractor": "Theory252TypedCoordinate/v1",
      "path": "theory252-metric-descent.json",
      "source_sha256": "3f84e70925df1b358f5036329541b811c4aa25c86139225e338474b15d7a8816"
    },
    "raw_value_hash": "b46a12e85cb342babe9da3469b9f65d37b8060428898584ddd3ed0b040dabad6",
    "schema": "Theory252-coordinate-object-v1",
    "semantic_hash": "f29a58b27741f50106978e39c7db747fdb8a16b004f527824742e7eaa5046792",
    "shape": [
      5
    ],
    "shape_hash": "1ae3592f8248c3f879b56afe3f2ce6aad45ba898434796d35c565684397fb3e6",
    "symmetry": [],
    "typed_value_hash": "9ad0668a302b1b50474c6d88f00b1ac9e891d6651682b0a7c48bdd80340488ba",
    "values": [
      3,
      5,
      3,
      2,
      1
    ]
  }
}
```
