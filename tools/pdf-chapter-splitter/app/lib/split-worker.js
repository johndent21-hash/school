// Runs qpdf (compiled to WebAssembly) off the main thread.
// The textbook is written once into qpdf's in-memory file system; each chapter
// is then copied out with: qpdf --empty --copy-encryption=in --pages in RANGE -- out
// so every chapter keeps the original file's encryption and permissions.

// This qpdf build binds console.log/console.error when the module is created,
// so route them into a buffer first to capture qpdf's messages.
let lines = [];
console.log = (...a) => lines.push(a.join(' '));
console.error = (...a) => lines.push(a.join(' '));

importScripts('qpdf.js'); // defines the global factory `Module`

let mod = null;
let source = null; // Uint8Array of the textbook, kept to rebuild the module after a crash
let password = '';

async function ready() {
  if (mod) return mod;
  mod = await Module({ noInitialRun: true, locateFile: () => 'qpdf.wasm' });
  if (source) mod.FS.writeFile('/in.pdf', source);
  return mod;
}

function run(args) {
  lines = [];
  let code;
  try {
    code = mod.callMain(args);
  } catch (e) {
    code = e && typeof e.status === 'number' ? e.status : -1;
    if (code === -1) { lines.push(String(e && e.message || e)); mod = null; }
  }
  return { code, out: lines.slice() };
}

const pw = () => (password ? ['--password=' + password] : []);

self.onmessage = async ({ data: m }) => {
  try {
    if (m.type === 'load') {
      source = new Uint8Array(m.bytes);
      password = m.password || '';
      mod = null;
      await ready();
      const encrypted = run(['--is-encrypted', '/in.pdf']).code === 0;
      const perms = {};
      if (encrypted) {
        for (const l of run(['--show-encryption', ...pw(), '/in.pdf']).out) {
          const hit = /^(print high resolution|extract for any purpose|modify anything):\s*(allowed|not allowed)/.exec(l);
          if (hit) perms[hit[1]] = hit[2] === 'allowed';
        }
      }
      self.postMessage({ type: 'loaded', encrypted, perms });
    } else if (m.type === 'split') {
      await ready();
      const args = ['--empty', '--copy-encryption=/in.pdf', '--encryption-file-password=' + password,
        '--allow-weak-crypto', '--pages', '/in.pdf', ...pw(), m.range, '--', '/out.pdf'];
      const r = run(args);
      // qpdf exits 0 on success and 3 when it succeeded with warnings
      if (r.code !== 0 && r.code !== 3) {
        self.postMessage({ type: 'split', id: m.id, ok: false, error: r.out.filter(Boolean).slice(-3).join(' ') || 'qpdf exit code ' + r.code });
        return;
      }
      const bytes = mod.FS.readFile('/out.pdf');
      mod.FS.unlink('/out.pdf');
      self.postMessage({ type: 'split', id: m.id, ok: true, bytes: bytes.buffer, warnings: r.code === 3 }, [bytes.buffer]);
    }
  } catch (e) {
    mod = null;
    self.postMessage({ type: m.type, id: m.id, ok: false, error: String(e && e.message || e) });
  }
};
