"""Create a compact social preview GIF from a Codex v2 pet atlas."""

from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "neymar" / "spritesheet.webp"
OUTPUT = ROOT / "docs" / "neymar-demo.gif"

CELL_W, CELL_H = 192, 208
SCALE = 3
CANVAS = (720, 720)
BACKGROUND = (16, 24, 32)


def frame(atlas: Image.Image, row: int, column: int) -> Image.Image:
    box = (column * CELL_W, row * CELL_H, (column + 1) * CELL_W, (row + 1) * CELL_H)
    return atlas.crop(box).convert("RGBA")


def compose(cell: Image.Image) -> Image.Image:
    sprite = cell.resize((CELL_W * SCALE, CELL_H * SCALE), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", CANVAS, BACKGROUND + (255,))
    x = (CANVAS[0] - sprite.width) // 2
    y = CANVAS[1] - sprite.height - 36
    canvas.alpha_composite(sprite, (x, y))
    return canvas.convert("P", palette=Image.Palette.ADAPTIVE, colors=256)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(ATLAS) as atlas:
        sequence = []
        # Calm opening, a friendly wave, then a football run.
        sequence += [(0, column) for column in range(7)]
        sequence += [(3, column) for column in range(4)] * 2
        sequence += [(1, column) for column in range(8)] * 2
        sequence += [(0, column) for column in range(7)]
        frames = [compose(frame(atlas, row, column)) for row, column in sequence]
        frames[0].save(
            OUTPUT,
            save_all=True,
            append_images=frames[1:],
            duration=120,
            loop=0,
            optimize=True,
        )
    print(f"created {OUTPUT} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
