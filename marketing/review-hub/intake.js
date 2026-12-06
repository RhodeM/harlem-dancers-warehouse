// Sends answers and files to the school-details Google script (answers -> Sheet, files -> Drive folder in Rhoden's Drive).
// The script only accepts new rows and files; nothing can be read back through it.
window.HDW_INTAKE = (function () {
  var ENDPOINT = 'https://script.google.com/macros/s/AKfycbzFVBGBC5UhAID4AzKCUst2qVILmczPL09Bv-ZQ0aMk6oM-8q5L7WOCz7L8iECMj-TiTQ/exec';
  var MAX = 25 * 1024 * 1024;

  function post(body) {
    // text/plain keeps this a "simple" request, so the browser doesn't need a CORS preflight.
    return fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body), redirect: 'follow' })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (!j || !j.ok) throw new Error((j && j.error) || 'not saved'); return j; });
  }
  function newId() {
    var a = new Uint8Array(8); (window.crypto || {}).getRandomValues ? crypto.getRandomValues(a) : a.forEach(function (_, i) { a[i] = Math.random() * 256; });
    return Date.now().toString(36) + '-' + Array.from(a, function (b) { return b.toString(16).padStart(2, '0'); }).join('');
  }
  function readB64(file) {
    return new Promise(function (ok, bad) {
      var r = new FileReader();
      r.onload = function () { ok(String(r.result).split(',')[1] || ''); };
      r.onerror = function () { bad(r.error); };
      r.readAsDataURL(file);
    });
  }
  function sendFile(file, meta) {
    if (file.size > MAX) return Promise.reject(new Error(file.name + ' is over 25 MB. Paste a link to it instead.'));
    return readB64(file).then(function (data) {
      return post({ kind: 'file', submission: meta.submission, from: meta.from, field: meta.field, name: file.name, type: file.type, data: data });
    });
  }
  function sendAnswers(payload) {
    payload.kind = 'answers';
    payload.page = location.pathname;
    return post(payload);
  }
  return { post: post, newId: newId, sendFile: sendFile, sendAnswers: sendAnswers, MAX: MAX, ready: ENDPOINT.indexOf('__') < 0 };
})();
