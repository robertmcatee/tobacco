#!/usr/bin/env python3
"""Build The-Ledger.pdf — the print route, settled 2027-01-02.

The standing PDF (WeasyPrint 70.0, 37 pp., US Letter) had no build script
in the repo. This script reconstructs and records the route:

  * Source: this directory's index.html (the Ledger's single page).
  * Print transform: the page <header> (title, nav, introduction) is
    omitted; the estate ribbon is set as a static band at the head of
    page 1, as the standing PDF carries it; the estate <link>/<script>
    are dropped so the build is self-contained.
  * Print CSS (below): Letter, margins 1in x 0.9in, page number centred
    in the bottom margin, the page's own section styling kept (tile
    boxes on the paper ground), Tobacco Serif from the fonts at docs/.
  * Dressed build (--dressed, the standing form since 2027-01-02): a
    title page bearing img/ledger-title-frame.png, and the chapter
    headpieces that index.html itself carries above each chapter head.

Run with the WeasyPrint 70.0 interpreter:
  ~/workspace/tools/cvenv/bin/python build-pdf.py [--dressed] [--out PATH]
Proof mode (no --dressed) rebuilds the book undressed, for checking the
route against the last undressed printing.
"""
import argparse, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

PRINT_CSS = """
@font-face{font-family:'Tobacco Serif';src:url('../TobaccoSerif-Regular-0.5.ttf');font-weight:normal;font-style:normal}
@font-face{font-family:'Tobacco Serif';src:url('../TobaccoSerif-Bold-0.5.ttf');font-weight:bold;font-style:normal}
@font-face{font-family:'Tobacco Serif';src:url('../TobaccoSerif-Italic-0.5.ttf');font-weight:normal;font-style:italic}
@font-face{font-family:'Tobacco Serif';src:url('../TobaccoSerif-BoldItalic-0.5.ttf');font-weight:bold;font-style:italic}
@page{size:Letter;margin:72pt 64.8pt;
  @bottom-center{content:counter(page);font-family:'Tobacco Serif',serif;font-size:10pt;color:#7a6a55}}
@page title{margin:0;@bottom-center{content:none}}
html{font-size:17px}
body{line-height:1.6}
section img{max-height:496pt}
.ribbon{background:#86160E;color:#BC8A4A;height:24pt;display:flex;
  justify-content:space-between;align-items:center;padding:0 4pt}
.ribbon .rname{font-size:10pt;letter-spacing:.22em}
.ribbon .mc{font-size:.5em;vertical-align:.48em;letter-spacing:0}
.ribbon .rlinks{font-size:10.5pt;letter-spacing:.02em}
.titlepage{page:title;width:612pt;height:792pt;position:relative;break-after:page}
.titlepage img.frame{width:612pt;height:792pt}
.titlepage .ttext{position:absolute;top:0;left:0;width:612pt;height:792pt;
  display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.titlepage .t1{font-size:30pt;font-weight:bold;letter-spacing:.14em;margin-bottom:14pt}
.titlepage .tsub{font-size:14.5pt;color:#7a6a55;max-width:330pt;line-height:1.5}
"""

RIBBON = ('<div class="ribbon"><span class="rname">ROBERT M<span class="mc">C</span>ATEE</span>'
          '<span class="rlinks">Projects &nbsp;&nbsp; The Log</span></div>')

TITLE_PAGE = """
<div class="titlepage">
  <img class="frame" src="img/ledger-title-frame.png" alt="">
  <div class="ttext">
    <div class="t1">THE LEDGER</div>
    <div class="tsub">The technical reference of the Maryland tobacco trade,
    and its carrying-forward to South Texas</div>
  </div>
</div>
"""


def print_html(dressed: bool) -> str:
    html = (HERE / 'index.html').read_text(encoding='utf-8')
    # Drop the web-only estate chrome (the build must be self-contained).
    html = re.sub(r'<link rel="stylesheet" href="https://robertmcatee\.net[^>]*>\s*', '', html)
    html = re.sub(r'<script src="https://robertmcatee\.net[^>]*></script>\s*', '', html)
    # Omit the page header (title, nav, introduction) — the book opens
    # with the ribbon, the whole-book note, and Chapter I.
    html = re.sub(r'<header>.*?</header>', '', html, flags=re.S)
    # The ribbon as a static band, where the estate placeholder stands.
    html = html.replace('<div data-estate-ribbon></div>', RIBBON)
    # The grouped footer is web chrome; it prints nothing.
    html = html.replace('<div data-estate-footer></div>', '')
    if dressed:
        # The title page leads the book, ahead of the ribbon.
        html = html.replace(RIBBON, TITLE_PAGE + '\n' + RIBBON, 1)
    # Print styles last, so they govern.
    html = html.replace('</head>', f'<style>{PRINT_CSS}</style>\n</head>')
    return html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dressed', action='store_true')
    ap.add_argument('--out', default=str(HERE / 'The-Ledger.pdf'))
    args = ap.parse_args()
    from weasyprint import HTML
    HTML(string=print_html(args.dressed), base_url=str(HERE) + '/').write_pdf(args.out)
    print('wrote', args.out)


if __name__ == '__main__':
    sys.exit(main())
