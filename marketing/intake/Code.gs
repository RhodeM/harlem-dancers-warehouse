/**
 * HDW website details intake.
 * Receives answers and files from https://hdw-promo.pages.dev/details/
 * Answers  -> "HDW website details · answers" (Sheet, tabs: Answers, Submissions)
 * Files    -> "HDW website details (from the school)/Uploads/<date> · <sender>/"
 * Runs as Rhoden; anyone can submit; nobody can read anything back through it.
 */
var SHEET_ID = '1UUTYV5ifJAQkHII8q-RNiLBz4nyIc6MlUF1VxncvN7E';
var UPLOADS_ID = '1wdOXhADPMoXnSOtZoo1lZB3AE_3LMR2T';
var MAX_FILE_BYTES = 30 * 1024 * 1024;

function doGet() {
  return out({ ok: true, service: 'hdw-intake' });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var body = JSON.parse(e.postData.contents);
    if (body.kind === 'file') return out(saveFile(body));
    if (body.kind === 'answers') return out(saveAnswers(body));
    return out({ ok: false, error: 'unknown kind' });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function saveFile(b) {
  var bytes = Utilities.base64Decode(b.data || '');
  if (!bytes.length || bytes.length > MAX_FILE_BYTES) return { ok: false, error: 'file too large or empty' };
  var folder = submissionFolder(b.submission, b.from);
  var blob = Utilities.newBlob(bytes, String(b.type || 'application/octet-stream'), cleanName(b.name));
  var file = folder.createFile(blob);
  file.setDescription(String(b.field || '').slice(0, 200));
  return { ok: true, id: file.getId(), name: file.getName() };
}

function saveAnswers(b) {
  var ss = SpreadsheetApp.openById(SHEET_ID);
  var when = new Date();
  var from = cell(b.from), contact = cell(b.contact), sub = cell(b.submission);
  var answers = (b.answers || []).filter(function (a) { return a && String(a.value || '').trim() !== ''; });
  var sh = tab(ss, 'Answers', ['Received', 'Submission', 'From', 'Section', 'Field', 'Question', 'Answer']);
  if (answers.length) {
    var rows = answers.map(function (a) {
      return [when, sub, from, cell(a.section), cell(a.id), cell(a.label), cell(a.value)];
    });
    sh.getRange(sh.getLastRow() + 1, 1, rows.length, 7).setValues(rows);
  }
  var raw = tab(ss, 'Submissions', ['Received', 'Submission', 'From', 'Contact', 'Answers', 'Files', 'Raw JSON']);
  raw.appendRow([when, sub, from, contact, answers.length, (b.files || []).length, JSON.stringify(b).slice(0, 49000)]);
  return { ok: true, saved: answers.length };
}

function submissionFolder(id, from) {
  var root = DriveApp.getFolderById(UPLOADS_ID);
  var name = Utilities.formatDate(new Date(), 'America/New_York', 'yyyy-MM-dd') + ' · ' + cleanName(from || 'school') + ' · ' + cleanName(id || 'x').slice(-6);
  var it = root.getFoldersByName(name);
  return it.hasNext() ? it.next() : root.createFolder(name);
}

function tab(ss, name, header) {
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(header);
    sh.setFrozenRows(1);
    var first = ss.getSheetByName('Sheet1');
    if (first && first.getLastRow() === 0 && ss.getSheets().length > 1) ss.deleteSheet(first);
  }
  return sh;
}

// Text that starts like a formula is stored as plain text.
function cell(v) {
  var s = String(v == null ? '' : v).slice(0, 45000);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function cleanName(s) {
  return String(s || 'file').replace(/[\\\/:*?"<>|\u0000-\u001f]/g, '_').slice(0, 120);
}

function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
