from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Literal, Optional


@dataclass
class DescriptionSpec:
    """
    Describes how to extract file descriptions.
    """

    mode: Literal["line_prefix", "between_delimiters", "custom"] = "line_prefix"

    # line_prefix mode
    line_prefixes: list[str] = field(default_factory=lambda: ["# FILE:", "// FILE:"])
    single_line: bool = True

    # between_delimiters mode
    delimiter: Optional[str] = None
    multiline: bool = True

    # custom mode
    extractor: Optional[Callable[[str], Optional[str]]] = None


def extract_description_from_text(text: str, spec: DescriptionSpec) -> Optional[str]:
    if spec.mode == "line_prefix":
        for line in text.splitlines():
            for prefix in spec.line_prefixes:
                if line.strip().startswith(prefix):
                    content = line.strip()[len(prefix):].strip()
                    return content or None
        return None

    elif spec.mode == "between_delimiters":
        if not spec.delimiter:
            raise ValueError("Delimiter required for between_delimiters mode")

        lines = text.splitlines()
        start = None

        for i, line in enumerate(lines):
            if spec.delimiter in line:
                start = i
                break

        if start is None:
            return None

        if not spec.multiline:
            after = lines[start].split(spec.delimiter, 1)[1].strip()
            return after or None

        for j in range(start + 1, len(lines)):
            if spec.delimiter in lines[j]:
                block = "\n".join(lines[start + 1:j]).strip()
                return block or None

        return None

    elif spec.mode == "custom":
        if not spec.extractor:
            raise ValueError("Custom mode requires extractor function")
        return spec.extractor(text)

    else:
        raise ValueError(f"Unknown description mode: {spec.mode}")


def extract_description_from_file(path, spec: DescriptionSpec) -> Optional[str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return None
    return extract_description_from_text(text, spec)
