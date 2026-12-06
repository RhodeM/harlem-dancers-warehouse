// Tap-to-answer feedback panels with WhatsApp, email and copy sending.
// Each page sets window.HDW = {key, header, sendLabel, waHint, emailHint, forms, order, general}
(function () {
  var C = window.HDW || {};
  var FORMS = C.forms || {};
  var ORDER = C.order || [];
  var GEN = C.general || null; // id of the "send everything" panel, if any

  // ---------- share bars: <div class="share" data-url="/promo/" data-title="..."> ----------
  document.querySelectorAll('.share[data-url]').forEach(function (bar) {
    var url = new URL(bar.getAttribute('data-url'), location.href).href;
    var title = bar.getAttribute('data-title') || document.title;
    var st = document.createElement('span'); st.className = 'st'; st.setAttribute('role', 'status');
    var lab = document.createElement('b'); lab.textContent = bar.getAttribute('data-label') || 'Share just this:';
    bar.appendChild(lab);
    if (navigator.share) {
      var ns = document.createElement('button'); ns.type = 'button'; ns.textContent = 'Share…';
      ns.addEventListener('click', function () { navigator.share({title: title, url: url}).catch(function () {}); });
      bar.appendChild(ns);
    }
    var wa = document.createElement('a'); wa.textContent = 'WhatsApp'; wa.target = '_blank'; wa.rel = 'noopener';
    wa.href = 'https://wa.me/?text=' + encodeURIComponent(title + ': ' + url);
    bar.appendChild(wa);
    var cp = document.createElement('button'); cp.type = 'button'; cp.textContent = 'Copy link';
    cp.addEventListener('click', function () { copy(url, function () { st.textContent = 'Link copied.'; }); });
    bar.appendChild(cp);
    var op = document.createElement('a'); op.textContent = 'Open page ↗'; op.href = url; op.target = '_blank'; op.rel = 'noopener';
    if (bar.hasAttribute('data-open')) bar.appendChild(op);
    bar.appendChild(st);
  });

  if (!Object.keys(FORMS).length) return;

  // ---------- storage ----------
  var KEY = C.key || 'hdw-feedback';
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { state = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function S(sec) { return state[sec] || (state[sec] = {}); }
  // who is sending: several people give feedback, so every message carries the sender's name
  var NAME_KEY = 'hdw-sender-name';
  function getName() { try { return (localStorage.getItem(NAME_KEY) || '').trim(); } catch (e) { return ''; } }
  function setName(v) { try { localStorage.setItem(NAME_KEY, v); } catch (e) {} }

  function optLabel(o) { return typeof o === 'string' ? o : o.label; }
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    for (var k in (attrs || {})) { if (k === 'text') n.textContent = attrs[k]; else n.setAttribute(k, attrs[k]); }
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function copy(t, done) {
    var fb = function () {
      var a = document.createElement('textarea'); a.value = t; a.style.position = 'fixed'; a.style.opacity = '0';
      document.body.appendChild(a); a.select(); try { document.execCommand('copy'); } catch (e) {} document.body.removeChild(a); done();
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, fb); else fb();
  }
  function isOn(sec, qid, label) {
    var v = (state[sec] || {})[qid];
    return !!(v && v.picks && v.picks.indexOf(label) > -1);
  }
  var SOLO = /^(Nothing|Looks right|None)/;

  // ---------- one panel ----------
  function renderForm(sec) {
    var box = document.querySelector('[data-fb="' + sec + '"]');
    if (!box) return;
    var form = FORMS[sec], st = S(sec);
    var sect = box.closest('section'), lvl = sect && sect.querySelector('h2') ? 'h3' : 'h2'; // follow the page's heading outline
    box.appendChild(el(lvl, {class: 'fbh', text: form.heading || 'Your feedback on this'}));
    box.appendChild(el('p', {class: 'hint', text: form.hint || 'Tap any answers that fit. You can add your own words too.'}));

    form.qs.forEach(function (q) {
      var qid = sec + '-' + q.id;
      var wrap = el('div', {class: 'q', role: 'group', 'aria-labelledby': qid + '-l'});
      var lab = el('p', {class: 'ql', id: qid + '-l', text: q.label});
      if (q.hint) lab.appendChild(el('small', {text: q.hint}));

      if (q.type === 'text') {
        wrap.appendChild(lab);
        var ti = el('input', {class: 't', type: 'text', placeholder: q.ph || '', 'aria-labelledby': qid + '-l', autocomplete: q.auto || 'off'});
        ti.value = (st[q.id] && st[q.id].text) || '';
        ti.addEventListener('input', function () { var v = S(sec)[q.id] || (S(sec)[q.id] = {}); v.text = ti.value; changed(); });
        wrap.appendChild(ti);
        box.appendChild(wrap);
        return;
      }
      if (q.type === 'photo') {
        var pq = el('div', {class: 'photoq'});
        pq.appendChild(el('img', {src: q.img, alt: q.alt}));
        var right = el('div');
        right.appendChild(lab);
        var inp = el('input', {class: 't', type: 'text', placeholder: q.ph, 'aria-labelledby': qid + '-l'});
        inp.value = (st[q.id] && st[q.id].text) || '';
        inp.addEventListener('input', function () { var v = S(sec)[q.id] || (S(sec)[q.id] = {}); v.text = inp.value; changed(); });
        right.appendChild(inp);
        var ch = el('div', {class: 'chips'});
        q.opts.forEach(function (o) { ch.appendChild(chip(sec, q, o, false)); });
        right.appendChild(ch);
        pq.appendChild(right);
        wrap.appendChild(pq);
        box.appendChild(wrap);
        return;
      }
      wrap.appendChild(lab);
      var chips = el('div', {class: 'chips'});
      q.opts.forEach(function (o) { chips.appendChild(chip(sec, q, o, false)); });
      var otherOpt = {label: 'Something else…', ask: 'Tell us more'};
      if (q.other) chips.appendChild(chip(sec, q, otherOpt, true));
      wrap.appendChild(chips);
      q.opts.concat(q.other ? [otherOpt] : []).forEach(function (o) {
        if (typeof o === 'string' || !o.ask) return;
        var key = o.label;
        var mi = el('div', {class: 'more-in'});
        var inp = el('input', {class: 't', type: 'text', placeholder: o.ask, 'aria-label': o.ask});
        inp.value = (st[q.id] && st[q.id].extra && st[q.id].extra[key]) || '';
        inp.addEventListener('input', function () {
          var v = S(sec)[q.id] || (S(sec)[q.id] = {}); v.extra = v.extra || {}; v.extra[key] = inp.value; changed();
        });
        mi.appendChild(inp);
        mi.hidden = !isOn(sec, q.id, key);
        mi.dataset.for = qid + '|' + key;
        wrap.appendChild(mi);
      });
      box.appendChild(wrap);
    });

    // notes
    var nq = el('div', {class: 'q'});
    var nid = sec + '-notes';
    nq.appendChild(el('label', {class: 'ql', for: nid, text: form.notesLabel || 'Anything else about this? (optional)'}));
    var ta = el('textarea', {class: 't', id: nid, placeholder: form.notesPh || 'Write or speak your thoughts here…'});
    ta.value = st.notes || '';
    ta.addEventListener('input', function () { S(sec).notes = ta.value; changed(); });
    nq.appendChild(ta);
    box.appendChild(nq);

    // send
    var send = el('div', {class: 'send'});
    send.appendChild(el('p', {class: 'sl', text: form.sendLabel || C.sendLabel || 'Send your thoughts'}));
    if (sec === GEN) send.appendChild(el('div', {class: 'tally', id: 'tally'}));
    var wid = 'who-' + sec;
    var who = el('div', {class: 'who'});
    who.appendChild(el('label', {for: wid, text: 'Your name'}));
    var wi = el('input', {id: wid, class: 't who-in', type: 'text', autocomplete: 'name', placeholder: 'So Rhoden knows who it’s from'});
    wi.value = getName();
    wi.addEventListener('input', function () {
      setName(wi.value);
      document.querySelectorAll('.who-in').forEach(function (o) { if (o !== wi) o.value = wi.value; });
    });
    who.appendChild(wi);
    send.appendChild(who);
    var row = el('div', {class: 'row'});
    var IN = window.HDW_INTAKE;
    var dn = IN ? el('button', {class: 'btn go', type: 'button', text: sec === GEN ? 'Send everything' : 'Send'}) : null;
    if (dn) row.appendChild(dn);
    var wa = el('button', {class: 'btn wa', type: 'button', text: 'Send on WhatsApp'});
    var em = el('button', {class: 'btn em', type: 'button', text: 'Send by email'});
    var cp = el('button', {class: 'btn cp', type: 'button', text: 'Copy'});
    row.appendChild(wa); row.appendChild(em); row.appendChild(cp);
    send.appendChild(row);
    var status = el('span', {class: 'status', role: 'status'});
    send.appendChild(status);
    var pv = el('details', {class: 'more'});
    pv.appendChild(el('summary', {text: 'See the message'}));
    var pre = el('pre', {class: 'preview'});
    pv.appendChild(pre);
    pv.addEventListener('toggle', function () { pre.textContent = message(sec) || 'Nothing yet. Tap some answers above.'; });
    send.appendChild(pv);
    box.appendChild(send);

    function txt() {
      var m = message(sec);
      if (!m) { status.textContent = 'Tap at least one answer first.'; return null; }
      if (!getName()) { status.textContent = 'Add your name first, so Rhoden knows who it’s from.'; wi.focus(); return null; }
      return m;
    }
    wa.addEventListener('click', function () {
      var m = txt(); if (!m) return;
      window.open('https://wa.me/?text=' + encodeURIComponent(m), '_blank', 'noopener');
      status.textContent = C.waHint || 'WhatsApp is opening. Choose who to send it to and press send.';
    });
    em.addEventListener('click', function () {
      var m = txt(); if (!m) return;
      location.href = 'mailto:?subject=' + encodeURIComponent((C.subject || 'Feedback') + (getName() ? ' from ' + getName() : '') + ': ' + (form.short || form.title)) + '&body=' + encodeURIComponent(m);
      status.textContent = C.emailHint || 'Your email app is opening. Add who it’s for and press send.';
    });
    if (dn) dn.addEventListener('click', function () {
      var m = txt(); if (!m) return;
      if (!IN.ready) { status.textContent = 'Direct sending isn’t switched on yet. Use WhatsApp or email for now.'; return; }
      var secs = sec === GEN ? ORDER.concat([GEN]) : [sec], ans = [];
      secs.forEach(function (s2) { ans = ans.concat(items(s2)); });
      dn.disabled = true; status.textContent = 'Sending…';
      IN.sendAnswers({submission: IN.newId(), from: getName(), contact: '', answers: ans})
        .then(function () { status.textContent = 'Sent. Thank you! Rhoden has it. You can change answers and send again anytime.'; })
        .catch(function () { status.textContent = 'That didn’t go through. Try again in a minute, or use WhatsApp or email.'; })
        .then(function () { dn.disabled = false; });
    });
    cp.addEventListener('click', function () {
      var m = txt(); if (!m) return;
      copy(m, function () { status.textContent = 'Copied. Paste it into a text, WhatsApp or email.'; });
    });
  }

  function chip(sec, q, o, isOther) {
    var label = optLabel(o);
    var b = el('button', {type: 'button', class: 'chip' + (isOther ? ' other' : ''), 'aria-pressed': String(isOn(sec, q.id, label)), text: label});
    b.addEventListener('click', function () {
      var v = S(sec)[q.id] || (S(sec)[q.id] = {});
      v.picks = v.picks || [];
      var on = v.picks.indexOf(label) > -1;
      if (q.type === 'single' || q.type === 'photo') {
        v.picks = on ? [] : [label];
      } else if (on) {
        v.picks.splice(v.picks.indexOf(label), 1);
      } else {
        v.picks = SOLO.test(label) ? [] : v.picks.filter(function (p) { return !SOLO.test(p); });
        v.picks.push(label);
      }
      b.parentNode.querySelectorAll('.chip').forEach(function (c) { c.setAttribute('aria-pressed', String(v.picks.indexOf(c.textContent) > -1)); });
      var qid = sec + '-' + q.id;
      document.querySelectorAll('.more-in').forEach(function (mi) {
        var parts = (mi.dataset.for || '').split('|');
        if (parts[0] !== qid) return;
        var show = v.picks.indexOf(parts[1]) > -1, was = !mi.hidden;
        mi.hidden = !show;
        if (show && !was) { var i = mi.querySelector('input'); if (i) i.focus(); }
      });
      changed();
    });
    return b;
  }

  // ---------- messages ----------
  function sectionLines(sec) {
    var form = FORMS[sec], st = state[sec] || {}, out = [];
    form.qs.forEach(function (q) {
      var v = st[q.id]; if (!v) return;
      var parts = (v.picks || []).map(function (p) {
        var ex = v.extra && v.extra[p] && v.extra[p].trim();
        var base = p.replace(/…$/, '');
        return ex ? base + ' (' + ex + ')' : base;
      });
      if ((q.type === 'photo' || q.type === 'text') && v.text && v.text.trim()) parts.unshift(v.text.trim());
      if (!parts.length) return;
      out.push('• ' + (q.short || q.label.replace(/[?:].*$/, '')) + ': ' + parts.join(', '));
    });
    if (st.notes && st.notes.trim()) out.push('• Notes: ' + st.notes.trim());
    return out;
  }
  function items(sec) {
    var form = FORMS[sec], st = state[sec] || {}, out = [], where = (C.header || 'Feedback') + ' · ' + form.title;
    form.qs.forEach(function (q) {
      var v = st[q.id]; if (!v) return;
      var parts = (v.picks || []).map(function (p) {
        var ex = v.extra && v.extra[p] && v.extra[p].trim();
        var base = p.replace(/…$/, '');
        return ex ? base + ' (' + ex + ')' : base;
      });
      if ((q.type === 'photo' || q.type === 'text') && v.text && v.text.trim()) parts.unshift(v.text.trim());
      if (parts.length) out.push({section: where, id: sec + '.' + q.id, label: q.short || q.label, value: parts.join(', ')});
    });
    if (st.notes && st.notes.trim()) out.push({section: where, id: sec + '.notes', label: 'Notes', value: st.notes.trim()});
    return out;
  }
  function message(sec) {
    var head = (C.header || 'Feedback') + (getName() ? '\nFrom: ' + getName() : '');
    if (sec !== GEN) {
      var l = sectionLines(sec);
      return l.length ? head + '\n' + FORMS[sec].title + '\n' + l.join('\n') : '';
    }
    var blocks = [];
    ORDER.forEach(function (s) { var l = sectionLines(s); if (l.length) blocks.push(FORMS[s].title + '\n' + l.join('\n')); });
    var g = sectionLines(GEN); if (g.length) blocks.push(FORMS[GEN].title + '\n' + g.join('\n'));
    return blocks.length ? head + '\n\n' + blocks.join('\n\n') : '';
  }
  function answered(sec) { return sectionLines(sec).length > 0; }

  // ---------- progress nav (hub only) ----------
  var prog = document.getElementById('prog');
  if (prog) {
    var navN = 0;
    ORDER.concat(C.navExtra || [], GEN ? [GEN] : []).forEach(function (s) {
      if (typeof s === 'object') {
        // a section with its own page (the details form): numbered, marked done once something was sent from it
        var ax = el('a', {href: '#' + s.anchor});
        var nx = el('span', {class: 'n'}); nx.appendChild(el('span', {text: String(++navN)}));
        ax.appendChild(nx); ax.appendChild(document.createTextNode(s.short));
        try { if ((JSON.parse(localStorage.getItem(s.doneKey)) || {}).sentAt) ax.classList.add('done'); } catch (e) {}
        prog.appendChild(ax); return;
      }
      var isGen = s === GEN, i = isGen ? 0 : navN++;
      var a = el('a', {href: '#' + (FORMS[s].anchor || s), 'data-s': s});
      var n = el('span', {class: 'n'}); n.appendChild(el('span', {text: isGen ? '→' : String(i + 1)}));
      a.appendChild(n); a.appendChild(document.createTextNode(isGen ? 'Send all' : (FORMS[s].short || FORMS[s].title)));
      prog.appendChild(a);
    });
  }
  function refresh() {
    if (prog) prog.querySelectorAll('a').forEach(function (a) {
      var s = a.getAttribute('data-s'); if (s && s !== GEN) a.classList.toggle('done', answered(s));
    });
    var t = document.getElementById('tally');
    if (t) {
      t.innerHTML = '';
      ORDER.forEach(function (s) {
        var ok = answered(s);
        var sp = el('span', {text: (ok ? '✓ ' : '') + (FORMS[s].short || FORMS[s].title)});
        if (ok) sp.className = 'done';
        t.appendChild(sp);
      });
    }
  }
  function changed() { save(); refresh(); }

  ORDER.concat(GEN ? [GEN] : []).forEach(renderForm);
  refresh();
})();
