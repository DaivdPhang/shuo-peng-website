# 彭硕 Shuo Peng

中英文个人网站：文章、公共活动与出版工作。

## 文件

- `public/index.html`：网站页面，图片与 Logo 已内嵌，无需额外下载。
- `scripts/validate.py`：发布前检查 HTML、页内链接、图片与外部链接。
- `.github/workflows/validate.yml`：推送和拉取请求时检查页面，不发布。
- `.github/workflows/deploy-pages.yml`：经网站所有者确认后，手动发布指定版本。

## 更新与发布

1. 修改 `public/index.html` 并运行 `python scripts/validate.py`。
2. 用本地预览检查桌面、手机、栏目跳转与联系方式。
3. 将已检查的版本提交到 GitHub，让所有者预览。
4. 只有收到所有者对该版本的明确发布确认后，才运行 **Publish approved website**。
5. 输入完整的 40 位提交 SHA。工作流只允许发布与 main 当前版本完全相同的 SHA。
6. 检查部署成功，再交付正式网址。

提交代码、创建拉取请求和预览都不会自动发布。

GitHub Pages 的发布来源需设为 **GitHub Actions**。首次正式发布后，网址预计为 https://daivdphang.github.io/shuo-peng-website/ 。

现有 Google Sites 页面独立保留。
