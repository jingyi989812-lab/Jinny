"""把 _源文件 里的 Markdown 合成商品文件：PDF、DOCX、先看我.txt，并打包成 zip。
运行：python3 build_docs.py   （需要 pandoc、python-docx、playwright）
"""
import shutil
import subprocess
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "02_要卖的商品" / "_源文件"
OUT = ROOT / "02_要卖的商品" / "_成品"
BUILD = Path(__file__).resolve().parent / "_build"
NAME = "小店促销文案填空包"

PARTS = ["01_模板正文_part1.md", "02_模板正文_part2.md", "03_开头句_脚本_日历_示例.md", "04_自查_合规_授权.md"]

CSS = """
<style>
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "WenQuanYi Zen Hei", "Microsoft YaHei", "PingFang SC", sans-serif;
       color: #1d2b2a; font-size: 10.5pt; line-height: 1.65; max-width: none; margin: 0; padding: 0; }
header#title-block-header { background: #1F5F5B; color: #fff; padding: 34mm 14mm 26mm; margin: -16mm -15mm 0;
       page-break-after: always; min-height: 262mm; }
header#title-block-header .title { font-size: 34pt; margin: 0 0 6mm; letter-spacing: 1px; color: #fff; border: none; }
header#title-block-header .subtitle { font-size: 14pt; margin: 0; color: #F6E7C8; }
header#title-block-header::after { content: "20 个场景 · 80 条填空模板 · 40 句开头 · 6 段短视频脚本 · 马来西亚节日日历 · Excel 策划复盘表";
       display: block; margin-top: 18mm; font-size: 11pt; color: #d9ebe8; line-height: 1.8; }
h1 { color: #1F5F5B; font-size: 17pt; border-bottom: 2px solid #E8735A; padding-bottom: 2mm; margin-top: 4mm;
     page-break-before: always; }
h2 { color: #1F5F5B; font-size: 13.5pt; margin: 7mm 0 1mm; page-break-after: avoid; }
h2 + p { color: #6b7775; margin-top: 0; }
p strong { color: #1F5F5B; }
blockquote { background: #FBF7F0; border-left: 4px solid #E8735A; margin: 1.5mm 0 4mm; padding: 2.5mm 4mm;
             page-break-inside: avoid; border-radius: 0 6px 6px 0; }
blockquote p { margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 5mm; font-size: 9.5pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th { background: #1F5F5B; color: #fff; padding: 1.8mm 2mm; text-align: left; }
td { border-bottom: 1px solid #dfe6e4; padding: 1.6mm 2mm; vertical-align: top; }
ul { padding-left: 6mm; }
li { margin: 0.6mm 0; }
ul.task-list { list-style: none; padding-left: 1mm; }
code { font-family: inherit; }
a { color: #1F5F5B; word-break: break-all; }
</style>
"""

README_TXT = """小店促销文案填空包（马来西亚版）— 文件说明

1. 小店促销文案填空包.pdf
   阅读、打印用。从「先看这里：3 步用法」开始看。

2. 小店促销文案填空包.docx
   可编辑版本。直接复制模板，把【】里的内容换成你自己的。
   可用 Microsoft Word、WPS 或 Google 文档打开。

3. 活动策划与复盘工作表.xlsx
   活动策划表、四周内容日历、活动复盘表（自动计算）、模板编号速查。
   可用 Excel、WPS 或 Google 表格打开。

使用授权：可在自己或你工作的店铺宣传中使用、修改；不可转卖、分享文件或重新包装出售。
本文件提供写作参考，不是法律意见，也不保证任何销售效果。
"""


def run(cmd):
    print("$", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True)


def combined_markdown():
    BUILD.mkdir(exist_ok=True)
    text = "\n\n".join((SRC / p).read_text(encoding="utf-8") for p in PARTS)
    md = BUILD / "full.md"
    md.write_text(text, encoding="utf-8")
    return md


def build_pdf(md):
    css = BUILD / "style.html"
    css.write_text(CSS, encoding="utf-8")
    html = BUILD / "full.html"
    run(["pandoc", str(md), "-f", "markdown+hard_line_breaks", "-t", "html5", "--standalone",
         "-H", str(css), "--metadata", "lang=zh-CN", "-o", str(html)])
    pdf = OUT / f"{NAME}.pdf"
    script = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{html}');
  await p.pdf({{ path: '{pdf}', format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;font-size:8px;color:#8a9694;text-align:center;font-family:WenQuanYi Zen Hei;">小店促销文案填空包（马来西亚版） · <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: {{ top: '16mm', bottom: '18mm', left: '15mm', right: '15mm' }} }});
  await b.close();
}})();
"""
    js = BUILD / "pdf.js"
    js.write_text(script, encoding="utf-8")
    run(["node", str(js)])
    return pdf


def reference_docx():
    ref = BUILD / "reference.docx"
    with open(ref, "wb") as f:
        subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], stdout=f, check=True)
    doc = Document(ref)
    for style in doc.styles:
        try:
            rpr = style.element.get_or_add_rPr()
        except AttributeError:
            continue
        fonts = rpr.find(qn("w:rFonts"))
        if fonts is None:
            fonts = rpr.makeelement(qn("w:rFonts"), {})
            rpr.append(fonts)
        fonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        fonts.set(qn("w:ascii"), "Arial")
        fonts.set(qn("w:hAnsi"), "Arial")
    doc.save(ref)
    return ref


def build_docx(md):
    ref = reference_docx()
    out = OUT / f"{NAME}.docx"
    run(["pandoc", str(md), "-f", "markdown+hard_line_breaks", "-t", "docx",
         "--reference-doc", str(ref), "-o", str(out)])
    return out


def package():
    (OUT / "先看我.txt").write_text(README_TXT, encoding="utf-8")
    files = [f"{NAME}.pdf", f"{NAME}.docx", "活动策划与复盘工作表.xlsx", "先看我.txt"]
    zpath = ROOT / "02_要卖的商品" / f"上传用_{NAME}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(OUT / f, arcname=f"{NAME}/{f}")
    return zpath


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    md = combined_markdown()
    print(build_pdf(md))
    print(build_docx(md))
    print(package())
    shutil.rmtree(BUILD, ignore_errors=True)
