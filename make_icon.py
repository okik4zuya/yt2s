"""Generate icon.ico — red circle with white play triangle."""
import subprocess, sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "-q"])
    from PIL import Image, ImageDraw


def make_frame(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Red circle
    margin = size // 16
    draw.ellipse([margin, margin, size - margin - 1, size - margin - 1], fill=(220, 38, 38, 255))

    # White play triangle (pointing right)
    cx, cy = size / 2, size / 2
    h = size * 0.38
    w = h * 0.87  # equilateral-ish
    x0 = cx - w * 0.38
    pts = [
        (x0,        cy - h / 2),
        (x0,        cy + h / 2),
        (x0 + w,    cy),
    ]
    draw.polygon(pts, fill=(255, 255, 255, 255))

    return img


sizes = [16, 32, 48, 64, 128, 256]
frames = [make_frame(s) for s in sizes]
frames[0].save(
    "icon.ico",
    format="ICO",
    sizes=[(s, s) for s in sizes],
    append_images=frames[1:],
)
print("icon.ico written")
