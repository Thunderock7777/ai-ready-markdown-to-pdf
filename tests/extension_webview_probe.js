// Functional probe for transformHtmlForWebview() in vscode-extension/extension.js.
// Catches the regression where a naive out.includes('latex.css') guard saw the
// word inside wb-viewer.js comments and skipped adding <link ... latex.css>,
// leaving the webview unstyled (pale text on white) with browser-only viewer
// chrome visible. Node-only mock of `vscode`; no VS Code runtime required.
const assert = require('assert');
const path = require('path');
const Module = require('module');

const origLoad = Module._load;
Module._load = function (request) {
  if (request === 'vscode') {
    return {
      Uri: { file: (p) => ({ fsPath: p, toString: () => 'file:///' + p.replace(/\\/g, '/') }) },
      workspace: { getConfiguration: () => ({ get: () => undefined }), workspaceFolders: [] },
      window: {},
    };
  }
  return origLoad.apply(this, arguments);
};

const ext = require(path.resolve(__dirname, '..', 'vscode-extension', 'extension.js'));
const html = `<!DOCTYPE html><html><head><script>
// (latex.css), which is NOT part of this standalone SVG. cloneNode keeps
// the rest, and no hardcoding of latex.css (stays in sync automatically).
</script></head><body>
<div id="wbUnsavedPopup">Unsaved Annotations</div>
<div id="wbBoxModalBackdrop">Box Details</div>
</body></html>`;
const webview = {
  cspSource: 'vscode-webview-resource://mock',
  asWebviewUri: (uri) => ({ toString: () => 'vscode-webview-resource://mock' + uri.fsPath }),
};
const out = ext.transformHtmlForWebview(html, {
  webview,
  configDir: path.resolve(__dirname, '..', 'config'),
  docDir: __dirname,
});

assert(
  /<link id="wbVsCodeCssLink" rel="stylesheet" href="[^"]*\/latex\.css">/.test(out),
  'latex.css <link> missing despite no real stylesheet link in input'
);
const previewCss = out.match(/<style id="wbVsCodePreviewCss">([\s\S]*?)<\/style>/);
assert(previewCss, 'wbVsCodePreviewCss not injected');
assert(/#wbUnsavedPopup[^}]*display:\s*none\s*!important/.test(previewCss[1]), '#wbUnsavedPopup not hidden');
const cssRules = previewCss[1].replace(/\/\*[\s\S]*?\*\//g, '');
assert(!/wbBoxModalBackdrop|wb-box-modal-backdrop/.test(cssRules),
  'box modal must not be force-hidden: popup-mode marginboxes need #wbBoxModalBackdrop.is-open');
console.log('transformHtmlForWebview probe OK');