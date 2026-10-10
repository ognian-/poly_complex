"""INACTIVE draft: new one-shot owner over actual368 publication data and sources.

A new current-data Source and exact-ID display-family version are assembled
before sealing. Inherited native declarations and source federation stay intact.
Full authorization, row/posting/POLICY guards and permanent poisoning remain,
with extra current-source inventory/callable checks. Root must review and seal
all actual publication inputs before activation. This draft is not executed.
"""
from copy import deepcopy
import json
from theory257_adjudication import ROOT
from threading import RLock
from types import MappingProxyType

import theory367_live_search_current as legacy
import theory368_verified_pin_snapshot as planned_helper
import theory368_current_source as current_source
from continuation_search_extension import (
    extension_pins as continuation_extension_pins,
    verify_extension as continuation_verify_extension,
)
from verified_pin_snapshot import SnapshotRejected

EXTENSION_PATH='theory368-search-revision-dependencies.json'
EXTENSION_SHA='PENDING'
BACKEND_PATH='apoly/theory368_live_search_current.py'
HELPER_PATH='apoly/theory368_verified_pin_snapshot.py'
CONFIG_PATH='theory368-search-current-v1.json'
MANUAL_PATH='theory368-search-manual-v1.md'
CURRENT=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
             grammar='atlas-deltas/theory368/grammar-manifest.json',
             coordinates='theory368-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def _current_source_contract():
    return (current_source.Source, current_source.FamilyPortfolio,
            _code_identity(current_source.Source.__init__),
            _code_identity(current_source.Source.query),
            _code_identity(current_source.Source.verify_extra),
            _code_identity(current_source.Source._extra_data),
            _code_identity(current_source.activation),
            _code_identity(current_source.code_identity))


def verify_revision():
    continuation_verify_extension(EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH)
    manifest = json.loads((ROOT / EXTENSION_PATH).read_text())
    if (manifest.get('root_review_accepted') is not True
            or manifest.get('current') != CURRENT
            or type(manifest.get('native_rules')) is not int
            or type(manifest.get('native_interfaces')) is not int
            or manifest['native_rules'] != 427 or manifest['native_interfaces'] != 439
            or type(manifest.get('new_native_interfaces')) is not int
            or manifest['new_native_interfaces'] != 0):
        raise ValueError('root-reviewed current368 data and inherited427/439 declarations required')


def _code_identity(function):
    function = getattr(function, '__func__', function)
    return function, getattr(function, '__code__', None)


def _helper_contract():
    # Actual helper-module bindings are checked, rather than frozen imported
    # aliases that would fail to detect a module-global replacement.
    return (
        planned_helper.BatchPlannedSnapshot,
        planned_helper.LexicalPlan,
        planned_helper.LexicalShape,
        _code_identity(planned_helper.lexical_plan),
        _code_identity(planned_helper.BatchPlannedSnapshot.__init__),
        _code_identity(planned_helper.BatchPlannedSnapshot._batch),
        _code_identity(planned_helper.LexicalPlan.__init__),
        _code_identity(planned_helper.LexicalShape.__init__),
        planned_helper.Binding,
        planned_helper.RouteNode,
        planned_helper.VerifiedPinSnapshot,
        _code_identity(planned_helper.traced_binding),
        _code_identity(planned_helper.signature),
    )


class AtlasObjectBoundSearch(legacy.AtlasObjectBoundSearch):
    def __init__(self, *, given=(), use_catalogue=True, config=None,
                 verification_mode='metadata',
                 filesystem_guard=legacy.LOCAL_FILESYSTEM_GUARD):
        if config is not None and (
                type(config) is not dict or set(config) != set(CURRENT)
                or any(type(config[key]) is not str or config[key] != CURRENT[key]
                       for key in CURRENT)):
            raise ValueError('new current368 owner requires exact reviewed current368 data identity')
        if verification_mode not in ('metadata', 'full-sha'):
            raise ValueError('literal metadata or full-sha verification mode required')
        self._verification_lock = RLock()
        self._snapshot = None
        self._initializing = True
        self._failed = False
        self._strict_source_extension = verification_mode == 'full-sha'
        self._current365_source = None
        self._planned_snapshot_sealed = False
        verify_revision()
        try:
            # Begin at precisely the same historical Parent362 boundary as367.
            # Never run the initialized367 constructor and swap its snapshot.
            legacy.Parent.__init__(self, given=(), use_catalogue=False,
                                   config=deepcopy(config or CURRENT))
            self.native = legacy.native_engine(
                (legacy.catalogue() if use_catalogue else [])
                + deepcopy(list(given)))
            combined = dict(self._pins)
            for supplied in (
                legacy.previous_extension_pins(
                    legacy.PREVIOUS_EXTENSION_PATH, legacy.PREVIOUS_BACKEND_PATH),
                legacy.continuation_extension_pins(
                    legacy.EXTENSION366_PATH, legacy.BACKEND366_PATH),
                legacy.service_pins(), self.native._pins,
                legacy.extension_pins(legacy.EXTENSION_PATH, legacy.BACKEND_PATH),
                continuation_extension_pins(EXTENSION_PATH, BACKEND_PATH),
            ):
                for path, expected in supplied.items():
                    if path in combined and combined[path] != expected:
                        raise ValueError('conflicting inherited backend source pin: ' + path)
                    combined[path] = expected
            self._pins = MappingProxyType(combined)
            self._full_verify()
            eager = legacy.DirectQuestionSearch(self.config)
            try:
                for path, expected in eager.pins.items():
                    if self._pins.get(path) != expected:
                        raise ValueError('source dependency missing or changed: ' + path)
                self._full_verify()
            except BaseException:
                eager.close()
                raise
            self._eager = eager
            # New current368 wrapper, exact parent366 wrapper and358 source.
            self._current365_source = current_source.Source(
                legacy.InheritedSource366(legacy.SourceAncestor.source.fget(self), self),
                self)
            # Private construction capture: mandatory callbacks need these
            # fields. No public query/contract is exposed until the complete
            # planned snapshot has been initialized and identity-sealed below.
            self._capture_runtime_contract()
            if not self._strict_source_extension:
                self._snapshot = planned_helper.BatchPlannedSnapshot(
                    legacy._physical_pins(self._pins),
                    authorization=self._full_verify,
                    runtime_invariants=self._runtime_invariants,
                    filesystem_guard=filesystem_guard)
            else:
                self._full_verify()
                self._runtime_invariants()
            self._sealed_planned_snapshot = self._snapshot
            self._sealed_planned_snapshot_plan = (
                None if self._snapshot is None else self._snapshot._lexical_plan)
            self._planned_snapshot_sealed = True
            self._initializing = False
            self.verify()
        except BaseException:
            self._failed = True
            eager = getattr(self, '_eager', None)
            if eager is not None:
                eager.close()
                self._eager = None
            raise

    def _full_verify(self):
        legacy.AtlasObjectBoundSearch._full_verify(self)
        verify_revision()

    def _capture_runtime_contract(self):
        legacy.AtlasObjectBoundSearch._capture_runtime_contract(self)
        self._sealed_planned_activation = (
            EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH, HELPER_PATH,
            deepcopy(CURRENT), CONFIG_PATH, MANUAL_PATH)
        self._sealed_current_source_helper = _current_source_contract()
        self._sealed_planned_helper = _helper_contract()
        self._sealed_planned_owner_class = type(self)
        self._sealed_planned_owner_functions = tuple(_code_identity(fn) for fn in (
            type(self).__init__, type(self)._full_verify,
            type(self)._capture_runtime_contract, type(self)._runtime_invariants,
            verify_revision, _helper_contract, _code_identity, _current_source_contract,
        ))

    def _runtime_invariants(self):
        # Retains complete native427/439, current config, eager/source identity,
        # POLICY/rows/postings/family verification and inherited code guards.
        legacy.AtlasObjectBoundSearch._runtime_invariants(self)
        if (EXTENSION_PATH, EXTENSION_SHA, BACKEND_PATH, HELPER_PATH,
                CURRENT, CONFIG_PATH, MANUAL_PATH) != self._sealed_planned_activation:
            raise SnapshotRejected('planned batch owner activation changed')
        if _current_source_contract() != self._sealed_current_source_helper:
            raise SnapshotRejected('current368 Source class or helper code changed')
        self._current365_source.verify_extra()
        if _helper_contract() != self._sealed_planned_helper:
            raise SnapshotRejected('planned batch helper binding or code changed')
        if (type(self) is not self._sealed_planned_owner_class
                or tuple(_code_identity(fn) for fn in (
                    type(self).__init__, type(self)._full_verify,
                    type(self)._capture_runtime_contract, type(self)._runtime_invariants,
                    verify_revision, _helper_contract, _code_identity, _current_source_contract,
                )) != self._sealed_planned_owner_functions):
            raise SnapshotRejected('planned batch owner callable or code changed')
        if not self._initializing and not self._planned_snapshot_sealed:
            raise SnapshotRejected('planned snapshot identity seal missing')
        if (self._planned_snapshot_sealed
                and (self._snapshot is not self._sealed_planned_snapshot
                     or (self._snapshot is not None
                         and self._snapshot._lexical_plan
                             is not self._sealed_planned_snapshot_plan))):
            raise SnapshotRejected('planned snapshot instance replaced')
