"""Make the instruction slides of the sequential_sample experiment.

Slides 1, 2, 3, 6 and 9 are copied unchanged from ../attention_cues/images/instruction.
Slides 4 (task: sequential images), 5 (shape check), 7 (procedure) and 8 (payment) are
drawn here (1024 x 768, gray background, Helvetica), in the style of the originals.

Run from this folder:  python3 make_instructions.py
"""
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'attention_cues', 'images', 'instruction')
OUT = os.path.join(HERE, 'instruction')
W, H = 1024, 768
GRAY = (128, 128, 128)
BLACK = (0, 0, 0)
FONT = '/System/Library/Fonts/Helvetica.ttc'

# study numbers shown on the slides (keep in step with main.js)
N_TEST_BLOCKS = 2
N_TEST_TRIALS = 120
N_SCREEN_BLOCKS = 3
N_COMBO = 7
N_SCREEN_MAX = 130
TIME_RESP = 3
N_PROBES = 2 * N_TEST_BLOCKS
N_PROBE_REJECT = 2
DURATION_MIN = '30\u201340'
BASE_PAY = 10
SCREEN_BONUS = 0.5
FAIL_PAY = 0.5


def font(size, bold=False):
    return ImageFont.truetype(FONT, size, index=(1 if bold else 0))


F_TITLE = font(30, True)
F_BODY = font(22)
F_BODY_B = font(22, True)
F_FOOT = font(19)
F_SMALL = font(18)
FOOTER = 'Press period (.) to continue or comma (,) to go back'


def blank():
    return Image.new('RGB', (W, H), GRAY)


def center_text(d, y, text, f, fill=BLACK):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)


def title_footer(d, title):
    center_text(d, 28, title, F_TITLE)
    center_text(d, 721, FOOTER, F_FOOT)


def center_lines(d, y, lines, f, gap=29):
    for line in lines:
        center_text(d, y, line, f)
        y += gap
    return y


def bullets(d, x, y, items, width=840, gap=30):
    """items: list of (level, [(text, bold), ...]); wraps at width px."""
    for level, runs in items:
        if level < 0:  # blank line
            y += gap * 0.7
            continue
        bx = x + level * 30
        tx = bx + 26
        d.text((bx, y), '•', font=F_BODY, fill=BLACK)
        cx = tx
        prev_f = None
        for text, bold in runs:
            f = F_BODY_B if bold else F_BODY
            if prev_f is not None and text[:1] in ',.;:':
                cx -= d.textlength(' ', font=prev_f)  # no space before punctuation
            prev_f = f
            for word in text.split(' '):
                if word == '':
                    continue
                ww = d.textlength(word + ' ', font=f)
                if (cx + ww) > (x + width) and cx > tx:
                    cx = tx
                    y += gap
                d.text((cx, y), word, font=f, fill=BLACK)
                cx += ww
        y += gap
    return y


# ---------- mini flags (for slide 4) ----------
FLAG = Image.open(os.path.join(HERE, 'flags', 'flag.jpeg')).convert('RGB')
FLAG_BOX = (281, 119, 736, 722)               # flag bounding box in flag.jpeg
# fractal places in flag.jpeg pixels: top, bottom-left, bottom-right (as on the old slides)
PLACES = [(531, 307), (448, 457), (606, 457)]
FRAC_PX = 175


def frac(i):
    return Image.open(os.path.join(HERE, 'fractals', '%d.png' % i)).convert('RGBA')


def mini_flag(fractal_img, place, height):
    im = FLAG.copy()
    if fractal_img is not None:
        f = fractal_img.resize((FRAC_PX, FRAC_PX), Image.LANCZOS)
        im.paste(f, (place[0] - FRAC_PX // 2, place[1] - FRAC_PX // 2), f)
    im = im.crop(FLAG_BOX)
    w = round(im.width * height / im.height)
    return im.resize((w, height), Image.LANCZOS)


def arrow(d, x0, x1, y):
    d.line([(x0, y), (x1 - 10, y)], fill=BLACK, width=4)
    d.polygon([(x1, y), (x1 - 14, y - 9), (x1 - 14, y + 9)], fill=BLACK)


def slide4():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Task')
    center_lines(d, 76, [
        'On each trial, you will see a flag with three images.',
        'The images appear one at a time, each at its own place on the flag.',
        'After the third image appears, decide whether the flag belongs to',
        'Unit F or Unit K: press ‘F’ for Unit F and ‘K’ for Unit K',
        'within %d seconds. Feedback will tell you whether you were correct.' % TIME_RESP,
    ], F_BODY)
    fr = [frac(1), frac(3), frac(5)]
    hgt = 260
    flags = [mini_flag(fr[k], PLACES[k], hgt) for k in range(3)]
    fw = flags[0].width
    gapx = 90
    x0 = (W - (3 * fw + 2 * gapx)) // 2
    y0 = 250
    for k, fl in enumerate(flags):
        x = x0 + k * (fw + gapx)
        im.paste(fl, (x, y0))
        center_label = ['1st image', '2nd image', '3rd image'][k]
        lw = d.textlength(center_label, font=F_BODY_B)
        d.text((x + (fw - lw) / 2, y0 + hgt + 10), center_label, font=F_BODY_B, fill=BLACK)
        if k < 2:
            arrow(d, x + fw + 18, x + fw + gapx - 14, y0 + hgt // 2)
    # hand on the F/K keys (from the original task slide) under the third flag
    hand = Image.open(os.path.join(SRC, 'instruction.004.jpeg')).convert('RGB').crop((415, 565, 585, 695))
    hx = x0 + 2 * (fw + gapx) + (fw - hand.width) // 2
    im.paste(hand, (hx, 568))
    d.text((x0 - 10, 590), 'Respond after the third image.', font=F_SMALL, fill=BLACK)
    d.text((x0 - 10, 616), 'Images of the same kind always appear', font=F_SMALL, fill=BLACK)
    d.text((x0 - 10, 640), 'at the same place within a block.', font=F_SMALL, fill=BLACK)
    return im


def slide5():
    # keep the flag drawing of the original shape-check slide; redraw the text above it
    im = Image.open(os.path.join(SRC, 'instruction.005.jpeg')).convert('RGB')
    d = ImageDraw.Draw(im)
    d.rectangle([0, 100, W, 395], fill=GRAY)
    center_lines(d, 118, [
        'At the start and at the end of each testing block, a white triangle or square',
        'will appear at the center of the flag.',
        'Just below it, the flag shows which key matches which shape;',
        'this mapping changes every time.',
        'Press the matching key, ‘E’ or ‘O’. There is no time limit and no feedback.',
        'These checks confirm that you are paying attention, so please answer carefully.',
    ], F_BODY)
    center_lines(d, 312, [
        'Important: if you answer %d or more of the %d shape checks incorrectly,' % (N_PROBE_REJECT, N_PROBES),
        'your submission will be rejected.',
    ], F_BODY_B)
    return im


def slide7():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Procedure')
    bullets(d, 74, 150, [
        (0, [('%d screening blocks.' % N_SCREEN_BLOCKS, True)]),
        (1, [('You must pass all three screening blocks to continue to the testing phase.', False)]),
        (1, [('To pass each block, make %d correct choices in a row within %d trials. '
              'As soon as you do, the block ends immediately.' % (N_COMBO, N_SCREEN_MAX), False)]),
        (1, [('If you do not make %d correct choices in a row within %d trials, your participation '
              'will end, and you will not continue to the remaining parts of the study.' % (N_COMBO, N_SCREEN_MAX), False)]),
        (-1, []),
        (0, [('%d testing blocks' % N_TEST_BLOCKS, True), (', each consisting of %d trials.' % N_TEST_TRIALS, False)]),
        (1, [('In the testing blocks, there may be a short pause between the three images. '
              'Keep your attention on the flag until the third image appears.', False)]),
        (-1, []),
        (0, [('In each block', True), (', you will learn a new set of emblems for Unit F and Unit K.', False)]),
        (-1, []),
        (0, [('Expected duration:', True), (' about %s min.' % DURATION_MIN, False)]),
    ])
    return im


def slide8():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Payment')
    y = bullets(d, 74, 108, [
        (0, [('%d screening blocks' % N_SCREEN_BLOCKS, True)]),
        (1, [('You will earn an additional $%.2f bonus for each screening block you pass.' % SCREEN_BONUS, False)]),
        (1, [('If you do not pass the screening phase, you will receive $%.2f plus any bonus you have earned.' % FAIL_PAY, False)]),
        (-1, []),
        (0, [('%d testing blocks' % N_TEST_BLOCKS, True)]),
        (1, [('Your bonus for each testing block will depend on the percentage of correct choices (P). '
              'Chance performance is 50%.', False)]),
    ])
    y = center_lines(d, y + 2, [
        'P ≤ 55%: −$0.5 (penalty)',
        '55% < P ≤ 60%: $0',
        '60% < P ≤ 75%: $0.5',
        '75% < P: $1',
    ], F_BODY)
    bullets(d, 74, y + 18, [
        (1, [('If you complete all testing blocks, you will receive $%d plus your total bonus in testing blocks. '
              'Any negative bonus will not reduce the $%d base payment. $%d base payment includes the $%.1f bonus '
              'earned during screening; it is not an additional payment on top of $%d.'
              % (BASE_PAY, BASE_PAY, BASE_PAY, N_SCREEN_BLOCKS * SCREEN_BONUS, BASE_PAY), False)]),
    ])
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for n in (1, 2, 3, 6, 9):
        name = 'instruction.%03d.jpeg' % n
        shutil.copyfile(os.path.join(SRC, name), os.path.join(OUT, name))
    for n, fn in ((4, slide4), (5, slide5), (7, slide7), (8, slide8)):
        fn().save(os.path.join(OUT, 'instruction.%03d.jpeg' % n), quality=95)
    print('wrote', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
