"""Standalone candidate: lexical plans, never cached filesystem observations.

This does not install or modify a live owner. The parent initializer, hashing,
check transaction, and poisoning are inherited literally and unchanged.
"""
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
import os
import stat

from verified_pin_snapshot import (
    Binding, RouteNode, SnapshotRejected, VerifiedPinSnapshot, signature,
    traced_binding,
)


@dataclass(frozen=True)
class LexicalShape:
    requested_path: str
    resolved_path: str
    route_paths: tuple[str, ...]
    directory_paths: tuple[str, ...]


@dataclass(frozen=True)
class LexicalPlan:
    paths: tuple[str, ...]
    shapes: tuple[LexicalShape, ...]
    unique_nodes: tuple[str, ...]
    required_directories: frozenset[str]


def lexical_plan(paths):
    """Literal no-symlink branch of traced_binding, including repeated '..'."""
    paths = tuple(paths)
    shapes = []
    unique = dict.fromkeys(())
    required = set()
    for path in paths:
        if type(path) is not str or not Path(path).is_absolute():
            raise SnapshotRejected('explicit absolute physical pin path required')
        pending = list(Path(path).parts[1:])
        current = Path('/')
        route = ['/']
        directories = []
        for index, component in enumerate(pending):
            if component == '.':
                continue
            if component == '..':
                current = current.parent
                route.append(str(current))
                continue
            current = current / component
            route.append(str(current))
            if index + 1 < len(pending):
                directories.append(str(current))
                required.add(str(current))
        for node in route:
            unique[node] = None
        shapes.append(LexicalShape(path, str(current), tuple(route),
                                   tuple(directories)))
    return LexicalPlan(paths, tuple(shapes), tuple(unique), frozenset(required))


class BatchPlannedSnapshot(VerifiedPinSnapshot):
    """Only _batch is specialized; observations live in that call's dict."""
    def __init__(self, expected, **kwargs):
        self._lexical_plan = lexical_plan(expected)
        self._sealed_lexical_plan = self._lexical_plan
        super().__init__(expected, **kwargs)

    def _batch(self):
        self.statistics['metadata_batches'] += 1
        plan = self._lexical_plan
        if (plan is not self._sealed_lexical_plan
                or plan.paths != tuple(self.expected)):
            raise SnapshotRejected('lexical plan identity or expected route set changed')
        observed = {}
        for path in plan.unique_nodes:
            before = os.lstat(path)
            link = os.readlink(path) if stat.S_ISLNK(before.st_mode) else None
            after = os.lstat(path)
            if signature(before) != signature(after):
                raise SnapshotRejected('unstable route metadata: ' + path)
            value = RouteNode(path, signature(after), link)
            if link is not None:
                # Exact historical implementation, with a new per-batch cache.
                # Count this logical batch once, as the inherited version does.
                cache = {}
                return {pin: traced_binding(pin, cache) for pin in self.expected}
            if path in plan.required_directories and not stat.S_ISDIR(after.st_mode):
                raise SnapshotRejected('non-directory route component: ' + path)
            observed[path] = value
        result = {}
        for shape in plan.shapes:
            final = observed[shape.resolved_path]
            if not stat.S_ISREG(final.signature[3]):
                raise SnapshotRejected('regular physical pin required: '
                                       + shape.resolved_path)
            result[shape.requested_path] = Binding(
                shape.requested_path, shape.resolved_path,
                tuple(observed[path] for path in shape.route_paths),
                final.signature,
            )
        return result


def metadata_only_original(expected):
    """Uninitialized comparator, not an authorized or usable snapshot."""
    instance = object.__new__(VerifiedPinSnapshot)
    instance.expected = MappingProxyType(dict(expected))
    instance.statistics = dict(metadata_batches=0)
    return instance


def metadata_only_candidate(expected):
    """Uninitialized comparator, not an authorized or usable snapshot."""
    instance = object.__new__(BatchPlannedSnapshot)
    instance.expected = MappingProxyType(dict(expected))
    instance.statistics = dict(metadata_batches=0)
    instance._lexical_plan = lexical_plan(instance.expected)
    instance._sealed_lexical_plan = instance._lexical_plan
    return instance
