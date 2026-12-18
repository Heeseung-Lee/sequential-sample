"""Make the instruction slides of the sequential_sample experiment.

No shape checks in this variant, so there are 9 slides:
  1-3  copied unchanged from ../attention_cues/images/instruction (001-003)
  4    task (top circle white, then all three images at once; white circles: screening top, testing top + lower-left) drawn here
  5    how to learn (guess first, learn from feedback; worked example) drawn here
  6    finger placement (F and K only)         attention_cues 006 with E/O removed
  7    procedure                               drawn here
  8    payment                                 drawn here
  9    end                                     attention_cues 009 + completion-code warning
(1024 x 768, gray background, Helvetica, in the style of the originals)

Run from this folder:  python3 make_instructions.py
"""
import os
from math import sqrt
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
N_TEST_BLOCKS = 4
N_TEST_TRIALS = 120  # per block (v10t: phases 20 / 50 / 50; v10s: 4 x 15 epochs, 3 phases of 40; v10q: 4 x 16 epochs; v10i: 4 x 15 epochs; v10b: 2 x 25 epochs; v10: 2 x 30; v9: 2 x 20; v5-v8: 1 x 320)
BONUS_SCALE = 0.5  # per-block bonus = table x BONUS_SCALE (main.js TEST_BONUS_SCALE)
N_SCREEN_BLOCKS = 2
N_COMBO = (10, 7)  # correct in a row that pass screening block 1 / 2 (v10; v9: 16; v8: 10, 6)
N_SCREEN_MAX = (80, 100)  # trial caps (v10v; v10s: 56, 90; v10n: 56, 112; v10m: 50, 100; v10: 70, 100; v9: 60; v8: 60, 80)
TIME_RESP = 4  # v10: from the images' onset (all three together)
DURATION_MIN = '38'
PHASE_ENDS = (20, 70)  # v10t: testing trials 1-20 top image only, 21-70 top + lower-left, 71-120 all three (v10s: 40, 80)
BASE_PAY = 10
SCREEN_BONUS = 0.5
FAIL_PAY = (1.0, 1.3)  # total paid when stopped in screening block 1 / 2 (v10s; v10m: 1.0, 1.5; v10b: 1.2, 1.7; v10: v9: 1.0)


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
# same proportions as main.js (ring radius 0.069; triangle side UNIT_H = unit_height, v10g 0.21),
# with RING_R = 0.46 * FRAC_PX pixels per 0.069 units, so the feedback text fits between the rings
UNIT_H = 0.21
_PX = round(0.46 * 110) / 0.069
_TY, _LY, _LX = UNIT_H / sqrt(3), UNIT_H / (2 * sqrt(3)), UNIT_H / 2
PLACES = [(round(_cx), round(_cy - _PX * _TY)), (round(_cx - _PX * _LX), round(_cy + _PX * _LY)),
          (round(_cx + _PX * _LX), round(_cy + _PX * _LY))]
FRAC_PX = 110  # v9: smaller so that the rings do not overlap (175 before)


def frac(i):
    return Image.open(os.path.join(HERE, 'fractals', '%d.png' % i)).convert('RGBA')


RING_R = round(0.46 * FRAC_PX)                # ring radius (main.js: 0.46 x the feature size)
RING_W = 7
RING_COLORS = {'gray': (70, 70, 70), 'white': (255, 255, 255), 'green': (127, 255, 0),
               'red': (255, 0, 0), 'yellow': (255, 255, 0)}


MSG_COLORS = {'green': (127, 255, 0), 'red': (255, 0, 0), 'yellow': (255, 255, 0)}


def mini_flag(fractal_imgs, places, height, ring=None, msg=None):
    """ring: one color for the three rings, or one per place (top, lower-left, lower-right;
    None = not drawn); msg: (text, color, size) of the feedback message drawn in the middle
    of the flag, between the top and the lower images (as in main.js)"""
    im = FLAG.copy()
    if ring is not None:   # an outline ring at each of the three places
        d = ImageDraw.Draw(im)
        cols = ring if isinstance(ring, (list, tuple)) else [ring] * 3
        for (x, y), c in zip(PLACES, cols):
            if c is not None:
                d.ellipse([x - RING_R, y - RING_R, x + RING_R, y + RING_R], outline=RING_COLORS[c], width=RING_W)
    for fractal_img, place in zip(fractal_imgs, places):
        f = fractal_img.resize((FRAC_PX, FRAC_PX), Image.LANCZOS)
        im.paste(f, (place[0] - FRAC_PX // 2, place[1] - FRAC_PX // 2), f)
    if msg is not None:
        d = ImageDraw.Draw(im)
        txt, col, size = msg
        f = font(size, True)
        cx = PLACES[0][0]
        cy = (PLACES[0][1] + PLACES[1][1]) / 2
        d.text((cx, cy), txt, font=f, fill=MSG_COLORS[col], anchor='mm',
               stroke_width=2, stroke_fill=(90, 90, 90))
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


FB_FONT = 64  # one font size for all feedback messages on the slides (v10o: Late! is short)


def slide4():
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'Task')
    center_lines(d, 68, [
        'The images of a flag appear at once and stay on until you respond.',
        'Press \u2018F\u2019 for Unit F or \u2018K\u2019 for Unit K within %g seconds of their onset.' % TIME_RESP,
    ], F_BODY)
    fr = [frac(1), frac(3), frac(5)]
    hgt = 210
    flags = [mini_flag([], [], hgt, None),  # v10u: empty flag, no ring
             mini_flag(fr, PLACES[:3], hgt, None)]
    fw = flags[0].width
    gapx = 110
    nf = len(flags)
    x0 = (W - (nf * fw + (nf - 1) * gapx)) // 2
    y0 = 150
    for k, fl in enumerate(flags):
        x = x0 + k * (fw + gapx)
        im.paste(fl, (x, y0))
        label = ['Trial start', 'Images: respond!'][k]
        lw = d.textlength(label, font=F_BODY_B)
        d.text((x + (fw - lw) / 2, y0 + hgt + 8), label, font=F_BODY_B, fill=BLACK)
        if k < nf - 1:
            arrow(d, x + fw + 18, x + fw + gapx - 14, y0 + hgt // 2)
    # feedback: a message in the middle of the flag, no circles (v10j)
    fb = [('green', 'Correct!', FB_FONT), ('red', 'Incorrect!', FB_FONT), ('yellow', 'Late!', FB_FONT)]
    fh = 230
    fbf = [mini_flag(fr, PLACES[:3], fh, None, (t, c, z)) for c, t, z in fb]
    fb = [(c, lab) for c, lab in zip([c for c, _, _ in fb], ['Correct', 'Incorrect', 'Too late'])]
    fx0 = 60
    fy = 440
    d.text((fx0, fy - 32), 'After your response, a message in the middle of the flag shows the result:', font=F_SMALL, fill=BLACK)
    for k, (fl, (c, lab)) in enumerate(zip(fbf, fb)):
        x = fx0 + k * (fl.width + 30)
        im.paste(fl, (x, fy))
        lw = d.textlength(lab, font=F_SMALL)
        d.text((x + (fl.width - lw) / 2, fy + fh + 4), lab, font=F_SMALL, fill=BLACK)
    # both hands: left index finger on F, right index finger on K
    hands = two_hands()
    hx = W - 130 - hands.width
    im.paste(hands, (hx, 500))
    return im


def slide_learn():
    # how to learn: everyone starts by guessing and learns from the feedback (no answers shown)
    im = blank()
    d = ImageDraw.Draw(im)
    title_footer(d, 'How to learn')
    center_lines(d, 72, [
        'At the start of each block, you will NOT know which flags belong to',
        'Unit F or Unit K. Everyone starts by guessing \u2014 this is expected.',
        'After each choice, a message tells you whether you were correct.',
        'The same flags come back many times, so use this feedback to work out',
        'which images go with each unit. For example:',
    ], F_BODY)
    fr = [frac(2), frac(4), frac(6)]
    hgt = 200
    fls = [mini_flag(fr, PLACES[:3], hgt, None, ('Incorrect!', 'red', FB_FONT)),
           mini_flag(fr, PLACES[:3], hgt, None, ('Correct!', 'green', FB_FONT))]
    fw = fls[0].width
    gapx = 170
    x0 = (W - (2 * fw + gapx)) // 2
    y0 = 236
    labels = [('Trial 1: you press F', 'Incorrect: wrong unit', (190, 20, 20), 'So this flag belongs to Unit K.'),
              ('Later, the same flag: you press K', 'Correct: right unit', (0, 120, 0), 'You have learned it!')]
    for k, (l1, l2, col, l3) in enumerate(labels):
        x = x0 + k * (fw + gapx)
        im.paste(fls[k], (x, y0))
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
        (1, [('You must pass both screening blocks to continue to the testing phase.', False)]),
        (1, [('To pass block 1, make %d correct choices in a row within %d trials; to pass block 2, '
              '%d in a row within %d trials. As soon as you do, the block ends immediately.'
              % (N_COMBO[0], N_SCREEN_MAX[0], N_COMBO[1], N_SCREEN_MAX[1]), False)]),
        (1, [('If you do not do so within this limit, your participation '
              'will end, and you will not continue to the remaining parts of the study.', False)]),
        (-1, []),
        (0, ([('1 testing block', True), (' of %d trials.' % N_TEST_TRIALS, False)] if N_TEST_BLOCKS == 1 else
             [('%d testing blocks' % N_TEST_BLOCKS, True), (', each consisting of %d trials.' % N_TEST_TRIALS, False)])),
        (-1, []),
        (0, [('Image timing: ', True), ('In every block, the images appear at once and stay on until you respond. '
              'In each testing block, only the top image appears in trials 1-%d, the top and lower-left '
              'images in trials %d-%d, and all three images from trial %d. Respond within %g seconds.'
              % (PHASE_ENDS[0], PHASE_ENDS[0] + 1, PHASE_ENDS[1], PHASE_ENDS[1] + 1, TIME_RESP), False)]),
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
        (1, [('If you do not pass screening block 1, you will receive $%.2f in total; if you pass block 1 '
              'but not block 2, $%.2f in total.' % FAIL_PAY, False)]),
        (1, [('These amounts meet Prolific\u2019s minimum hourly rate for the median time spent by '
              'participants who do not pass the screening phase.', False)]),
        (-1, []),
        (0, [('1 testing block' if N_TEST_BLOCKS == 1 else '%d testing blocks' % N_TEST_BLOCKS, True)]),
        (1, [('Your bonus for %s will depend on the percentage of correct choices (P). '
              % ('the testing block' if N_TEST_BLOCKS == 1 else 'each testing block') +
              'Chance performance is 50%.', False)]),
    ])
    y = center_lines(d, y + 2, [   # v10q bonus rule (main.js _testIncent)
        'P < 55%: −$0.50',
        '55% ≤ P < 60%: $0',
        '60% ≤ P < 70%: +$0.50',
        'P ≥ 70%: +$1.00',
        '(Your total bonus cannot go below $0.)',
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
