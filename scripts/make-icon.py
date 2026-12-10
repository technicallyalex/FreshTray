"""Render the FreshTray clock SVG to a multi-resolution Windows icon."""
from pathlib import Path
import struct

from PySide6.QtCore import QBuffer, QIODevice, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtSvg import QSvgRenderer


def png_at_size(renderer, size):
    image = QImage(size, size, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    with QPainter(image) as painter:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        renderer.render(painter)
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    if not image.save(buffer, "PNG"):
        raise OSError(f"Could not encode the {size}px icon.")
    return bytes(buffer.data())


def main():
    assets = Path(__file__).resolve().parents[1] / "src/assets"
    renderer = QSvgRenderer(str(assets / "brand/freshtray-icon.svg"))
    if not renderer.isValid():
        raise ValueError("The FreshTray clock SVG could not be loaded.")

    sizes = (16, 20, 24, 32, 40, 48, 64, 128, 256)
    frames = [png_at_size(renderer, size) for size in sizes]
    offset = 6 + 16 * len(sizes)
    entries = []
    for size, frame in zip(sizes, frames):
        dimension = 0 if size == 256 else size
        entries.append(struct.pack("<BBBBHHII", dimension, dimension, 0, 0, 1, 32, len(frame), offset))
        offset += len(frame)
    icon = struct.pack("<HHH", 0, 1, len(sizes)) + b"".join(entries + frames)
    (assets / "freshtray.ico").write_bytes(icon)


if __name__ == "__main__":
    main()
