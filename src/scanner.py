from __future__ import annotations

import fnmatch
import os
from pathlib import Path
from typing import Iterable, Optional

from .model import ManifestNode
from .description import DescriptionSpec, extract_description_from_file


def scan_directory(
    root: Path | str,
    *,
    exclude: Iterable[str] = (),
    desc_spec: Optional[DescriptionSpec] = None,
    include_hidden: bool = False,
    max_depth: Optional[int] = None,
) -> ManifestNode:
    """
    Scan a directory and produce a ManifestNode tree.

    exclude:
        List of glob patterns to omit (relative to root)
    desc_spec:
        How to extract file descriptions (default DescriptionSpec)
    max_depth:
        Optional maximum depth (0=root only, 1=children, etc)
    """

    if desc_spec is None:
        desc_spec = DescriptionSpec()

    root = Path(root).resolve()
    root_node = ManifestNode(
        path=root,
        rel_path=".",
        name=root.name,
        is_dir=True,
    )

    _scan_recursive(
        root=root,
        rel_node=root_node,
        base=root,
        exclude=exclude,
        desc_spec=desc_spec,
        include_hidden=include_hidden,
        depth=0,
        max_depth=max_depth,
    )

    root_node.sort_children()
    return root_node


def _skip(path: Path, root: Path, exclude: Iterable[str]) -> bool:
    rel = path.relative_to(root).as_posix()
    return any(fnmatch.fnmatch(rel, pat) for pat in exclude)


def _scan_recursive(
    *,
    root: Path,
    rel_node: ManifestNode,
    base: Path,
    exclude: Iterable[str],
    desc_spec: DescriptionSpec,
    include_hidden: bool,
    depth: int,
    max_depth: Optional[int],
) -> None:

    if max_depth is not None and depth >= max_depth:
        return

    for entry in os.scandir(root):
        entry_path = Path(entry.path)
        name = entry_path.name

        if not include_hidden and name.startswith("."):
            continue

        if _skip(entry_path, base, exclude):
            continue

        rel_path = entry_path.relative_to(base).as_posix()

        if entry.is_dir():
            node = ManifestNode(
                path=entry_path,
                rel_path=rel_path,
                name=name,
                is_dir=True,
            )
            rel_node.add_child(node)

            _scan_recursive(
                root=entry_path,
                rel_node=node,
                base=base,
                exclude=exclude,
                desc_spec=desc_spec,
                include_hidden=include_hidden,
                depth=depth + 1,
                max_depth=max_depth,
            )

            node.sort_children()

        else:
            desc = extract_description_from_file(entry_path, desc_spec)
            node = ManifestNode(
                path=entry_path,
                rel_path=rel_path,
                name=name,
                is_dir=False,
                description=desc,
            )
            rel_node.add_child(node)
