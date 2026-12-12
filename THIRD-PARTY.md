# 第三方组件声明

one-file-office 本体以 MIT 许可证发布（见 [LICENSE](LICENSE)）。下面这些库由各自的作者开发，本项目只是把它们打包进同一个 HTML 文件里使用，未修改其代码，它们各自保留原有版权，许可证不因本项目的 MIT 而改变。

## mammoth.js 1.13.0

- 作用：把 `.docx` 解析成干净的 HTML
- 许可证：BSD-2-Clause
- 版权：Copyright (c) Michael Williamson
- 地址：https://github.com/mwilliamson/mammoth.js

## PDF.js 3.11.174

- 作用：PDF 逐页渲染、文字层提取
- 许可证：Apache-2.0
- 版权：Copyright Mozilla Foundation
- 地址：https://github.com/mozilla/pdf.js

## pptx-preview 1.0.7

- 作用：PPTX 版面渲染
- 许可证：ISC
- 作者：hit757
- 地址：https://github.com/501351981/pptx-preview
- 说明：作者 README 注明「自用商用均可」，本文件使用的是其 npm 发布的 dist 产物，未修改、未反编译、未主张版权。**PPTX 渲染能力归原作者所有**，该库的源码授权需向作者本人索取，本项目不包含其源码。
- 如果这个库帮到了你，作者在仓库里留了打赏入口，可以直接支持他。

## 字体

界面使用系统字体（`-apple-system` / `Segoe UI` / `PingFang SC` / `Microsoft YaHei` 等回退链），不内嵌任何字体文件。

## 隐私

没有网络请求，没有埋点，没有上传。文件在被选中的那一刻就只存在于这个页面的内存里，关掉标签页就没了。
