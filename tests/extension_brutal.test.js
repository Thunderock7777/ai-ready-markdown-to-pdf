// Brutal fault-injection suite for vscode-extension/extension.js (T1-T10).
// Fast, deterministic, no GUI: mocks `vscode`, `process.platform`, `https.get`,
// and PATH. Run with `node --test tests/extension_brutal.test.js`.
'use strict';

const assert = require('node:assert/strict');
const cp = require('node:child_process');
const fs = require('node:fs');
const https = require('node:https');
const Module = require('node:module');
const os = require('node:os');
const path = require('node:path');
const { test } = require('node:test');

const EXT_PATH = path.resolve(__dirname, '..', 'vscode-extension', 'extension.js');
const REPO_CONFIG = path.resolve(__dirname, '..', 'config');
const EXT_SRC = fs.readFileSync(EXT_PATH, 'utf8');

function loadExtension(platform, overrides = {}) {
  const origPlatform = Object.getOwnPropertyDescriptor(process, 'platform');
  Object.defineProperty(process, 'platform', { value: platform, configurable: true });
  const sentTexts = [];
  const notifications = [];
  const mockVscode = {
    ViewColumn: { Beside: 2 },
    ProgressLocation: { Notification: 15 },
    Uri: { file: (p) => ({ fsPath: p, scheme: 'file', toString: () => `file://${p}` }) },
    workspace: {
      workspaceFolders: [],
      getConfiguration: () => ({ get: () => '' }),
      fs: { writeFile: async () => {} },
      openTextDocument: async () => ({ getText: () => '', lineCount: 1, save: async () => true }),
    },
    window: {
      visibleTextEditors: [],
      createTerminal: () => ({ show() {}, sendText(t) { sentTexts.push(t); } }),
      withProgress: async (_o, fn) => fn(),
      showErrorMessage: async (m) => notifications.push(m),
      showWarningMessage: async (m) => notifications.push(m),
      showInformationMessage: async (m) => notifications.push(m),
      showSaveDialog: async () => undefined,
    },
    commands: { registerCommand: () => ({ dispose() {} }) },
    ...overrides,
  };
  const origLoad = Module._load;
  Module._load = function (request, parent, isMain) {
    if (request === 'vscode') return mockVscode;
    return origLoad.call(this, request, parent, isMain);
  };
  delete require.cache[require.resolve(EXT_PATH)];
  const ext = require(EXT_PATH);
  return {
    ext, sentTexts, notifications,
    restore() {
      Module._load = origLoad;
      if (origPlatform) Object.defineProperty(process, 'platform', origPlatform);
      delete require.cache[require.resolve(EXT_PATH)];
    },
  };
}

function tmpDir(prefix = 'wbext-brutal-') {
  return fs.mkdtempSync(path.join(os.tmpdir(), prefix));
}

// Stub pandoc/texlua/node invocations so T3/T6 exercise the real env/cache/
// temp lifecycle without requiring a TeX/pandoc toolchain on the CI runner.
async function withMockTools(fn) {
  const orig = cp.execFile;
  cp.execFile = (_cmd, args, _options, cb) => {
    const outIdx = args.indexOf('-o');
    if (outIdx >= 0 && args[outIdx + 1]) {
      const out = args[outIdx + 1];
      fs.mkdirSync(path.dirname(out), { recursive: true });
      fs.writeFileSync(out, String(out).endsWith('.html')
        ? '<html><head></head><body><p>mock</p></body></html>'
        : 'WHITEBOARD_HTML_LAYOUT');
    }
    setImmediate(() => cb(null, '', ''));
    return { stdin: { end() {} } };
  };
  try { return await fn(); } finally { cp.execFile = orig; }
}

function minimalConfigDir(root) {
  const cfg = path.join(root, 'config');
  fs.mkdirSync(cfg, { recursive: true });
  for (const f of ['markdown-normalizer.lua', 'code-fence-runner.lua', 'custom.tex', 'html-collapsible-boxes.lua']) {
    fs.copyFileSync(path.join(REPO_CONFIG, f), path.join(cfg, f));
  }
  return cfg;
}

// T1 — Scrubbed GUI PATH (macOS/Linux Finder/Dock VS Code)
for (const platform of ['darwin', 'linux', 'win32']) {
  test(`T1 resolveToolPath survives scrubbed PATH on ${platform}`, () => {
    const env = loadExtension(platform);
    const origPath = process.env.PATH;
    try {
      process.env.PATH = platform === 'win32' ? 'C:\\Windows\\System32' : '/usr/bin:/bin';
      const fallback = path.join(tmpDir(), 'pandoc');
      fs.writeFileSync(fallback, '');
      // Explicit absolute fallback still wins when PATH is scrubbed.
      assert.equal(env.ext.resolveToolPath('pandoc', [fallback]), fallback);
      // Either the bare name (fails loudly at execFile) or an absolute binary
      // via PATH/fallback -- never a throw.
      const resolved = env.ext.resolveToolPath('pandoc', []);
      assert(resolved === 'pandoc' || path.isAbsolute(resolved) && resolved.endsWith('pandoc'),
        `unexpected resolution: ${resolved}`);
      if (platform !== 'win32') {
        assert(EXT_SRC.includes("'/opt/homebrew/bin'") && EXT_SRC.includes("'/Library/TeX/texbin'"),
          'macOS PATH fallbacks missing');
      }
      fs.rmSync(path.dirname(fallback), { recursive: true, force: true });
    } finally {
      process.env.PATH = origPath;
      env.restore();
    }
  });
}

// T2 — Non-Windows setup must never send a .bat path to a POSIX shell
for (const platform of ['linux', 'darwin', 'win32']) {
  test(`T2 downloadAndRunSetup dispatches ${platform} setup correctly`, async () => {
    const env = loadExtension(platform);
    const root = tmpDir();
    try {
      const name = platform === 'win32' ? 'setup.bat' : 'setup.py';
      fs.writeFileSync(path.join(root, name), '');
      fs.mkdirSync(path.join(root, 'config'), { recursive: true });
      await env.ext.downloadAndRunSetup(
        { globalStorageUri: { fsPath: root } }, path.join(root, 'config'));
      assert.equal(env.sentTexts.length, 1);
      const cmd = env.sentTexts[0];
      if (platform === 'win32') assert(cmd.startsWith('cmd /c ') && cmd.includes('setup.bat'));
      else assert(cmd.startsWith('python3 ') && cmd.includes('setup.py') && !cmd.includes('.bat'));
    } finally {
      fs.rmSync(root, { recursive: true, force: true });
      env.restore();
    }
  });
}

// T3 — Hostile path (spaces & shell metachars) + blocked cache dir (simulated EROFS)
test('T3 buildWhiteboardHtml survives hostile path and unwritable cache root', async () => {
  const env = loadExtension(process.platform);
  const root = tmpDir();
  try {
    const cfg = minimalConfigDir(root);
    // Block preferred cache path by placing a regular file where the dir belongs.
    fs.writeFileSync(path.join(root, 'md2pdf_cache'), 'blocked');
    const weird = path.join(root, 'dir with spaces & $var', "a&b [c] 'd'.md");
    fs.mkdirSync(path.dirname(weird), { recursive: true });
    fs.writeFileSync(weird, '# Hostile\n\nSome **text**.\n');
    const res = await withMockTools(() =>
      env.ext.buildWhiteboardHtml({ inputPath: weird, configDir: cfg }));
    assert(res.html.includes('<body'));
    assert.equal(res.workDir, undefined, 'dangling workDir returned');
    const fallback = path.join(os.tmpdir(), 'whiteboard-html-preview', process.platform, 'md2pdf_cache');
    assert(fs.existsSync(fallback), 'read-only cache fallback did not activate');
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
    env.restore();
  }
});

// T4 — Poisoned/incomplete ancestor config must not be silently used
test('T4 resolveConfigDir rejects incomplete config and falls through to bundled', async () => {
  const env = loadExtension(process.platform);
  const root = tmpDir();
  try {
    const fake = path.join(root, 'config');
    fs.mkdirSync(fake, { recursive: true });
    fs.writeFileSync(path.join(fake, 'markdown-normalizer.lua'), '-- poison');
    const bundled = minimalConfigDir(path.join(root, 'ext'));
    const doc = { fsPath: path.join(root, 'note.md') };
    const context = { extensionPath: path.dirname(bundled), globalStorageUri: { fsPath: root } };
    const cfgSetting = '';
    const mock = {
      ...env.ext,
      // Re-load with configPath pointing at the poisoned dir.
    };
    void mock; void cfgSetting;
    const env2 = loadExtension(process.platform, {
      workspace: {
        workspaceFolders: [{ uri: { fsPath: root } }],
        getConfiguration: () => ({ get: () => fake }),
      },
    });
    try {
      const chosen = await env2.ext.resolveConfigDir(doc, context);
      assert.notEqual(chosen, fake, 'incomplete config was accepted');
      assert.equal(chosen, bundled, 'did not fall through to bundled config');
    } finally {
      env2.restore();
    }
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
    env.restore();
  }
});

// T5 — Broken/partial remote config fetch
test('T5 downloadConfigFromRepo rejects core 404 and does not write corrupt bodies', async () => {
  const env = loadExtension(process.platform);
  const origGet = https.get;
  const root = tmpDir();
  let status = 404;
  https.get = (_url, _opts, cb) => {
    const res = new (require('node:events').EventEmitter)();
    res.statusCode = status;
    res.headers = {};
    res.resume = () => {};
    setImmediate(() => { cb(res); res.emit('data', ''); res.emit('end'); });
    return { setTimeout() {}, destroy() {}, on() {} };
  };
  try {
    await assert.rejects(
      env.ext.downloadConfigFromRepo(path.join(root, 'c'), 'https://example.invalid/config'),
      /HTTP 404/);
    assert(!fs.existsSync(path.join(root, 'c', 'markdown-normalizer.lua')),
      'failed core download left a file behind');
    // 500 on an optional file must not leave a corrupt empty file either.
    status = 500;
    await assert.rejects(
      env.ext.downloadConfigFromRepo(path.join(root, 'd'), 'https://example.invalid/config'),
      /HTTP 500/);
    assert(!fs.existsSync(path.join(root, 'd', 'tex-to-html-preprocessor.lua')));
  } finally {
    https.get = origGet;
    fs.rmSync(root, { recursive: true, force: true });
    env.restore();
  }
});

// T6 — Concurrent builds: latest wins guard present, temp dirs cleaned
test('T6 concurrent buildWhiteboardHtml calls clean up temp dirs', async () => {
  const env = loadExtension(process.platform);
  const root = tmpDir();
  const before = fs.readdirSync(os.tmpdir()).filter((n) => n.startsWith('wb-preview-'));
  try {
    const cfg = minimalConfigDir(root);
    const doc = path.join(root, 'race.md');
    fs.writeFileSync(doc, '# Race\n');
    const results = await withMockTools(() => Promise.all(
      [1, 2, 3].map(() => env.ext.buildWhiteboardHtml({ inputPath: doc, configDir: cfg }))));
    assert(results.every((r) => r.html.includes('<body')));
    assert(EXT_SRC.includes('entry.buildSeq !== seq'), 'buildSeq stale-result guard missing');
    const after = fs.readdirSync(os.tmpdir()).filter((n) => n.startsWith('wb-preview-'));
    assert.deepEqual(after, before, 'leftover wb-preview-* temp dirs');
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
    env.restore();
  }
});

// T7 — Untitled / hostile filenames and script-context escape
test('T7 transformHtmlForWebview escapes hostile bridge payload', () => {
  const env = loadExtension(process.platform);
  try {
    const html = '<!doctype html><html><head></head><body><h1>a&amp;b &lt;c&gt;</h1></body></html>';
    const out = env.ext.transformHtmlForWebview(html, {
      webview: { cspSource: 'vscode-webview-resource://mock', asWebviewUri: (u) => ({ toString: () => 'vscode-webview-resource://mock' + u.fsPath }) },
      configDir: REPO_CONFIG,
      docDir: __dirname,
      sourceAnchors: { anchors: [{ line: 1, text: '</script><img src=x onerror=alert(1)>' }], boxes: [], codeSpans: [] },
      mermaidSources: [],
    });
    const sync = out.match(/<script id="wbVsCodeSync">([\s\S]*?)<\/script>/);
    assert(sync, 'wbVsCodeSync missing');
    assert(!sync[1].includes('</script><img'), 'raw </script> breakout in bridge payload');
    assert(sync[1].includes('\\u003c/script>'), '< not escaped in bridge payload');
    assert(EXT_SRC.includes('function renderStatusHtml') && EXT_SRC.includes('esc(title)'),
      'status HTML escaper missing');
  } finally {
    env.restore();
  }
});

// T8 — Mermaid index trap: run=false excluded, PDF embeds replaced in order
test('T8 extractMermaidSources skips run=false and replacement preserves order', () => {
  const env = loadExtension(process.platform);
  try {
    const md = '```mermaid\nflowchart LR\n  A-->B\n```\n\n```mermaid run=false\nflowchart LR\n  X-->Y\n```\n';
    assert.deepEqual(env.ext.extractMermaidSources(md), ['flowchart LR\n  A-->B']);
    const wrapper = (h) => `<div style="position:relative;width:100%;padding-bottom:50%;height:0;margin:1em 0">`
      + `<embed src="data:application/pdf;base64,${h}" style="width:100%"></embed></div>`;
    const html = `<html><head></head><body>${wrapper('AAAA')}${wrapper('BBBB')}</body></html>`;
    const out = env.ext.transformHtmlForWebview(html, {
      webview: { cspSource: 'vscode-webview-resource://mock', asWebviewUri: (u) => ({ toString: () => 'vscode-webview-resource://mock' + u.fsPath }) },
      configDir: REPO_CONFIG,
      docDir: __dirname,
      mermaidSources: ['flowchart LR\n  A-->B', 'flowchart LR\n  C-->D'],
    });
    assert.equal((out.match(/class="mermaid wb-mermaid-diagram"/g) || []).length, 2);
    assert(out.includes('A--&gt;B') && out.includes('C--&gt;D'), 'diagram order swapped');
    assert(!out.includes('data:application/pdf;base64'), 'leftover PDF embed');
  } finally {
    env.restore();
  }
});

// T9 — Scroll sync & modal storm guards
test('T9 modal/scroll/save error guards intact', () => {
  assert(!/#wbBoxModalBackdrop[^;]*display:\s*none\s*!important/.test(EXT_SRC),
    'box modal force-hidden (marginboxes cannot open)');
  assert(EXT_SRC.includes('MutationObserver(syncVsCodeTheme)'), 'theme observer missing');
  assert(EXT_SRC.includes('entry.scrollBridgeDisabled'), 'scroll bridge state missing');
  assert(EXT_SRC.includes('Could not save HTML:'), 'wb:saveHtml error guard missing');
  assert(EXT_SRC.includes('Whiteboard HTML refresh failed:'), 'onDidSaveTextDocument error guard missing');
});

// T10 — Offline / strict CSP
test('T10 CSP and offline CDN references are predictable', () => {
  const env = loadExtension(process.platform);
  const html = '<html><head></head><body>'
    + '<div style="position:relative;width:100%;padding-bottom:50%;height:0">'
    + '<embed src="data:application/pdf;base64,AAAA" style="width:100%"></embed></div>'
    + '</body></html>';
  const out = env.ext.transformHtmlForWebview(html, {
    webview: { cspSource: 'vscode-webview-resource://mock', asWebviewUri: (u) => ({ toString: () => 'vscode-webview-resource://mock' + u.fsPath }) },
    configDir: REPO_CONFIG,
    docDir: __dirname,
    mermaidSources: ['A'],
  });
  assert(out.includes("default-src 'none'"));
  assert(out.includes('https://cdn.jsdelivr.net'), 'CDN origin missing from CSP');
  assert(EXT_SRC.includes('tex-svg-full.js'), 'MathJax CDN URL missing');
  assert(out.includes('https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js'));
  env.restore();
});
