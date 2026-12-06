/* Tiny renderer for the design boards: expands sc-for / sc-if and {{holes}}, wires onClick handlers. */
class DCLogic {
  constructor(p) { this.props = p || {}; this.state = {}; }
  setState(s) { Object.assign(this.state, s); window.__dcRender(); }
  renderVals() { return {}; }
}

(function () {
  const HOLE = /\{\{\s*([^}]+?)\s*\}\}/g;
  const ONE = /^\s*\{\{\s*([^}]+?)\s*\}\}\s*$/;

  function get(path, scope) {
    path = path.trim();
    if (path === 'true') return true;
    if (path === 'false') return false;
    return path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), scope);
  }
  function interp(str, scope) {
    return str.replace(HOLE, (m, p) => { const v = get(p, scope); return v == null ? '' : String(v); });
  }
  function truthy(v) { return !!v && v !== 'false' && v !== '0'; }

  function proc(node, scope) {
    for (const child of Array.from(node.childNodes)) {
      if (child.nodeType === 3) {
        if (child.data.indexOf('{{') > -1) child.data = interp(child.data, scope);
        continue;
      }
      if (child.nodeType !== 1) continue;
      const tag = child.tagName.toLowerCase();
      if (tag === 'sc-for') {
        const m = (child.getAttribute('list') || '').match(ONE);
        const list = (m && get(m[1], scope)) || [];
        const as = child.getAttribute('as') || 'item';
        const out = document.createDocumentFragment();
        list.forEach((it) => {
          const f = document.createDocumentFragment();
          Array.from(child.childNodes).forEach((n) => f.appendChild(n.cloneNode(true)));
          const s = Object.create(scope); s[as] = it;
          proc(f, s);
          out.appendChild(f);
        });
        child.replaceWith(out);
        continue;
      }
      if (tag === 'sc-if') {
        const m = (child.getAttribute('value') || '').match(ONE);
        const ok = m ? truthy(get(m[1], scope)) : false;
        if (!ok) { child.remove(); continue; }
        const f = document.createDocumentFragment();
        Array.from(child.childNodes).forEach((n) => f.appendChild(n));
        proc(f, scope);
        child.replaceWith(f);
        continue;
      }
      for (const a of Array.from(child.attributes)) {
        if (a.value.indexOf('{{') < 0) continue;
        const m = a.value.match(ONE);
        if (a.name.startsWith('on') && m) {
          const fn = get(m[1], scope);
          child.removeAttribute(a.name);
          if (typeof fn === 'function') child.addEventListener(a.name.slice(2).toLowerCase(), (e) => { e.preventDefault(); fn(e); });
        } else {
          child.setAttribute(a.name, interp(a.value, scope));
        }
      }
      proc(child, scope);
    }
  }

  let comp = null;
  window.__dcRender = function () {
    const root = document.getElementById('dc-root');
    const tpl = document.getElementById('dc-tpl');
    // remember which control had focus so keyboard users keep their place
    const focusables = Array.from(root.querySelectorAll('button,a,summary'));
    const fi = focusables.indexOf(document.activeElement);
    const open = Array.from(root.querySelectorAll('details')).map((d) => d.open);
    document.dispatchEvent(new CustomEvent('dc:before', { detail: { root: root } }));
    const vals = comp ? comp.renderVals() : {};
    const frag = tpl.content.cloneNode(true);
    proc(frag, vals);
    root.replaceChildren(frag);
    Array.from(root.querySelectorAll('details')).forEach((d, i) => { if (open[i]) d.open = true; });
    if (fi > -1) { const f = root.querySelectorAll('button,a,summary')[fi]; if (f) f.focus({ preventScroll: true }); }
    document.dispatchEvent(new CustomEvent('dc:after', { detail: { root: root } }));
  };

  // mock forms in the drafts never submit anywhere
  document.addEventListener('submit', function (e) { e.preventDefault(); });

  document.addEventListener('DOMContentLoaded', function () {
    if (typeof Component !== 'undefined') comp = new Component({});
    window.__dcRender();
  });
})();
