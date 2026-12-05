#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (1024x1024 PNG).

Draws a newspaper front page with Pillow from the six verified stories of
the day. No network, no external assets: only the DejaVu fonts shipped
with the system. Run: python3 render.py  -> writes news-frontpage.png
next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 46
CONTENT_W = W - 2 * MARGIN

PAPER = (248, 244, 233)   # warm newsprint
INK = (17, 17, 17)        # near-black
SOFT = (74, 74, 74)       # body grey
RED = (163, 30, 34)       # kicker / rule accent
RULE = (120, 110, 92)     # thin rule grey-brown

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured in pixels; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, lines, fnt, x, y, fill, leading):
    """Draw lines left-aligned; returns y just past the last line."""
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, y, x0, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)
    return y + width


def kicker(draw, label, x, y, size=17):
    fnt = font(SANS_B, size)
    draw.text((x, y), label, font=fnt, fill=RED)
    return y + size + 8


def story(draw, x, y, width, kicker_text, headline, summary,
          head_size, head_lead, sum_size, sum_lead, head_font=SERIF_B):
    """One news block. Returns y just past the block."""
    y = kicker(draw, kicker_text, x, y)
    hf = font(head_font, head_size)
    y = text_block(draw, wrap(draw, headline, hf, width), hf,
                   x, y, INK, head_lead)
    y += 6
    sf = font(SANS, sum_size)
    y = text_block(draw, wrap(draw, summary, sf, width), sf,
                   x, y, SOFT, sum_lead)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- frame ------------------------------------------------------
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)

    # ---- masthead ---------------------------------------------------
    y = 34
    top_f = font(SANS_B, 15)
    top = "SIX STORIES  ·  ONE DAY  ·  THE WORLD IN BRIEF"
    tw = d.textlength(top, font=top_f)
    d.text(((W - tw) / 2, y), top, font=top_f, fill=SOFT)
    y += 26

    mast = "THE WORLD FRONT PAGE"
    mast_size = 66
    while mast_size > 40:
        mast_f = font(SERIF_B, mast_size)
        tw = d.textlength(mast, font=mast_f)
        if tw <= CONTENT_W:
            break
        mast_size -= 1
    d.text(((W - tw) / 2, y), mast, font=mast_f, fill=INK)
    y += mast_size + 18
    y = hrule(d, y, MARGIN, W - MARGIN, 3)
    y += 8
    y = hrule(d, y, MARGIN, W - MARGIN, 1)
    y += 10

    date_f = font(SERIF, 24)
    date = "Friday, 4 December 2026"
    tw = d.textlength(date, font=date_f)
    d.text(((W - tw) / 2, y), date, font=date_f, fill=INK)
    y += 38
    y = hrule(d, y, MARGIN, W - MARGIN, 1)
    y += 16

    # ---- lead story: Nvidia (full width) ---------------------------
    y = story(d, MARGIN, y, CONTENT_W,
              "MARKETS  —  LEAD STORY",
              "Nvidia misses 10-Q deadline as shares plunge 7.8%",
              "Shares fell to $138.81 after the chipmaker failed to file its "
              "quarterly report on time, citing a \u201cmaterial weakness\u201d in "
              "internal controls. About $270 billion of market value was wiped out.",
              head_size=44, head_lead=54, sum_size=21, sum_lead=28)
    y += 14
    y = hrule(d, y, MARGIN, W - MARGIN, 2)
    y += 16

    # ---- middle row: two columns ------------------------------------
    col_w = (CONTENT_W - 28) // 2
    mid_top = y
    left_end = story(d, MARGIN, mid_top, col_w,
                     "ECONOMY  —  UNITED STATES",
                     "US jobs fall by 6,000 as unemployment hits 4.0%",
                     "November payrolls fell 6,000, far below the roughly 86,000 "
                     "expected. The prior two months were revised down by a "
                     "combined 78,000.",
                     head_size=29, head_lead=36, sum_size=19, sum_lead=25)
    right_end = story(d, MARGIN + col_w + 28, mid_top, col_w,
                      "RUSSIA  —  NUCLEAR CENTRE",
                      "Blast at Russian nuclear centre kills five",
                      "An explosion at the Sarov nuclear weapons research centre "
                      "killed five employees. Officials said there was no "
                      "radiation leak.",
                      head_size=29, head_lead=36, sum_size=19, sum_lead=25)
    y = max(left_end, right_end) + 6
    d.line([(MARGIN + col_w + 14, mid_top), (MARGIN + col_w + 14, y)],
           fill=RULE, width=1)
    y += 10
    y = hrule(d, y, MARGIN, W - MARGIN, 2)
    y += 16

    # ---- bottom row: three columns ----------------------------------
    col3_w = (CONTENT_W - 2 * 24) // 3
    bot_top = y
    ends = []
    ends.append(story(d, MARGIN, bot_top, col3_w,
                      "MIDDLE EAST",
                      "Houthi strike on Saudi base kills four officers",
                      "A Houthi attack on a Saudi military base killed four "
                      "officers, including Syria\u2019s navy commander.",
                      head_size=25, head_lead=31, sum_size=17, sum_lead=23))
    x2 = MARGIN + col3_w + 24
    ends.append(story(d, x2, bot_top, col3_w,
                      "CRYPTO  —  MARKETS",
                      "Bitcoin slides below $50,000 to a two-year low",
                      "Bitcoin fell below $50,000, its lowest in two years. "
                      "Glassnode called Thursday the largest single-day "
                      "capitulation on record, with losses of about $4 billion.",
                      head_size=25, head_lead=31, sum_size=17, sum_lead=23))
    x3 = MARGIN + 2 * (col3_w + 24)
    ends.append(story(d, x3, bot_top, col3_w,
                      "TECH  —  OPEN SOURCE",
                      "Alibaba open-sources Qwen4-35B-A3B",
                      "Alibaba released the weights for Qwen4-35B-A3B: 35B "
                      "parameters, 3B activated per token, a 1M-token context, "
                      "under Apache 2.0.",
                      head_size=25, head_lead=31, sum_size=17, sum_lead=23))
    y = max(ends)
    for gx in (x2 - 12, x3 - 12):
        d.line([(gx, bot_top), (gx, y)], fill=RULE, width=1)
    y += 14
    y = hrule(d, y, MARGIN, W - MARGIN, 1)
    y += 10

    # ---- footer ------------------------------------------------------
    foot_f = font(SANS, 14)
    foot = ("Sources: Semafor · WSJ · CNBC · BLS · Reuters · Econoday · AP · "
            "Just Security · SCMP · Glassnode · Techmeme · Alibaba")
    tw = d.textlength(foot, font=foot_f)
    d.text(((W - tw) / 2, y), foot, font=foot_f, fill=SOFT)

    assert y + 20 <= H - 20, "layout overflow: footer at %d" % y
    img.save("news-frontpage.png", optimize=True)
    print("wrote news-frontpage.png", img.size)


if __name__ == "__main__":
    main()
