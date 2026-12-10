#!/usr/bin/env python3
"""Validate HyperFrames custom registry manifest and all item manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
TYPE_DIRS = {
    "hyperframes:example": "examples",
    "hyperframes:block": "blocks",
    "hyperframes:component": "components",
}
FILE_TYPES = {
    "hyperframes:composition",
    "hyperframes:asset",
    "hyperframes:snippet",
    "hyperframes:style",
    "hyperframes:timeline",
}
ALLOWED_FILE_KEYS = {"path", "target", "type", "url"}


def is_safe_relative_target(target: str) -> bool:
    if not target or target.startswith(("/", "\\")):
        return False
    if re.match(r"^[A-Za-z]:[/\\]", target):
        return False
    parts = re.split(r"[/\\]", target)
    return ".." not in parts


def load_json(path: Path, errors: list[str]) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path}: invalid JSON ({exc})")
        return None
    if not isinstance(data, dict):
        errors.append(f"{path}: root must be a JSON object")
        return None
    return data


def validate_item(registry_dir: Path, name: str, item_type: str, errors: list[str]) -> None:
    type_dir = TYPE_DIRS[item_type]
    item_dir = registry_dir / type_dir / name
    item_manifest_path = item_dir / "registry-item.json"

    if not item_manifest_path.is_file():
        errors.append(f"{item_type}/{name}: missing {item_manifest_path}")
        return

    item = load_json(item_manifest_path, errors)
    if item is None:
        return

    for req in ("name", "type", "title", "description", "files"):
        if req not in item:
            errors.append(f"{item_manifest_path}: missing required field '{req}'")

    if item.get("name") != name:
        errors.append(f"{item_manifest_path}: name '{item.get('name')}' != '{name}'")
    if item.get("type") != item_type:
        errors.append(f"{item_manifest_path}: type '{item.get('type')}' != '{item_type}'")

    for text_field in ("title", "description"):
        val = item.get(text_field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{item_manifest_path}: '{text_field}' must be a non-empty string")

    if item_type == "hyperframes:component":
        if "dimensions" in item or "duration" in item:
            errors.append(
                f"{item_manifest_path}: hyperframes:component must not define 'dimensions' or 'duration'"
            )
    else:
        dims = item.get("dimensions")
        if (
            not isinstance(dims, dict)
            or set(dims.keys()) != {"width", "height"}
            or not isinstance(dims.get("width"), int)
            or not isinstance(dims.get("height"), int)
            or dims["width"] < 1
            or dims["height"] < 1
        ):
            errors.append(
                f"{item_manifest_path}: 'dimensions' must be {{width: int>=1, height: int>=1}}"
            )
        dur = item.get("duration")
        if not isinstance(dur, (int, float)) or isinstance(dur, bool) or dur <= 0:
            errors.append(f"{item_manifest_path}: 'duration' must be a number > 0")

    files = item.get("files")
    if not isinstance(files, list) or not files:
        errors.append(f"{item_manifest_path}: 'files' must be a non-empty array")
        return

    targets: list[str] = []
    for idx, entry in enumerate(files):
        if not isinstance(entry, dict):
            errors.append(f"{item_manifest_path}: files[{idx}] must be an object")
            continue
        extra_keys = set(entry.keys()) - ALLOWED_FILE_KEYS
        if extra_keys:
            errors.append(f"{item_manifest_path}: files[{idx}] has unknown keys {sorted(extra_keys)}")
        for req in ("path", "target", "type"):
            if not isinstance(entry.get(req), str) or not entry[req]:
                errors.append(f"{item_manifest_path}: files[{idx}].{req} must be a non-empty string")
        ftype = entry.get("type")
        if ftype not in FILE_TYPES:
            errors.append(f"{item_manifest_path}: files[{idx}].type '{ftype}' is invalid")
        target = entry.get("target", "")
        if isinstance(target, str) and not is_safe_relative_target(target):
            errors.append(f"{item_manifest_path}: files[{idx}].target '{target}' is unsafe")
        else:
            targets.append(target)

        url = entry.get("url")
        if url is not None:
            if not isinstance(url, str) or not url.startswith("https://"):
                errors.append(f"{item_manifest_path}: files[{idx}].url must start with https://")
        else:
            src_rel = entry.get("path", "")
            src_path = (item_dir / src_rel).resolve()
            if not src_path.is_file() or item_dir.resolve() not in src_path.parents:
                errors.append(
                    f"{item_manifest_path}: files[{idx}].path '{src_rel}' not found under {item_dir}"
                )

    if item_type == "hyperframes:example" and "index.html" not in targets:
        errors.append(f"{item_manifest_path}: hyperframes:example must include target 'index.html'")


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    registry_dir = repo_root / "registry"
    manifest_path = registry_dir / "registry.json"
    errors: list[str] = []

    if not manifest_path.is_file():
        print(f"ERROR: missing {manifest_path}", file=sys.stderr)
        return 1

    manifest = load_json(manifest_path, errors)
    if manifest is None:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    if not isinstance(manifest.get("name"), str) or not manifest["name"].strip():
        errors.append(f"{manifest_path}: 'name' must be a non-empty string")

    items = manifest.get("items")
    if not isinstance(items, list):
        errors.append(f"{manifest_path}: 'items' must be an array")
        items = []

    seen: set[tuple[str, str]] = set()
    registered_dirs: set[tuple[str, str]] = set()

    for idx, entry in enumerate(items):
        if not isinstance(entry, dict):
            errors.append(f"{manifest_path}: items[{idx}] must be an object")
            continue
        name = entry.get("name")
        item_type = entry.get("type")
        if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 128:
            errors.append(f"{manifest_path}: items[{idx}].name '{name}' is not valid kebab-case")
            continue
        if item_type not in TYPE_DIRS:
            errors.append(f"{manifest_path}: items[{idx}].type '{item_type}' is invalid")
            continue
        key = (item_type, name)
        if key in seen:
            errors.append(f"{manifest_path}: duplicate item {item_type}/{name}")
            continue
        seen.add(key)
        registered_dirs.add((TYPE_DIRS[item_type], name))
        validate_item(registry_dir, name, item_type, errors)

    for type_dir_name in TYPE_DIRS.values():
        type_dir = registry_dir / type_dir_name
        if not type_dir.is_dir():
            continue
        for child in sorted(type_dir.iterdir()):
            if child.is_dir() and (child / "registry-item.json").is_file():
                if (type_dir_name, child.name) not in registered_dirs:
                    errors.append(
                        f"orphan item directory {type_dir_name}/{child.name} is not listed in registry.json"
                    )

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(seen)} registry item(s) in {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
