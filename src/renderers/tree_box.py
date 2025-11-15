from __future__ import annotations

from typing import Optional

from manifest.model import ManifestNode


def render_tree_box(
    root: ManifestNode,
    *,
    depth: Optional[int] = None,
) -> str:
    """
    Box-drawing ASCII tree.
    """

    lines = []

    def walk(node: ManifestNode, prefix: str = "", is_last: bool = True, d: int = 0):
        if depth is not None and d > depth:
            return

        connector = "└─ " if is_last else "├─ "
        line_prefix = prefix + connector if d > 0 else ""

        if node.is_dir:
            lines.append(f"{line_prefix}{node.name}/")
        else:
            desc = f"  # {node.description}" if node.description else ""
            lines.append(f"{line_prefix}{node.name}{desc}")

        if node.children:
            next_prefix = prefix + ("   " if is_last else "│  ")
            for i, c in enumerate(node.children):
                walk(
                    c,
                    prefix=next_prefix,
                    is_last=(i == len(node.children) - 1),
                    d=d + 1,
                )

    walk(root)
    return "\n".join(lines)
