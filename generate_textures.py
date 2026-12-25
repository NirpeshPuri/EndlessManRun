# ============================================================
#  generate_textures.py
#  Location: endless_runner/generate_textures.py
#  Run once:  python generate_textures.py
#  Creates:   assets/textures/*.png
# ============================================================

import os
import random
from PIL import Image, ImageDraw, ImageFilter

TEX_DIR = os.path.join("assets", "textures")
os.makedirs(TEX_DIR, exist_ok=True)
SIZE = 256


def save(img, name):
    path = os.path.join(TEX_DIR, name)
    img.save(path)
    print(f"  [OK] {path}")


# ---------------- GRASS ----------------
def make_grass():
    img = Image.new("RGB", (SIZE, SIZE), (80, 140, 60))
    px = img.load()
    rng = random.Random(1)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-25, 25)
            r = max(0, min(255, base[0] + n))
            g = max(0, min(255, base[1] + n + 10))
            b = max(0, min(255, base[2] + n // 2))
            px[x, y] = (r, g, b)
    # add grass blades
    draw = ImageDraw.Draw(img)
    for _ in range(400):
        x = rng.randint(0, SIZE - 1)
        y = rng.randint(0, SIZE - 1)
        h = rng.randint(3, 8)
        shade = rng.randint(40, 140)
        draw.line([(x, y), (x + rng.randint(-2, 2), y - h)],
                  fill=(shade // 2, shade, shade // 3), width=1)
    save(img, "grass.png")


# ---------------- ROAD (asphalt) ----------------
def make_road():
    img = Image.new("RGB", (SIZE, SIZE), (70, 70, 75))
    px = img.load()
    rng = random.Random(2)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-15, 15)
            px[x, y] = (base[0] + n, base[1] + n, base[2] + n)
    # subtle cracks
    draw = ImageDraw.Draw(img)
    for _ in range(20):
        x, y = rng.randint(0, SIZE), rng.randint(0, SIZE)
        for _ in range(20):
            nx = x + rng.randint(-3, 3)
            ny = y + rng.randint(-3, 3)
            draw.line([(x, y), (nx, ny)], fill=(50, 50, 55), width=1)
            x, y = nx, ny
    save(img, "road.png")


# ---------------- TREE BARK ----------------
def make_bark():
    img = Image.new("RGB", (SIZE, SIZE), (110, 70, 40))
    px = img.load()
    rng = random.Random(3)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            # vertical streak pattern
            n = rng.randint(-20, 20)
            streak = ((x * 7) % 13 - 6) * 4
            r = max(0, min(255, base[0] + n + streak))
            g = max(0, min(255, base[1] + n // 2 + streak // 2))
            b = max(0, min(255, base[2] + n // 3))
            px[x, y] = (r, g, b)
    draw = ImageDraw.Draw(img)
    for _ in range(30):
        x = rng.randint(0, SIZE)
        draw.line([(x, 0), (x + rng.randint(-5, 5), SIZE)],
                  fill=(70, 40, 20), width=1)
    save(img, "bark.png")


# ---------------- LEAVES ----------------
def make_leaves():
    img = Image.new("RGB", (SIZE, SIZE), (40, 120, 50))
    px = img.load()
    rng = random.Random(4)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-30, 30)
            px[x, y] = (
                max(0, min(255, base[0] + n // 2)),
                max(0, min(255, base[1] + n + 10)),
                max(0, min(255, base[2] + n // 3)),
            )
    draw = ImageDraw.Draw(img)
    for _ in range(200):
        x, y = rng.randint(0, SIZE), rng.randint(0, SIZE)
        r = rng.randint(3, 8)
        c = (rng.randint(30, 90), rng.randint(120, 200), rng.randint(40, 90))
        draw.ellipse([x - r, y - r, x + r, y + r], fill=c)
    save(img, "leaves.png")


# ---------------- ROCK ----------------
def make_rock():
    img = Image.new("RGB", (SIZE, SIZE), (120, 120, 130))
    px = img.load()
    rng = random.Random(5)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-25, 25)
            px[x, y] = (base[0] + n, base[1] + n, base[2] + n)
    img = img.filter(ImageFilter.GaussianBlur(0.8))
    draw = ImageDraw.Draw(img)
    for _ in range(15):
        x, y = rng.randint(0, SIZE), rng.randint(0, SIZE)
        r = rng.randint(5, 20)
        draw.ellipse([x - r, y - r, x + r, y + r],
                     fill=(90, 90, 100), outline=(70, 70, 80))
    save(img, "rock.png")


# ---------------- CRATE (obstacle) ----------------
def make_crate():
    img = Image.new("RGB", (SIZE, SIZE), (140, 90, 50))
    draw = ImageDraw.Draw(img)
    # wood planks
    for y in range(0, SIZE, 32):
        draw.line([(0, y), (SIZE, y)], fill=(90, 55, 30), width=3)
    # vertical grain
    rng = random.Random(6)
    for _ in range(60):
        x = rng.randint(0, SIZE)
        draw.line([(x, 0), (x + rng.randint(-3, 3), SIZE)],
                  fill=(110, 70, 40), width=1)
    # metal borders
    draw.rectangle([0, 0, SIZE - 1, SIZE - 1], outline=(60, 40, 20), width=6)
    # dark rivets in corners
    for cx in (20, SIZE - 20):
        for cy in (20, SIZE - 20):
            draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(40, 40, 40))
    # warning stripes
    for i in range(4):
        draw.rectangle([30 + i * 50, SIZE // 2 - 8,
                        70 + i * 50, SIZE // 2 + 8],
                       fill=(200, 50, 50))
    save(img, "crate.png")


# ---------------- COIN ----------------
def make_coin():
    img = Image.new("RGB", (SIZE, SIZE), (255, 215, 0))
    draw = ImageDraw.Draw(img)
    # rim
    draw.ellipse([0, 0, SIZE - 1, SIZE - 1], fill=(200, 160, 0))
    draw.ellipse([10, 10, SIZE - 11, SIZE - 11], fill=(255, 225, 50))
    draw.ellipse([25, 25, SIZE - 26, SIZE - 26], fill=(240, 200, 40))
    # star
    cx, cy = SIZE // 2, SIZE // 2
    pts = []
    import math
    for i in range(10):
        ang = math.radians(i * 36 - 90)
        r = 70 if i % 2 == 0 else 30
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(255, 240, 120), outline=(180, 140, 20))
    save(img, "coin.png")


# ---------------- SHIRT (character torso) ----------------
def make_shirt():
    img = Image.new("RGB", (SIZE, SIZE), (50, 120, 200))
    draw = ImageDraw.Draw(img)
    # subtle stripe pattern
    for y in range(0, SIZE, 16):
        draw.line([(0, y), (SIZE, y)], fill=(40, 100, 180), width=4)
    # collar hint at top
    draw.rectangle([0, 0, SIZE, 30], fill=(30, 80, 150))
    save(img, "shirt.png")


# ---------------- JEANS ----------------
def make_jeans():
    img = Image.new("RGB", (SIZE, SIZE), (40, 60, 110))
    px = img.load()
    rng = random.Random(7)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-10, 10)
            px[x, y] = (base[0] + n, base[1] + n, base[2] + n)
    draw = ImageDraw.Draw(img)
    for _ in range(200):
        x = rng.randint(0, SIZE)
        draw.point((x, rng.randint(0, SIZE)), fill=(80, 100, 150))
    save(img, "jeans.png")


# ---------------- SKIN ----------------
def make_skin():
    img = Image.new("RGB", (SIZE, SIZE), (240, 190, 150))
    px = img.load()
    rng = random.Random(8)
    for y in range(SIZE):
        for x in range(SIZE):
            base = px[x, y]
            n = rng.randint(-6, 6)
            px[x, y] = (base[0] + n, base[1] + n, base[2] + n)
    save(img, "skin.png")


# ---------------- CLOUD ----------------
def make_cloud():
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    rng = random.Random(9)
    for _ in range(30):
        x = rng.randint(40, SIZE - 40)
        y = rng.randint(60, SIZE - 60)
        r = rng.randint(30, 70)
        draw.ellipse([x - r, y - r, x + r, y + r],
                     fill=(255, 255, 255, 220))
    img = img.filter(ImageFilter.GaussianBlur(3))
    save(img, "cloud.png")


# ---------------- SKY GRADIENT ----------------
def make_sky():
    img = Image.new("RGB", (SIZE, SIZE), (135, 206, 250))
    px = img.load()
    for y in range(SIZE):
        t = y / SIZE
        # top = deep blue, bottom = light
        r = int(90 + t * 90)
        g = int(160 + t * 70)
        b = int(230 + t * 20)
        b = min(255, b)
        for x in range(SIZE):
            px[x, y] = (r, g, b)
    save(img, "sky_gradient.png")


if __name__ == "__main__":
    print("Generating textures...")
    make_grass()
    make_road()
    make_bark()
    make_leaves()
    make_rock()
    make_crate()
    make_coin()
    make_shirt()
    make_jeans()
    make_skin()
    make_cloud()
    make_sky()
    print("\nDone! All textures saved in assets/textures/")
    print("Now run:  python runner.py")