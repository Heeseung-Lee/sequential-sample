"""Make the instruction slides of the sequential_sample experiment.

No shape checks in this variant, so there are 9 slides:
  1-3  copied unchanged from ../attention_cues/images/instruction (001-003)
  4    task (top image, then lower-left, then lower-right, one at a time; all stay on) drawn here
  5    how to learn (guess first, learn from feedback; worked example) drawn here
  6    finger placement (F and K only)         attention_cues 006 with E/O removed
  7    procedure                               drawn here
  8    payment                                 drawn here
  9    end                                     attention_cues 009 + completion-code warning
(1024 x 768, gray background, Helvetica, in the style of the originals)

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
N_TEST_BLOCKS = 1
N_TEST_TRIALS = 320
N_SCREEN_BLOCKS = 2
N_COMBO = (10, 6)  # correct in a row that pass screening block 1 / 2
N_SCREEN_MAX = (60, 80)  # trial cap of screening block 1 and 2
TIME_RESP = 2
DURATION_MIN = '30\u201340'
BASE_PAY = 10
SCREEN_BONUS = 0.5
FAIL_PAY = (1.0, 1.3)  # total paid when stopped in screening block 1 / 2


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
# the triangle in the experiment is 0.8 x the original: shrink it about its centroid
_cx, _cy = sum(p[0] for p in PLACES) / 3, sum(p[1] for p in PLACES) / 3
PLACES = [(round(_cx + 0.8 * (x - _cx)), round(_cy + 0.8 * (y - _cy))) for x, y in PLACES]
FRAC_PX = 175


def frac(i):
    return Image.open(os.path.join(HERE, 'fractals', '%d.png' % i)).convert('RGBA')


def mini_flag(fractal_imgs, places, height):
    im = FLAG.copy()
    for fractal_img, place in zip(fractal_imgs, places):
        f = fractal_img.resize((FRAC_PX, FRAC_PX), Image.LANCZOS)
        im.paste(f, (place[0] - FRAC_PX // 2, place[1] - FRAC_PX // 2), f)
    im = im.crop(FLAG_BOX)
    w = round(im.width * height / im.height)
    return im.resize((w, height), Image.LANCZOS)


def arrow(d, x0, x1, y):
    d.line([(x0, y), (x1 - 10, y)], fill=BLACK, width=4)
    d.polygon([(x1, y), (x1 - 14, y - 9), (x1 - 14, y + 9)], fill=BLACK)


def two_hands():
    """Left hand pressing F and right hand pressing K (index fingers), made from the
    hand-on-F drawing of the original task slide: the key letter is erased, the unit is
    mirrored for the right hand, and the letters are drawn again."""
    src = Image.open(os.path.join(SRC, 'instruction.004.jpeg')).convert('RGB')
    unit = src.crop((425, 566, 509, 690))       # F key with the hand pressing it
    ImageDraw.Draw(unit).rectangle([41, 11, 67, 32], fill=GRAY)   # erase the letter
    right = unit.transpose(Image.FLIP_LEFT_RIGHT)
    gap = 34
    out = Image.new('RGB', (2 * unit.width + gap, unit.height), GRAY)
    out.paste(unit, (0, 0))
    out.paste(right, (unit.width + gap, 0))
    d = ImageDraw.Draw(out)
    f = font(17)
    key_cx = 53.5                                 # key centre within the unit
    for letter, cx in (('F', key_cx), ('K', unit.width + gap + (unit.width - key_cx))):
        w = d.textlength(letter, font=f)
        d.text((cx - w / 2, 13), letter, font=f, fill=BLACK)
    return out


def slide4():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Task')
    center_lines(d, 72, [
        'On each trial, you will see a flag with three images.',
        'The top image appears first, then the two other images appear below it,',
        'one after the other. All three images stay on until you respond.',
        'After the third image appears, decide whether the flag belongs to',
        'Unit F or Unit K: press \u2018F\u2019 for Unit F and \u2018K\u2019 for Unit K',
        'within %d seconds. Feedback will tell you whether you were correct.' % TIME_RESP,
    ], F_BODY)
    fr = [frac(1), frac(3), frac(5)]
    hgt = 240
    flags = [mini_flag([fr[0]], [PLACES[0]], hgt),
             mini_flag([fr[0], fr[1]], [PLACES[0], PLACES[1]], hgt),
             mini_flag(fr, PLACES[:3], hgt)]
    fw = flags[0].width
    gapx = 90
    nf = len(flags)
    x0 = (W - (nf * fw + (nf - 1) * gapx)) // 2
    y0 = 262
    for k, fl in enumerate(flags):
        x = x0 + k * (fw + gapx)
        im.paste(fl, (x, y0))
        label = ['1st: top image', '2nd image', '3rd image'][k]
        lw = d.textlength(label, font=F_BODY_B)
        d.text((x + (fw - lw) / 2, y0 + hgt + 8), label, font=F_BODY_B, fill=BLACK)
        if k < nf - 1:
            arrow(d, x + fw + 18, x + fw + gapx - 14, y0 + hgt // 2)
    # both hands: left index finger on F, right index finger on K, under the third flag
    hands = two_hands()
    hx = W - 150 - hands.width
    im.paste(hands, (hx, 566))
    notes = ['All images stay on until you respond.',
             'Respond within %d s after the third image.' % TIME_RESP,
             'Images of the same kind always appear',
             'at the same place within a block.']
    for i, line in enumerate(notes):
        d.text((150, 566 + 23 * i), line, font=F_SMALL, fill=BLACK)
    return im


def slide_learn():
    # how to learn: everyone starts by guessing and learns from the feedback (no answers shown)
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'How to learn')
    center_lines(d, 72, [
        'At the start of each block, you will NOT know which flags belong to',
        'Unit F or Unit K. Everyone starts by guessing \u2014 this is expected.',
        'After each choice, the feedback tells you whether you were correct.',
        'The same flags come back many times, so use the feedback to work out',
        'which images go with each unit. For example:',
    ], F_BODY)
    fr = [frac(2), frac(4), frac(6)]
    hgt = 200
    fl = mini_flag(fr, PLACES[:3], hgt)
    fw = fl.width
    gapx = 170
    x0 = (W - (2 * fw + gapx)) // 2
    y0 = 236
    labels = [('Trial 1: you press F', 'Incorrect!', (190, 20, 20), 'So this flag belongs to Unit K.'),
              ('Later, the same flag: you press K', 'Correct!', (0, 120, 0), 'You have learned it!')]
    for k, (l1, l2, col, l3) in enumerate(labels):
        x = x0 + k * (fw + gapx)
        im.paste(fl, (x, y0))
        cx = x + fw / 2
        for j, (txt, f, c) in enumerate(((l1, F_SMALL, BLACK), (l2, F_BODY_B, col), (l3, F_SMALL, BLACK))):
            tw = d.textlength(txt, font=f)
            d.text((cx - tw / 2, y0 + hgt + 10 + 27 * j), txt, font=f, fill=c)
    arrow(d, x0 + fw + 30, x0 + fw + gapx - 30, y0 + hgt // 2)
    center_lines(d, 560, [
        'Each block uses a NEW set of images, so you will start by guessing',
        'again in every block. Your choices will get better as you learn.',
    ], F_BODY)
    return im


def slide_fingers():
    # attention_cues finger slide without the E/O (shape check) keys and text
    im = Image.open(os.path.join(SRC, 'instruction.006.jpeg')).convert('RGB')
    d = ImageDraw.Draw(im)
    f_key = font(22)
    # a plain key (R: x 350-412, y 265-327) with its letter erased, pasted over E and O
    plain = im.crop((350, 265, 413, 328))
    ImageDraw.Draw(plain).rectangle([4, 4, 58, 58], fill=GRAY)
    for x0, letter in ((280, 'E'), (700, 'O')):
        d.rectangle([x0 - 2, 263, x0 + 64, 330], fill=GRAY)
        im.paste(plain, (x0, 265))
        w = d.textlength(letter, font=f_key)
        d.text((x0 + 31 - w / 2, 284), letter, font=f_key, fill=BLACK)
    # text above the keyboard
    d.rectangle([0, 82, W, 180], fill=GRAY)
    center_lines(d, 86, [
        'Please keep your index fingers on their keys throughout the task:',
        '\u2018F\u2019 (left) for Unit F and \u2018K\u2019 (right) for Unit K.',
    ], F_BODY, gap=30)
    # legend: index fingers only, centred
    legend = im.crop((100, 545, 500, 585))
    d.rectangle([0, 540, W, 590], fill=GRAY)
    im.paste(legend, ((W - legend.width) // 2, 545))
    return im


def slide7():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Procedure')
    bullets(d, 74, 150, [
        (0, [('%d screening blocks.' % N_SCREEN_BLOCKS, True)]),
        (1, [('You must pass %s screening blocks to continue to the testing phase.'
              % ('both' if N_SCREEN_BLOCKS == 2 else 'all %d' % N_SCREEN_BLOCKS), False)]),
        (1, [('To pass the first block, make %d correct choices in a row within %d trials; to pass '
              'the second block, make %d correct choices in a row within %d trials. As soon as you do, '
              'the block ends immediately.'
              % (N_COMBO[0], N_SCREEN_MAX[0], N_COMBO[1], N_SCREEN_MAX[1]), False)]),
        (1, [('If you do not do so within this limit, your participation '
              'will end, and you will not continue to the remaining parts of the study.', False)]),
        (-1, []),
        (0, ([('1 testing block', True), (' of %d trials.' % N_TEST_TRIALS, False)] if N_TEST_BLOCKS == 1 else
             [('%d testing blocks' % N_TEST_BLOCKS, True), (', each consisting of %d trials.' % N_TEST_TRIALS, False)])),
        (-1, []),
        (0, [('Image timing: ', True), ('In every block, the top image appears first, and the two lower images then follow '
              'one after the other (lower left, then lower right). All images stay on until you respond. Keep your '
              'attention on the flag until the last image appears.', False)]),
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
        (1, [('If you do not pass the screening phase, you will receive $%.2f in total if the study ends in '
              'the first block, or $%.2f if it ends in the second block.' % FAIL_PAY, False)]),
        (1, [('These amounts meet Prolific\u2019s minimum hourly rate for the median time spent by '
              'participants who do not pass the screening phase.', False)]),
        (-1, []),
        (0, [('1 testing block' if N_TEST_BLOCKS == 1 else '%d testing blocks' % N_TEST_BLOCKS, True)]),
        (1, [('Your bonus for %s will depend on the percentage of correct choices (P). '
              % ('the testing block' if N_TEST_BLOCKS == 1 else 'each testing block') +
              'Chance performance is 50%.', False)]),
    ])
    y = center_lines(d, y + 2, [
        'P ≤ 60%: $0',
        '60% < P ≤ 70%: $0.5',
        '70% < P ≤ 80%: $1',
        '80% < P ≤ 90%: $1.5',
        '90% < P: $2',
    ], F_BODY)
    bullets(d, 74, y + 18, [
        (1, [((('If you complete the testing block, you will receive $%d plus your testing bonus.' if N_TEST_BLOCKS == 1 else
               'If you complete all testing blocks, you will receive $%d plus your total bonus in testing blocks.'))
              % BASE_PAY, False)]),
    ])
    return im


def slide_end():
    # attention_cues 009 (end of instructions) with the completion-code warning below
    im = Image.open(os.path.join(SRC, 'instruction.009.jpeg')).convert('RGB')
    d = ImageDraw.Draw(im)
    y = 500
    center_text(d, y, 'IMPORTANT', F_BODY_B)
    center_lines(d, y + 36, [
        'At the end of the study, you will be redirected to a Google Form',
        'with the Prolific completion code. If you do not submit this',
        'completion code on Prolific, you will receive NO payment at all.',
        'Please do NOT press Esc and wait until the very end.',
    ], F_BODY)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.startswith('instruction.'):
            os.remove(os.path.join(OUT, f))
    for src_n, n in ((1, 1), (2, 2), (3, 3)):
        shutil.copyfile(os.path.join(SRC, 'instruction.%03d.jpeg' % src_n), os.path.join(OUT, 'instruction.%03d.jpeg' % n))
    # slide7 = procedure, slide8 = payment (function names kept from the 9-slide version);
    # slide_learn (5) explains learning by trial and error (added after participant feedback)
    for n, fn in ((4, slide4), (5, slide_learn), (6, slide_fingers), (7, slide7), (8, slide8), (9, slide_end)):
        fn().save(os.path.join(OUT, 'instruction.%03d.jpeg' % n), quality=95)
    print('wrote', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
