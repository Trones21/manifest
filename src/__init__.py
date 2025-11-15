"""
manifest package.

Generate repository manifests (Markdown, ASCII trees, etc)
using a pluggable scanner → model → renderer pipeline.
"""

__all__ = [
    "scan_directory",
    "ManifestNode",
    "DescriptionSpec",
]
