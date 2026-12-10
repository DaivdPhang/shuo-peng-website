# 彭硕 Shuo Peng

中英文个人网站：文章、公共活动与出版工作。

正式网址保持为 https://sites.google.com/view/shuo-peng/ 。GitHub 仅保存源代码和版本历史，不部署替代网站，也不设置跳转。

## 文件

- `public/index.html`：Google Sites 嵌入用的完整页面，图片与 Logo 已内嵌。
- `scripts/validate.py`：检查 HTML、页内锚点、图片和链接属性。
- `.github/workflows/validate.yml`：提交时检查代码，不发布。
- `.github/workflows/deploy-pages.yml`：保留的手动检查入口，已移除部署能力。

## 更新与发布

1. 核对证据表格中的新增记录，修改 `public/index.html`。
2. 运行 `python scripts/validate.py`，将版本保存到 GitHub。
3. 在用户已登录的正确浏览器中打开原 Google Sites 编辑页，替换现有嵌入代码。
4. 检查桌面与手机预览、栏目跳转和联系方式，向用户展示结果。
5. 只有用户确认该版本可以发布后，才点击 Google Sites 的发布按钮。
6. 发布后检查原网址，记录对应的提交 SHA。

提交代码不会发布网站。Google Sites 编辑与发布通过浏览器界面完成。
