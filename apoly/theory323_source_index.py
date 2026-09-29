"""Current source/chart views share a bounded disk-backed atlas projection.
Historical retrieval methods and declaration classes are unchanged.
"""
from theory253_global_index import *
from theory323_cache import ManagedPersistentFederatedAtlas
from atlas_search_driver_v2 import AdaptiveAtlasSearchDriver
from atlas_search_driver_v3 import CoherentAdaptiveAtlasSearchDriver, CoherentAdapterRegistry

class ManagedGlobalMechanismIndex(GlobalMechanismIndex):
    def __init__(self, root: Path, *, atlas_manifest: str,
                 grammar_manifest: str, coordinate_meta: str,
                 reviewed_library: str, cache_dir: Path | None = None):
        self.root = Path(root)
        self.atlas = ManagedPersistentFederatedAtlas(self.root, atlas_manifest, cache_dir)
        try:
            input_pins = {path: sha_file(self.root / path) for path in
                          (grammar_manifest, coordinate_meta, reviewed_library)}
            self.grammar, self.grammar_handles = grammar_chain(self.root, grammar_manifest)
            self.coordinates, self.coordinate_handles = coordinate_chain(self.root, coordinate_meta)
            library = json.loads((self.root / reviewed_library).read_text())
            self.contracts = library["contracts"]
            self.contract_audit = validate_library(self.contracts, self.root)
            self.library_source = reviewed_library
            self.library_sha256 = input_pins[reviewed_library]
            self.grammar_sha256 = input_pins[grammar_manifest]
            self.coordinate_sha256 = input_pins[coordinate_meta]
            self.by_input = defaultdict(list)
            self.by_output = defaultdict(list)
            self.by_family = defaultdict(list)
            self.by_coordinate_type = defaultdict(list)
            self.sort_frequency = Counter()
            self.all_sorts = set()
            for row in self.grammar:
                inputs = row.get("input_sorts", ())
                if isinstance(inputs, str):
                    inputs = (inputs,)
                for sort in inputs:
                    self.by_input[str(sort)].append(row)
                if row.get("output_sort"):
                    self.by_output[str(row["output_sort"])].append(row)
                if row.get("family"):
                    self.by_family[str(row["family"])].append(row)
                self.all_sorts.update(map(str, inputs))
                if row.get("output_sort"):
                    self.all_sorts.add(str(row["output_sort"]))
            for sort in self.all_sorts:
                self.sort_frequency.update(sort_tokens(sort))
            for row in self.coordinates:
                self.by_coordinate_type[str(row.get("coordinate_type", "unspecified"))].append(row)
            self.reviewed_families = {row["family"] for row in self.contracts}
            self.contracts_by_family = defaultdict(list)
            for contract in self.contracts:
                self.contracts_by_family[contract["family"]].append(contract)
            self.indexed_total = sum(self.atlas.counts.values()) + len(self.grammar) + len(self.coordinates)
            # A digest observed only after parsing can describe newer bytes
            # than the index.  Retain pre-read pins and reject that transition.
            for path, expected in input_pins.items():
                if sha_file(self.root / path) != expected:
                    raise ValueError('auxiliary source changed during index construction: ' + path)
            for handle in (*self.grammar_handles.values(), *self.coordinate_handles.values()):
                if handle.source in input_pins and input_pins[handle.source] != handle.source_sha256:
                    raise ValueError('conflicting auxiliary source pins: ' + handle.source)
                input_pins[handle.source] = handle.source_sha256
            for path, expected in input_pins.items():
                if sha_file(self.root / path) != expected:
                    raise ValueError('auxiliary source changed during index construction: ' + path)
        except BaseException:
            self.atlas.connection.close()
            raise


class ManagedChartDriver(CoherentAdaptiveAtlasSearchDriver):
    def __init__(self, root, manifest, overlay=(), adapters=(),
                 commuting_squares=(), commuting_cubes=(), cache_dir=None):
        atlas=ManagedPersistentFederatedAtlas(root,manifest,cache_dir=cache_dir)
        try:
            AdaptiveAtlasSearchDriver.__init__(self,root,manifest,overlay,adapters,
                commuting_squares,atlas=atlas)
            self.registry=CoherentAdapterRegistry(adapters,commuting_squares,commuting_cubes)
            self._active_query=None
        except BaseException:
            atlas.connection.close()
            raise
