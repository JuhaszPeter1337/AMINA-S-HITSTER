
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

# ==========================================
# 1. CANVAS SETTINGS
# ==========================================

DPI = 300
SCALE = DPI / 25.4

def mm(value):
    return round(value * SCALE)

CANVAS_WIDTH_MM = 700
CANVAS_HEIGHT_MM = 200

WIDTH = mm(CANVAS_WIDTH_MM)
HEIGHT = mm(CANVAS_HEIGHT_MM)

img = Image.new("RGB", (WIDTH, HEIGHT), (0, 0, 0))


# ==========================================
# 2. COLORS
# ==========================================

PINK = (255, 0, 150)
BLUE = (0, 200, 255)
WHITE = (255, 255, 255)


# ==========================================
# 3. PINK-TO-BLUE GRADIENT
# ==========================================

def create_gradient():

    gradient = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(gradient)

    for x in range(WIDTH):

        ratio = x / (WIDTH - 1)

        color = (
            int(PINK[0] * (1 - ratio) + BLUE[0] * ratio),
            int(PINK[1] * (1 - ratio) + BLUE[1] * ratio),
            int(PINK[2] * (1 - ratio) + BLUE[2] * ratio)
        )

        draw.line(
            (x, 0, x, HEIGHT),
            fill=color
        )

    return gradient


gradient = create_gradient()


# ==========================================
# 4. NEON FRAME
# ==========================================

def neon_rectangle(box, radius, thickness):

    mask = Image.new("L", (WIDTH, HEIGHT), 0)
    draw = ImageDraw.Draw(mask)

    draw.rounded_rectangle(
        box,
        radius=radius,
        outline=255,
        width=thickness
    )

    # Large outer glow
    large_glow = mask.filter(
        ImageFilter.GaussianBlur(mm(4))
    )

    # Smaller, brighter glow
    small_glow = mask.filter(
        ImageFilter.GaussianBlur(mm(1.5))
    )

    # Apply gradient glow
    img.paste(gradient, (0, 0), large_glow)
    img.paste(gradient, (0, 0), small_glow)

    # Sharp neon outline
    img.paste(gradient, (0, 0), mask)


# Outer frame
neon_rectangle(
    (
        mm(4),
        mm(4),
        WIDTH - mm(4),
        HEIGHT - mm(4)
    ),
    radius=mm(18),
    thickness=mm(1.5)
)


# ==========================================
# 5. NEON HORIZONTAL LINES
# ==========================================

def neon_line(x1, y1, x2, y2, color):

    mask = Image.new("L", (WIDTH, HEIGHT), 0)
    draw = ImageDraw.Draw(mask)

    draw.line(
        (x1, y1, x2, y2),
        fill=255,
        width=mm(1.5)
    )

    # Glow
    glow = mask.filter(
        ImageFilter.GaussianBlur(mm(3))
    )

    color_layer = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        color
    )

    img.paste(color_layer, (0, 0), glow)
    img.paste(color_layer, (0, 0), mask)


# Pink line on the left
neon_line(
    mm(30),
    mm(54),
    mm(251),
    mm(54),
    PINK
)

# Blue line on the right
neon_line(
    mm(449),
    mm(54),
    mm(670),
    mm(54),
    BLUE
)


# ==========================================
# 6. IMPORT ORIGINAL AMINA'S HITSTER LOGO
# ==========================================

hitster_image_path = Path("../game-pic/game2.png")

hitster_image = Image.open(
    hitster_image_path
).convert("RGBA")

# Maximum logo dimensions
max_width = mm(220)
max_height = mm(88)

# Get original dimensions
original_width, original_height = hitster_image.size

# Calculate scaling factor (allows enlargement AND reduction)
scale = min(
    max_width / original_width,
    max_height / original_height
)

# Resize while preserving aspect ratio
new_width = int(original_width * scale)
new_height = int(original_height * scale)

hitster_image = hitster_image.resize(
    (new_width, new_height),
    Image.Resampling.LANCZOS
)

# Center horizontally
logo_x = (WIDTH - hitster_image.width) // 2
logo_y = mm(10)

# Paste onto canvas
img.paste(
    hitster_image,
    (logo_x, logo_y),
    hitster_image
)

# ==========================================
# 7. CARD PLACEHOLDERS
# ==========================================

CARD_WIDTH = 63
CARD_HEIGHT = 86

CARD_GAP = 5

LEFT_MARGIN = 12.5
CARD_Y = 102

draw = ImageDraw.Draw(img)

for i in range(10):

    # Exact position in millimetres
    x = LEFT_MARGIN + i * (CARD_WIDTH + CARD_GAP)

    # Convert absolute coordinates to pixels
    x1 = mm(x)
    y1 = mm(CARD_Y)

    x2 = mm(x + CARD_WIDTH)
    y2 = mm(CARD_Y + CARD_HEIGHT)

    # Draw white card outline
    draw.rounded_rectangle(
        (x1, y1, x2, y2),
        radius=mm(3),
        outline=WHITE,
        width=mm(1.2)
    )


# ==========================================
# 8. SAVE PRINT-READY IMAGE
# ==========================================

OUTPUT_FILE = "Aminas_Hitster_Playmat.png"

img.save(
    OUTPUT_FILE,
    dpi=(DPI, DPI)
)

print("\n================================")
print(" AMINA'S HITSTER PLAYMAT")
print("================================")

print(f"Canvas: {CANVAS_WIDTH_MM} x {CANVAS_HEIGHT_MM} mm")
print(f"Resolution: {DPI} DPI")
print(f"Pixel dimensions: {WIDTH} x {HEIGHT}")
print("Cards: 10")
print(f"Card dimensions: {CARD_WIDTH} x {CARD_HEIGHT} mm")
print(f"Card spacing: {CARD_GAP} mm")
print(f"Left margin: {LEFT_MARGIN} mm")
print(f"Right margin: {LEFT_MARGIN} mm")

print("================================")
print(f"Saved: {OUTPUT_FILE}")
print("================================")
