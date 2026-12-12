# one-file-office

**一个 HTML 文件，打开 Word、PDF、PPT。文件不出你的电脑。**

双击就能用。不用装 Office，不用装 Python，不用联网，不用注册，不往任何服务器传东西。

**[下载 one-file-office.html](https://github.com/qianchuan-ai/one-file-office/releases/latest/download/one-file-office.html)**（3.4 MB）

![浅色界面](screenshots/light-zh.png)

---

## 这东西解决什么问题

有人微信发你一个 .docx，你电脑上没有 Word。或者你只是想看一眼这份合同写了什么，不想为这一个文件装一套几百兆的办公软件。

打开一个网页版的"在线预览"？那意味着文件要上传到别人的服务器。合同、标书、工资表，就这么传出去了。

这个工具的做法是：把 3.4MB 的 HTML 文件存到桌面，需要的时候双击打开，把文件拖进去。解析全部在浏览器里跑，你的文件从头到尾只在你自己的内存里，关掉标签页就没了。

## 怎么用

1. 下载 [`one-file-office.html`](https://github.com/qianchuan-ai/one-file-office/releases/latest/download/one-file-office.html)（也可以从仓库根目录直接拿）
2. 双击，用 Chrome / Edge / Firefox 打开
3. 把文件拖进去，或者点一下选文件

就这样。想发给别人，直接把这一个文件发过去，他那边双击也能用。

## 能做什么

| 格式 | 能做的事 |
| --- | --- |
| `.docx` | 阅读，**正文可以直接点击修改**，改完导出 PDF |
| `.pdf` | 阅读，按页懒加载，文字能选中复制 |
| `.pptx` | 阅读，自动识别 4:3 / 16:9，能全屏放映翻页，能导出 PDF |

另外支持中英文切换（默认中文）和深浅色主题（默认浅色），选择会记在浏览器里。

![深色界面](screenshots/dark-en.png)

## 为什么做成一个文件

因为"怎么给出去"比"功能多不多"更难。

- 做成在线服务：要服务器、要域名、要备案，而且用户得相信你不会传走他的文件
- 做成安装包：要签名、要过杀软、Windows 和 Mac 各打一份
- 做成 npm 包：只有开发者能用，普通人拿到手不知道怎么开

一个 HTML 文件绕过了上面全部问题。它在物理上就没法上传你的文件——没有任何网络请求代码，断网也一样能用。

## 说清楚它做不到什么

这一节比上面重要。

- **不是 Office 的替代品。** 排版以"能读"为准，不追求像素级还原。复杂版式（文本框、分栏、页眉页脚、艺术字）会丢或走形。
- **PPT 只还原静态版面。** 动画、切换效果、嵌入视频都不会播。
- **PPT 导出 PDF 时，本机没装的字体会被替换。** 字宽一变化，文字位置可能偏移。这是浏览器只能用本机字体的限制。
- **`.doc` / `.xls` / `.ppt` 这些老格式不支持。** 只有 docx / pdf / pptx。
- **扫描版 PDF 没有文字层。** 那是图片，选不中字，前端的锅也不是前端的锅。
- **几百页的大文件会吃内存。** 机器差会卡，尤其 PDF。
- **不支持 Excel。** 没做，不是忘了。

## 从源码构建

`src/` 里是模板和依赖，`src/build_standalone.py` 把它们打成一个 HTML。

```bash
# 需要 Python 3.8+（只用标准库）
python src/build_standalone.py
```

脚本会读 `src/template.html`，把 `src/vendor/` 下的三个库内联进去，输出成品到 `one-file-office.html`。

改界面改 `src/template.html` 就行，改完重跑一次脚本，一分钟。

## 用的什么

| 组件 | 干什么 | 许可证 |
| --- | --- | --- |
| [mammoth.js](https://github.com/mwilliamson/mammoth.js) 1.13.0 | docx → HTML | BSD-2 |
| [PDF.js](https://github.com/mozilla/pdf.js) 3.11.174 | PDF 渲染与文字层 | Apache-2.0 |
| [pptx-preview](https://github.com/501351981/pptx-preview) 1.0.7 | PPTX 版面渲染 | ISC |

外加自己写的三小块：一个极简 zip 读取器（只为了从 presentation.xml 里读画布尺寸，判断 4:3 还是 16:9）、`contentEditable` 编辑、`window.print()` 导出。

详细的第三方声明见 [THIRD-PARTY.md](THIRD-PARTY.md)。

**关于 pptx-preview**：作者 README 注明「自用商用均可」，本项目使用的是其 npm 发布的 dist 产物，未修改、未反编译、未主张版权。PPTX 渲染能力归原作者所有。

## 隐私

没有网络请求。没有埋点。没有 cookie。没有账号。

文件在被选中的那一刻只存在于这个页面的内存里，关掉标签页就没了。

## License

MIT © 2026 qianchuan

---

## English

**One HTML file that opens Word, PDF and PowerPoint without uploading anything.**

Double-click it. Drop a file in. Everything is parsed locally in your browser — no server, no install, no network, no account.

- `.docx` — read, **edit the body text in place**, export to PDF
- `.pdf` — read with lazy page rendering and a selectable text layer
- `.pptx` — read with automatic 4:3 / 16:9 detection, fullscreen slideshow, export to PDF
- Chinese / English UI, light / dark theme

**What it is not:** not an Office replacement. Layout fidelity is "readable", not pixel-perfect. PPT animations are not played. Missing fonts get substituted when exporting PDF. Legacy `.doc` / `.xls` / `.ppt` are not supported, and neither is Excel.

Build from source with `python src/build_standalone.py` (Python 3.8+, stdlib only).

MIT © 2026 qianchuan
