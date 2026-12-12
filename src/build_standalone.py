#!/usr/bin/env python3
"""把 src/template.html 和 src/vendor 下的库打成一个单文件 HTML。

用法（在仓库根目录执行）：
    python src/build_standalone.py

只需要 Python 3.8+ 标准库，不装任何依赖。
"""
import base64
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(BASE, "src", "template.html")
OUT = os.path.join(BASE, "one-file-office.html")

MAMMOTH = os.path.join(BASE, "src", "vendor", "mammoth.browser.min.js")
PDFJS = os.path.join(BASE, "src", "vendor", "pdf.min.js")
WORKER = os.path.join(BASE, "src", "vendor", "pdf.worker.min.js")
PPTX = os.path.join(BASE, "src", "vendor", "pptx-preview.bundle.js")


def inline_js(path):
    src = open(path, encoding="utf-8", errors="replace").read()
    # 防止内容里的 </script> 或 <!-- 破坏 HTML 结构
    src = src.replace("</script>", "<\\/script>").replace("<!--", "<\\!--")
    return "<script>\n" + src + "\n</script>"


tpl = open(TPL, encoding="utf-8").read()

for ph, path, name in [
    ("<!--@VENDOR_MAMMOTH-->", MAMMOTH, "mammoth"),
    ("<!--@VENDOR_PPTX-->", PPTX, "pptx-preview"),
    ("<!--@VENDOR_PDF-->", PDFJS, "pdf.js"),
]:
    if not os.path.exists(path):
        raise SystemExit("missing vendor: " + path)
    tpl = tpl.replace(ph, inline_js(path))
    print("inlined", name, os.path.getsize(path))

worker_b64 = base64.b64encode(open(WORKER, "rb").read()).decode("ascii")
tpl = tpl.replace("<!--@PDF_WORKER_B64-->", worker_b64)
print("inlined pdf.worker(b64)", os.path.getsize(WORKER), "->", len(worker_b64))

open(OUT, "w", encoding="utf-8", newline="\n").write(tpl)
size = os.path.getsize(OUT)
print("OUTPUT:", OUT)
print("size: %.2f MB" % (size / 1048576))
print("lines:", tpl.count("\n") + 1)
