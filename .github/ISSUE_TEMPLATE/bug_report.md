---
name: Bug report
about: Report a reproducible defect in the Markdown-to-PDF/HTML workflow
title: "[Bug] "
labels: bug
assignees: ''
---

**Version / commit**
(e.g. v1.8.10.7, commit `0f04e28`)

**Environment**
- Windows version:
- Pandoc version (`pandoc --version`):
- XeLaTeX distribution (`xelatex --version`):
- Python version (`py --version`):
- Node.js version (`node --version`, if using `whiteboard_html`):

**Layout / command**
(e.g. A4 PDF, `page-layout: whiteboard`, `page-layout: whiteboard_html`, or VS Code preview; exact command or `compile.bat` invocation)

**Minimal Markdown fixture**

````markdown
```yaml
title: Repro
```

Your minimal input here.
````

**Expected behaviour**

**Observed behaviour**
(include the relevant console/log output and whether a PDF/HTML was produced)

**Security note**
Please do not paste secrets or untrusted executable code; report security vulnerabilities privately via **Security → Report a vulnerability** (see `SECURITY.md`).
