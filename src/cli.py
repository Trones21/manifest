from __future__ import annotations

import argparse
from pathlib import Path

from manifest.scanner import scan_directory
from manifest.description import DescriptionSpec
from manifest.renderers.markdown import render_markdown_table
from manifest.renderers.tree_indent import render_tree_indent
from manifest.renderers.tree_box import render_tree_box


def main() -> None:
    parser = argparse.ArgumentParser("manifest", description="Generate repository manifests.")
    parser.add_argument("root", nargs="?", default=".", help="Directory to scan")

    parser.add_argument("--exclude", "-x", action="append", default=[], help="Glob exclude pattern")
    parser.add_argument("--depth", type=int, default=None, help="Max depth to traverse")

    parser.add_argument("--format", "-f",
                        choices=["markdown", "tree", "tree-box"],
                        default="markdown")

    # description extraction options
    parser.add_argument("--desc-mode", choices=["line_prefix", "between_delimiters", "custom"],
                        default="line_prefix")
    parser.add_argument("--desc-prefix", action="append", default=None,
                        help="Extra line prefixes for line_prefix mode")
    parser.add_argument("--desc-delimiter", default=None,
                        help="Delimiter for between_delimiters mode")

    args = parser.parse_args()

    # Build DescriptionSpec
    spec = DescriptionSpec(mode=args.desc_mode)

    if args.desc_prefix:
        spec.line_prefixes.extend(args.desc_prefix)

    if args.desc_mode == "between_delimiters":
        if not args.desc_delimiter:
            raise SystemExit("--desc-delimiter is required for between_delimiters mode")
        spec.delimiter = args.desc_delimiter

    # Scan tree
    tree = scan_directory(
        root=Path(args.root),
        exclude=args.exclude,
        desc_spec=spec,
        max_depth=args.depth,
        include_hidden=False,
    )

    # Render
    if args.format == "markdown":
        print(render_markdown_table(tree, depth=args.depth))
    elif args.format == "tree":
        print(render_tree_indent(tree, depth=args.depth))
    else:
        print(render_tree_box(tree, depth=args.depth))
