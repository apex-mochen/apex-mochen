"""Draw the animated Merge Garden from the ordered per-repository PR counts."""
from io import BytesIO
from math import ceil, log2, sin, tau

from PIL import Image, ImageDraw

COLORS = ["#72edd1", "#ffc97c", "#faa9ac", "#aeb7ff", "#82ceff"]
CAT = [
    "##...........##", "#w#.........#w#", "#wp#########pw#", "#wpwwwwwwwtwpw#",
    "#wwwwwwwwtttww#", "#wwwwwwwwwwtww#", "#ww##wwwww##ww#", "#ww##wwwww##ww#",
    "#wppwww#wwwppw#", "#wwwww#w#wwwww#", ".##wwwwwwwww##.", "..#bbbbbbbbb#..",
    "..#ttttttttt##.", "..#ww#www#ww#t#", "..####www####.#",
]
FUR = {"#": "#0b1424", "w": "#f1f1f8", "b": "#0f98ad", "t": "#55f1df", "p": "#fd9aa9"}


def render(counts):
    rows = ceil(len(counts) / 13)
    cols = ceil(len(counts) / rows)
    height = 126 + (rows - 1) * 100
    frames = []
    for step in range(48):
        a = step * tau / 48
        img = Image.new("RGB", (420, height))
        pen = ImageDraw.Draw(img)

        def box(x, y, w, h, color):
            x, y = round(x), round(y)
            pen.rectangle((x, y, x + w - 1, y + h - 1), fill=color)

        for y in range(height):
            box(0, y, 420, 1, tuple(b + v*y//height for b, v in [(16, 19), (25, 38), (55, 46)]))
        for i in range(54 * rows):
            x, y = (i*79 + 11) % 420, (i*i*53 + 13) % (height-32)
            bright = sin(2*a+i) > .7
            box(x, y, 1, 1, "#f4f9ff" if bright else "#6c86ad")
            if bright and i % 4 == 0:
                box(x-1, y, 3, 1, "#ffe8a1")
                box(x, y-1, 1, 3, "#ffe8a1")
        for i, x in enumerate(range(0, 420, 11)):
            top = height - round(27 + 11*sin(i*32) + 4*sin(i*63))
            box(x, top, 11, height-top, "#182945")
            for j in range(4):
                if (j+i) % 3 == 0:
                    box(x+3, top+3+j*5, 2, 2, "#355678")
        for row in range(rows):
            floor = 111 + row*100
            box(0, floor, 420, 15, "#0e1c35")
            box(0, floor, 420, 3, "#319887")
            box(0, floor+3, 420, 2, "#144952")
            for x in range(0, 420, 12):
                box(x, floor-3, 2, 3, "#4eb898")

        for i, n in enumerate(counts):
            row, col = divmod(i, cols)
            x = round(52 + (col+.5)*364/cols)
            base = 97 + 100*row
            h = min(60, round(11 + 7*log2(n+1)))
            y, dx = base-h, round(2*sin(a+i))
            box(x-10, base+4, 20, 10, "#a94d48")
            box(x-9, base+4, 15, 9, "#d97855")
            box(x-12, base, 24, 4, "#f79c69")
            box(x-9, base+1, 7, 1, "#fff1a7")
            for j in range(h):
                box(x-1+dx*j/h, base-j, 3, 1, "#66dd9d")
            for j in range(max(2, h//11)):
                b = base-6-j*9
                box(x+(1 if j%2 else -9), b-4, 9, 4, "#35ad87")
                box(x+(4 if j%2 else -10), b-6, 7, 4, "#86eba7")
            u, c = x+dx, COLORS[(i+1) % len(COLORS)]
            if i % 3 == 0:
                for ox, oy in ((6,0), (3,5), (-3,5), (-6,0), (-3,-5), (3,-5)):
                    box(u+ox-3, y+oy-3, 7, 7, c)
                box(u-3, y-3, 7, 7, "#f57760")
                box(u-2, y-2, 4, 4, "#ffe4a4")
            elif i % 3 == 1:
                box(u-6, y-7, 13, 10, c)
                for offset in (-8, -1, 5):
                    box(u+offset, y-10, 4, 9, c)
                box(u-4, y+2, 9, 3, c)
                box(u-4, y-5, 2, 5, "#fff6de")
            else:
                box(u-7, y-3, 15, 7, c)
                box(u-3, y-7, 7, 15, c)
                box(u-3, y-3, 7, 7, "#ffd96c")
                box(u-1, y-2, 3, 3, "#fff2b0")
            pen.text((x, y-20), str(n), anchor="mm", fill="#ecfbff", stroke_width=0)

        for j, line in enumerate(CAT):
            if j == 6 and step in (8, 9, 40):
                line = line.replace("#", "w")[1:-1].center(15, "#")
            for i, p in enumerate(line):
                if p in FUR:
                    box(13+i*2, height-46+j*2+round(sin(2*a)), 2, 2, FUR[p])
        x, y, f = 219+157*sin(a), 12+5*sin(2*a), round(3+2*sin(10*a))
        box(x-f, y-2, f, 5, "#ffafdb")
        box(x+2, y-2, f, 5, "#ffafdb")
        box(x, y, 2, 5, "#ffe991")
        frames.append(img.resize((840, height*2), Image.Resampling.NEAREST))
    buf = BytesIO()
    frames[0].save(buf, "GIF", save_all=True, append_images=frames[1:], loop=0, duration=90)
    return buf.getvalue()
