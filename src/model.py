from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional


@dataclass
class ManifestNode:
    """
    Tree node representing either a file or a directory.

    Fields:
        path: full filesystem path
        rel_path: path relative to the root scan directory
        name: final component of the path
        is_dir: whether this node is a directory
        description: extracted description for files
        children: directory children (only if is_dir=True)
    """
    path: Path
    rel_path: str
    name: str
    is_dir: bool
    description: Optional[str] = None
    children: List["ManifestNode"] = field(default_factory=list)

    def add_child(self, node: "ManifestNode") -> None:
        self.children.append(node)

    def sort_children(self) -> None:
        self.children.sort(key=lambda n: (not n.is_dir, n.name))

    def find(self, rel_path: str) -> Optional["ManifestNode"]:
        """
        Find a node by relative path inside this tree.
        """
        if self.rel_path == rel_path:
            return self

        for child in self.children:
            res = child.find(rel_path)
            if res:
                return res
        return None
