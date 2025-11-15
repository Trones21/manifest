from __future__ import annotations

from typing import Iterable, Optional

from manifest.model import ManifestNode


def render_markdown_table(
    root: ManifestNode,
    *,
    depth: Optional[int] = None,
) -> str:
    """
    Produce a markdown table of files with descriptions.
    Directories are not included in the table.
    """
    rows = _collect_files(root, depth)
    lines = [
        "| File | Description |",
        "|------|-------------|",
    ]

    for node in rows:
        desc = node.description or "**⚠ missing description**"
        rel = node.rel_path.replace("|", "\\|")
        des = desc.replace("|", "\\|")
        lines.append(f"| `{rel}` | {des} |")

    return "\n".join(lines)


def _collect_files(root: ManifestNode, depth: Optional[int]) -> list[ManifestNode]:
    result = []

    def walk(node: ManifestNode, d: int):
        if depth is not None and d > depth:
            return

        if not node.is_dir:
            result.append(node)

        for c in node.children:
            walk(c, d + 1)

    walk(root, 0)
    return result
