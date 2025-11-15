from __future__ import annotations

from typing import Optional

from manifest.model import ManifestNode


def render_tree_indent(
    root: ManifestNode,
    *,
    depth: Optional[int] = None,
) -> str:
    """
    Two-space indentation tree with inline descriptions.
    """
    lines = []

    def walk(node: ManifestNode, d: int):
        if depth is not None and d > depth:
            return

        indent = "  " * d
        if node.is_dir:
            lines.append(f"{indent}{node.name}/")
        else:
            desc = f"  # {node.description}" if node.description else ""
            lines.append(f"{indent}{node.name}{desc}")

        for c in node.children:
            walk(c, d + 1)

    walk(root, 0)
    return "\n".join(lines)
