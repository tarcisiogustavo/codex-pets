"""Validate Codex v2 pet manifests and spritesheets."""

import json
import sys
from pathlib import Path

from PIL import Image


CELL_WIDTH = 192
CELL_HEIGHT = 208
ATLAS_WIDTH = CELL_WIDTH * 8
ATLAS_HEIGHT = CELL_HEIGHT * 11


def validate(pet_dir: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = pet_dir / "pet.json"
    if not manifest_path.is_file():
        return [f"missing manifest: {manifest_path}"]

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid JSON in {manifest_path}: {exc}"]

    if manifest.get("id") != pet_dir.name:
        errors.append("manifest id must match its directory name")
    if manifest.get("spriteVersionNumber") != 2:
        errors.append("spriteVersionNumber must be 2")
    sprite_name = manifest.get("spritesheetPath")
    if not isinstance(sprite_name, str) or Path(sprite_name).name != sprite_name:
        errors.append("spritesheetPath must reference a file in the pet directory")
        return errors

    sprite_path = pet_dir / sprite_name
    if not sprite_path.is_file():
        errors.append(f"missing spritesheet: {sprite_path}")
        return errors

    try:
        with Image.open(sprite_path) as image:
            if image.size != (ATLAS_WIDTH, ATLAS_HEIGHT):
                errors.append(
                    f"spritesheet must be {ATLAS_WIDTH}x{ATLAS_HEIGHT}, got {image.size[0]}x{image.size[1]}"
                )
    except OSError as exc:
        errors.append(f"cannot read spritesheet: {exc}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    requested = [root / name for name in sys.argv[1:]]
    pet_dirs = requested or [
        path for path in root.iterdir() if path.is_dir() and (path / "pet.json").is_file()
    ]
    if not pet_dirs:
        print("No pet directories found.", file=sys.stderr)
        return 1

    failures = 0
    for pet_dir in sorted(pet_dirs):
        errors = validate(pet_dir)
        if errors:
            failures += 1
            print(f"FAIL {pet_dir.name}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {pet_dir.name}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
