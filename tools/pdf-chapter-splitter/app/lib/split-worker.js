// Runs qpdf (compiled to WebAssembly) off the main thread.
// Split: the textbook is written once to /in.pdf; each chapter is copied out with
//   qpdf --empty --copy-encryption=/in.pdf --pages /in.pdf RANGE -- /out.pdf
// so every chapter keeps the original file's encryption and permissions.
// Merge: each file is written to /m<key>.pdf; the merged file is
//   qpdf --empty [--encrypt ... --] --pages /m1.pdf 1-z /m2.pdf 1-z ... -- /out.pdf
// and, if any input is locked, it is locked with the strictest permissions of the inputs.
// Unlock: qpdf --decrypt [--password=PW] /m<key>.pdf /out.pdf writes an unencrypted copy.

// This qpdf build binds console.log/console.error when the module is created,
// so route them into a buffer first to capture qpdf's messages.
let lines = [];
console.log = (...a) => lines.push(a.join(' '));
console.error = (...a) => lines.push(a.join(' '));

importScripts('qpdf.js'); // defines the global factory `Module`

let mod = null;
const files = new Map(); // path -> Uint8Array, written again if the module has to be rebuilt after a crash
let password = '';

async function ready() {
  if (mod) return mod;
  mod = await Module({ noInitialRun: true, locateFile: () => 'qpdf.wasm' });
  for (const [path, bytes] of files) mod.FS.writeFile(path, bytes);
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

function lockOf(path, extra = []) {
  if (run(['--is-encrypted', path]).code !== 0) return { encrypted: false, perms: {} };
  const perms = {};
  for (const l of run(['--show-encryption', ...extra, path]).out) {
    const hit = /^(print high resolution|print low resolution|extract for any purpose|modify document assembly|modify forms|modify annotations|modify other|modify anything):\s*(allowed|not allowed)/.exec(l);
    if (hit) perms[hit[1]] = hit[2] === 'allowed';
  }
  return { encrypted: true, perms };
}

function output(id, r) {
  // qpdf exits 0 on success and 3 when it succeeded with warnings
  if (r.code !== 0 && r.code !== 3) {
    self.postMessage({ type: 'done', id, ok: false, error: r.out.filter(Boolean).slice(-3).join(' ') || 'qpdf exit code ' + r.code });
    return;
  }
  const bytes = mod.FS.readFile('/out.pdf');
  mod.FS.unlink('/out.pdf');
  self.postMessage({ type: 'done', id, ok: true, bytes: bytes.buffer, warnings: r.code === 3 }, [bytes.buffer]);
}

self.onmessage = async ({ data: m }) => {
  try {
    if (m.type === 'load') {
      files.clear();
      files.set('/in.pdf', new Uint8Array(m.bytes));
      password = m.password || '';
      mod = null;
      await ready();
      self.postMessage({ type: 'loaded', ...lockOf('/in.pdf', pw()) });
    } else if (m.type === 'split') {
      await ready();
      output(m.id, run(['--empty', '--copy-encryption=/in.pdf', '--encryption-file-password=' + password,
        '--allow-weak-crypto', '--pages', '/in.pdf', ...pw(), m.range, '--', '/out.pdf']));
    } else if (m.type === 'add') {
      const path = '/m' + m.key + '.pdf';
      files.set(path, new Uint8Array(m.bytes));
      await ready();
      mod.FS.writeFile(path, files.get(path));
      const np = run(['--show-npages', path]);
      const needsPw = np.code !== 0 && np.out.some((l) => /invalid password/i.test(l));
      const pages = np.code === 0 ? parseInt(np.out[0], 10) || 0 : 0;
      const lock = needsPw ? { encrypted: true, perms: {} } : lockOf(path);
      self.postMessage({ type: 'done', id: m.id, ok: true, ...lock, needsPw, pages });
    } else if (m.type === 'drop') {
      const path = '/m' + m.key + '.pdf';
      files.delete(path);
      try { mod && mod.FS.unlink(path); } catch {}
    } else if (m.type === 'unlock') {
      await ready();
      output(m.id, run(['--decrypt', ...(m.password ? ['--password=' + m.password] : []), '/m' + m.key + '.pdf', '/out.pdf']));
    } else if (m.type === 'merge') {
      await ready();
      const enc = m.lock ? ['--encrypt', '--user-password=', '--owner-password=' + m.lock.owner, '--bits=256',
        '--print=' + m.lock.print, '--extract=' + m.lock.extract, '--assemble=' + m.lock.assemble,
        '--form=' + m.lock.form, '--annotate=' + m.lock.annotate, '--modify-other=' + m.lock.other, '--'] : [];
      output(m.id, run(['--empty', ...enc, '--pages', ...m.keys.flatMap((k) => ['/m' + k + '.pdf', '1-z']), '--', '/out.pdf']));
    }
  } catch (e) {
    mod = null;
    self.postMessage({ type: m.type === 'load' ? 'load' : 'done', id: m.id, ok: false, error: String(e && e.message || e) });
  }
};
