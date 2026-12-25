"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Grandpa is fast asleep in his armchair, party hat still on, while the
family freezes mid-surprise around him: one relative holds the cake
with lit candles, another grips balloons, a third has a party blower
half unrolled, and everyone is whisper-shouting so as not to wake him.
Little sleep symbols drift above his head.  The scene is drawn with
PIL shapes on a 1024x1024 canvas and saved as ``preview.png``.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
MAX_BYTES = 1024 * 1024

WALL = (246, 232, 210)
FLOOR = (188, 146, 104)
FLOOR_LINE = (162, 122, 82)
CHAIR = (150, 84, 78)
CHAIR_DARK = (122, 64, 60)
CHAIR_LIGHT = (176, 110, 100)
SKIN = (242, 196, 160)
SKIN_SHADE = (222, 170, 132)
GREY_HAIR = (226, 226, 228)
SWEATER = (86, 118, 140)
TROUSERS = (96, 88, 96)
SLIPPER = (120, 76, 56)
CAKE = (250, 240, 224)
ICING = (240, 150, 170)
CANDLE = (250, 220, 120)
FLAME = (252, 170, 60)
BALLOON_COLORS = [(226, 84, 84), (84, 150, 220), (250, 196, 80),
                  (120, 196, 130), (190, 130, 220)]


def font(size: int) -> ImageFont.FreeTypeFont:
    """Load DejaVu Sans Bold at the requested size."""
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(path, size)


def draw_room(draw: ImageDraw.ImageDraw) -> None:
    """Wall, skirting, floorboards and a round rug."""
    draw.rectangle([0, 0, CANVAS, 690], fill=WALL)
    draw.rectangle([0, 668, CANVAS, 692], fill=(220, 200, 170))
    draw.rectangle([0, 692, CANVAS, CANVAS], fill=FLOOR)
    for y in range(736, CANVAS, 56):
        draw.line([0, y, CANVAS, y], fill=FLOOR_LINE, width=3)
    draw.ellipse([190, 780, 834, 990], fill=(206, 120, 104))
    draw.ellipse([250, 806, 774, 964], fill=(222, 146, 124))


def draw_bunting(draw: ImageDraw.ImageDraw) -> None:
    """Two swags of triangular party bunting across the wall."""
    rng = random.Random(5)
    for base_y, sag in [(70, 90), (150, 70)]:
        points = []
        for step in range(33):
            x = step * CANVAS / 32
            y = base_y + sag * math.sin(math.pi * step / 32)
            points.append((x, y))
        draw.line(points, fill=(150, 120, 90), width=3)
        for index in range(1, 32, 2):
            x, y = points[index]
            color = BALLOON_COLORS[index % len(BALLOON_COLORS)]
            draw.polygon([(x - 24, y), (x + 24, y), (x, y + 52)],
                         fill=color)
    del rng


def draw_armchair(draw: ImageDraw.ImageDraw) -> None:
    """Grandpa's big wingback armchair in the centre."""
    draw.rounded_rectangle([330, 330, 694, 760], 60, fill=CHAIR_DARK)
    draw.rounded_rectangle([362, 362, 662, 640], 48, fill=CHAIR)
    draw.rounded_rectangle([300, 540, 404, 800], 44, fill=CHAIR)
    draw.rounded_rectangle([620, 540, 724, 800], 44, fill=CHAIR)
    draw.rounded_rectangle([386, 620, 638, 780], 36, fill=CHAIR_LIGHT)
    draw.rectangle([360, 780, 404, 836], fill=(96, 64, 44))
    draw.rectangle([620, 780, 664, 836], fill=(96, 64, 44))
    # Button tufting on the chair back.
    for x in (440, 512, 584):
        for y in (430, 510):
            draw.ellipse([x - 7, y - 7, x + 7, y + 7], fill=CHAIR_DARK)


def draw_grandpa(draw: ImageDraw.ImageDraw) -> None:
    """Asleep: head tipped back, mouth open, hands folded."""
    # Legs stretched out in front of the chair.
    draw.polygon([(430, 700), (500, 700), (486, 880), (414, 880)],
                 fill=TROUSERS)
    draw.polygon([(524, 700), (594, 700), (610, 880), (538, 880)],
                 fill=TROUSERS)
    draw.ellipse([392, 864, 500, 910], fill=SLIPPER)
    draw.ellipse([524, 864, 632, 910], fill=SLIPPER)
    # Sweater torso slumped into the cushions.
    draw.ellipse([404, 470, 620, 740], fill=SWEATER)
    draw.rectangle([404, 640, 620, 706], fill=SWEATER)
    # Arms resting on the chair arms, hands folded on the belly.
    draw.line([430, 540, 356, 640], fill=SWEATER, width=52)
    draw.line([594, 540, 668, 640], fill=SWEATER, width=52)
    draw.ellipse([332, 616, 384, 664], fill=SKIN)
    draw.ellipse([640, 616, 692, 664], fill=SKIN)
    draw.ellipse([472, 636, 552, 686], fill=SKIN)
    # Head tipped back against the chair.
    draw.ellipse([432, 330, 592, 516], fill=SKIN)
    # Grey hair at the sides and a bald crown.
    draw.ellipse([420, 360, 478, 486], fill=GREY_HAIR)
    draw.ellipse([546, 360, 604, 486], fill=GREY_HAIR)
    # Bushy eyebrows over firmly closed eyes.
    draw.arc([452, 402, 500, 440], start=200, end=340,
             fill=GREY_HAIR, width=10)
    draw.arc([524, 402, 572, 440], start=200, end=340,
             fill=GREY_HAIR, width=10)
    draw.arc([456, 416, 496, 448], start=15, end=165,
             fill=(90, 70, 60), width=5)
    draw.arc([528, 416, 568, 448], start=15, end=165,
             fill=(90, 70, 60), width=5)
    # Spectacles slipped down the nose.
    draw.ellipse([448, 412, 504, 462], outline=(80, 80, 88), width=4)
    draw.ellipse([520, 412, 576, 462], outline=(80, 80, 88), width=4)
    draw.line([504, 430, 520, 430], fill=(80, 80, 88), width=4)
    # Nose, moustache and open snoring mouth.
    draw.ellipse([496, 446, 528, 486], fill=SKIN_SHADE)
    draw.ellipse([462, 478, 562, 516], fill=GREY_HAIR)
    draw.ellipse([492, 500, 532, 540], fill=(120, 66, 62))
    # Party hat, slightly askew, with a pompom.
    draw.polygon([(462, 352), (560, 338), (530, 196)], fill=(226, 84, 84))
    draw.polygon([(486, 292), (546, 284), (538, 240), (502, 248)],
                 fill=(250, 220, 120))
    draw.ellipse([508, 168, 552, 212], fill=(250, 240, 224))


def draw_sleep_marks(draw: ImageDraw.ImageDraw) -> None:
    """Three drifting Z letters above the sleeping head."""
    for size, x, y in [(44, 620, 300), (62, 672, 238), (84, 736, 158)]:
        draw.text((x, y), "Z", font=font(size), fill=(110, 130, 170))


def draw_cake_bearer(draw: ImageDraw.ImageDraw) -> None:
    """Left relative tiptoeing in with the birthday cake."""
    # Body leaning forward on tiptoe.
    draw.polygon([(120, 560), (210, 540), (226, 800), (128, 812)],
                 fill=(96, 160, 130))
    draw.line([160, 800, 150, 920], fill=(70, 76, 96), width=34)
    draw.line([204, 796, 238, 912], fill=(70, 76, 96), width=34)
    draw.ellipse([118, 906, 186, 938], fill=(60, 52, 52))
    draw.ellipse([216, 898, 284, 930], fill=(60, 52, 52))
    # Head with a finger pressed to whispering lips.
    draw.ellipse([118, 420, 226, 540], fill=SKIN)
    draw.arc([112, 404, 232, 500], start=180, end=360,
             fill=(70, 48, 36), width=30)
    draw.ellipse([188, 470, 202, 486], fill=(60, 48, 44))
    draw.line([196, 500, 196, 536], fill=SKIN_SHADE, width=12)
    # Arms stretched out holding the cake tray.
    draw.line([196, 580, 300, 612], fill=(96, 160, 130), width=36)
    draw.ellipse([186, 616, 398, 648], fill=(190, 194, 200))
    # Two cake tiers with icing drips.
    draw.rounded_rectangle([212, 552, 372, 624], 14, fill=CAKE)
    draw.rounded_rectangle([212, 552, 372, 586], 14, fill=ICING)
    draw.rounded_rectangle([240, 496, 344, 560], 12, fill=CAKE)
    draw.rounded_rectangle([240, 496, 344, 526], 12, fill=ICING)
    for x in (252, 292, 332):
        draw.ellipse([x - 10, 516, x + 10, 544], fill=ICING)
    # Three lit candles.
    for x in (262, 292, 322):
        draw.rectangle([x - 6, 452, x + 6, 500], fill=CANDLE)
        draw.ellipse([x - 9, 420, x + 9, 454], fill=FLAME)
        draw.ellipse([x - 4, 432, x + 4, 452], fill=(255, 230, 160))


def draw_balloon_holder(draw: ImageDraw.ImageDraw) -> None:
    """Right relative clutching balloons, mid whisper-shout."""
    draw.polygon([(820, 552), (912, 566), (900, 806), (806, 796)],
                 fill=(220, 150, 70))
    draw.line([838, 796, 824, 918], fill=(84, 70, 92), width=34)
    draw.line([882, 800, 916, 910], fill=(84, 70, 92), width=34)
    draw.ellipse([792, 904, 860, 936], fill=(60, 52, 52))
    draw.ellipse([894, 896, 962, 928], fill=(60, 52, 52))
    # Head turned toward grandpa, mouth in a silent shout.
    draw.ellipse([800, 414, 912, 538], fill=SKIN)
    draw.arc([794, 398, 918, 494], start=180, end=360,
             fill=(40, 36, 40), width=30)
    draw.ellipse([820, 466, 836, 482], fill=(60, 48, 44))
    draw.ellipse([806, 494, 842, 530], fill=(140, 76, 70))
    # Raised arm holding balloon strings.
    draw.line([884, 570, 946, 452], fill=(220, 150, 70), width=36)
    draw.ellipse([928, 428, 968, 468], fill=SKIN)
    # The other hand cupped beside the mouth.
    draw.line([824, 580, 786, 522], fill=(220, 150, 70), width=34)
    draw.ellipse([762, 492, 806, 538], fill=SKIN)
    # Balloons bobbing overhead.
    spots = [(856, 250), (936, 300), (788, 316), (900, 168), (972, 200)]
    for index, (cx, cy) in enumerate(spots):
        color = BALLOON_COLORS[index % len(BALLOON_COLORS)]
        draw.line([948, 440, cx, cy + 74], fill=(120, 110, 100), width=2)
        draw.ellipse([cx - 56, cy - 70, cx + 56, cy + 70], fill=color)
        draw.ellipse([cx - 34, cy - 48, cx - 8, cy - 12],
                     fill=(255, 255, 255))
        draw.polygon([(cx - 8, cy + 68), (cx + 8, cy + 68),
                      (cx, cy + 84)], fill=color)


def draw_blower_kid(draw: ImageDraw.ImageDraw) -> None:
    """A child at the front, party blower half unrolled, frozen."""
    draw.polygon([(724, 742), (800, 742), (812, 920), (712, 920)],
                 fill=(90, 140, 210))
    draw.ellipse([712, 606, 812, 716], fill=SKIN)
    draw.arc([706, 590, 818, 678], start=180, end=360,
             fill=(96, 62, 40), width=26)
    draw.ellipse([736, 656, 750, 672], fill=(60, 48, 44))
    draw.ellipse([772, 656, 786, 672], fill=(60, 48, 44))
    # Blower pointing left toward grandpa, paper tongue unrolling.
    draw.line([724, 692, 640, 700], fill=(226, 84, 84), width=14)
    draw.polygon([(640, 688), (640, 714), (556, 726), (556, 676)],
                 fill=(250, 220, 120))
    draw.line([740, 770, 700, 712], fill=(90, 140, 210), width=30)
    draw.ellipse([682, 690, 722, 728], fill=SKIN)


def render() -> Image.Image:
    """Compose the surprise scene back to front."""
    image = Image.new("RGB", (CANVAS, CANVAS), WALL)
    draw = ImageDraw.Draw(image)
    draw_room(draw)
    draw_bunting(draw)
    draw_armchair(draw)
    draw_grandpa(draw)
    draw_sleep_marks(draw)
    draw_cake_bearer(draw)
    draw_balloon_holder(draw)
    draw_blower_kid(draw)
    return image


def main() -> None:
    image = render()
    target = Path(__file__).resolve().parent / "preview.png"
    image.save(target, format="PNG", optimize=True)
    size = target.stat().st_size
    if image.size != (CANVAS, CANVAS):
        raise ValueError(f"unexpected size {image.size}")
    if size > MAX_BYTES:
        raise ValueError(f"preview is {size} bytes, over 1 MiB")
    print(f"wrote {target} {image.size[0]}x{image.size[1]} PNG, {size} bytes")


if __name__ == "__main__":
    main()
