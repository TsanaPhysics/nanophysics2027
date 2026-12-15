/**
 * ============================================================================
 * Google Apps Script Database Backend for 4014971 Physical Nanotechnology (RBRU)
 * Supports: Multi-Sheet CRUD (list, insert, upsert, delete), LockService,
 *           Admin Key Protection, and Automatic JSON Snapshot to Google Drive.
 * ============================================================================
 * Setup (ใช้บัญชี @gmail.com ส่วนตัว เพื่อไม่ให้ติดสิทธิ์ HTTP 403 ขององค์กร):
 * 1. สร้าง Google Sheet ใหม่ -> Extensions > Apps Script
 * 2. วางโค้ดนี้ทั้งหมด, เปลี่ยน ADMIN_KEY ด้านล่าง แล้วกด Save
 * 3. Deploy > New deployment > Type: Web app
 *    - Execute as: Me
 *    - Who has access: Anyone
 * 4. คัดลอก URL ที่ลงท้ายด้วย /exec ไปใส่ใน data/cloud-config.json ("gas_webapp_url")
 * 5. ทดสอบใน Incognito: <URL>?action=ping -> {"ok":true,...}
 * ============================================================================
 */

const SPREADSHEET_ID = ''; // ปล่อยว่างเพื่อผูกกับ Google Sheet ปัจจุบันอัตโนมัติ
const ADMIN_KEY = 'CHANGE_ME_NANO_ADMIN_KEY';
const DRIVE_FOLDER_NAME = 'NanoPhysics2027_GSheets_JSON_DB';
const DRIVE_JSON_FILENAME = 'nanophysics2027_database_snapshot.json';

// โครงสร้างชีตทั้งหมดของรายวิชา 4014971 นาโนเทคโนโลยีเชิงฟิสิกส์ (สร้างอัตโนมัติเมื่อเรียกใช้งาน)
const TABLES_SCHEMA = {
  Users: ['student_id', 'student_name', 'email', 'department', 'role', 'created_at'],
  Submissions: [
    'submission_id', 'student_id', 'student_name', 'week', 'assignment_title',
    'work_link', 'decomp_text', 'pattern_text', 'abstr_text', 'algo_text',
    'reflection_text', 'total_score', 'grade', 'proficiency_level', 'created_at'
  ],
  QuizResults: [
    'id', 'student_id', 'student_name', 'quiz_id', 'quiz_title',
    'correct_count', 'total_questions', 'percentage', 'scaled_score',
    'max_score', 'passed', 'submitted_at'
  ],
  LabResults: [
    'result_id', 'student_id', 'student_name', 'section', 'lab_id',
    'lab_title', 'week', 'clo', 'n_rows', 'score_data',
    'score_analysis', 'score_conclusion', 'score_total', 'created_at'
  ],
  StudentProgress: ['student_id', 'completed_weeks_json', 'scores_json', 'updated_at'],
  Certificates: ['cert_id', 'student_id', 'student_name', 'total_score', 'grade', 'issued_at']
};

function getSpreadsheet_() {
  return SPREADSHEET_ID ? SpreadsheetApp.openById(SPREADSHEET_ID) : SpreadsheetApp.getActiveSpreadsheet();
}

function nowIso_() {
  return Utilities.formatDate(new Date(), 'Asia/Bangkok', 'yyyy-MM-dd HH:mm:ss');
}

function jsonOut_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function ensureTable_(ss, tableName) {
  if (!TABLES_SCHEMA[tableName]) {
    throw new Error('Unknown table: ' + tableName);
  }
  let sh = ss.getSheetByName(tableName);
  if (!sh) {
    sh = ss.insertSheet(tableName);
    sh.appendRow(TABLES_SCHEMA[tableName]);
    sh.setFrozenRows(1);
  }
  return sh;
}

function ensureAllTables_(ss) {
  const out = {};
  Object.keys(TABLES_SCHEMA).forEach(function (name) {
    out[name] = ensureTable_(ss, name);
  });
  return out;
}

function readTable_(sheet) {
  const vals = sheet.getDataRange().getValues();
  if (vals.length < 2) return [];
  const headers = vals[0].map(function (h) { return String(h).trim(); });
  const rows = [];
  for (let i = 1; i < vals.length; i++) {
    const obj = {};
    let empty = true;
    for (let c = 0; c < headers.length; c++) {
      const v = vals[i][c];
      if (v !== '' && v !== null && v !== undefined) empty = false;
      obj[headers[c]] = v;
    }
    if (!empty) rows.push(obj);
  }
  return rows;
}

function buildSnapshot_(ss) {
  const sheets = ensureAllTables_(ss);
  const tables = {};
  Object.keys(sheets).forEach(function (name) {
    tables[name] = readTable_(sheets[name]);
  });
  return {
    exported_at: nowIso_(),
    spreadsheet_id: ss.getId(),
    tables: tables
  };
}

function saveSnapshotToDrive_(ss) {
  try {
    const snap = buildSnapshot_(ss);
    const folders = DriveApp.getFoldersByName(DRIVE_FOLDER_NAME);
    const folder = folders.hasNext() ? folders.next() : DriveApp.createFolder(DRIVE_FOLDER_NAME);
    const files = folder.getFilesByName(DRIVE_JSON_FILENAME);
    const content = JSON.stringify(snap, null, 2);
    const file = files.hasNext()
      ? (function () { const f = files.next(); f.setContent(content); return f; })()
      : folder.createFile(DRIVE_JSON_FILENAME, content, MimeType.PLAIN_TEXT);
    return { ok: true, file_id: file.getId(), file_url: file.getUrl(), updated_at: snap.exported_at };
  } catch (err) {
    return { ok: false, error: String(err) };
  }
}

function doGet(e) {
  try {
    const params = (e && e.parameter) ? e.parameter : {};
    const action = String(params.action || 'ping').trim();
    const ss = getSpreadsheet_();

    if (action === 'ping') {
      ensureAllTables_(ss);
      return jsonOut_({ ok: true, service: 'NanoPhysics 2027 GSheets DB', tables: Object.keys(TABLES_SCHEMA), timestamp: nowIso_() });
    }

    if (action === 'list') {
      const table = String(params.table || 'Submissions').trim();
      const sh = ensureTable_(ss, table);
      let rows = readTable_(sh);
      if (params.filter_col && params.filter_val !== undefined) {
        const col = String(params.filter_col);
        const val = String(params.filter_val);
        rows = rows.filter(function (r) { return String(r[col]) === val; });
      }
      return jsonOut_({ ok: true, table: table, count: rows.length, rows: rows });
    }

    if (action === 'export_json') {
      if (String(params.admin_key || '') !== ADMIN_KEY) {
        return jsonOut_({ ok: false, error: 'Unauthorized admin_key' });
      }
      const snap = buildSnapshot_(ss);
      const drive = saveSnapshotToDrive_(ss);
      return jsonOut_({ ok: true, drive: drive, snapshot: snap });
    }

    return jsonOut_({ ok: false, error: 'Unknown GET action: ' + action });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  }
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(15000);
    const body = JSON.parse((e && e.postData && e.postData.contents) ? e.postData.contents : '{}');
    const action = String(body.action || 'insert').trim();
    const table = String(body.table || 'Submissions').trim();
    const ss = getSpreadsheet_();
    const sh = ensureTable_(ss, table);
    const cols = TABLES_SCHEMA[table];
    const stamp = nowIso_();

    if (action === 'insert') {
      const data = body.row || {};
      const nextId = sh.getLastRow();
      const rowArr = cols.map(function (c) {
        if ((c === 'id' || c === 'submission_id' || c === 'result_id' || c === 'cert_id') && (data[c] === undefined || data[c] === '')) {
          return c === 'id' ? nextId : (c.toUpperCase().slice(0, 3) + '-' + Date.now());
        }
        if ((c === 'created_at' || c === 'updated_at' || c === 'submitted_at' || c === 'issued_at') && !data[c]) return stamp;
        const v = data[c];
        return typeof v === 'object' && v !== null ? JSON.stringify(v) : (v !== undefined ? v : '');
      });
      sh.appendRow(rowArr);
      const drive = body.sync_drive === false ? null : saveSnapshotToDrive_(ss);
      return jsonOut_({ ok: true, action: 'insert', table: table, id: rowArr[0], drive: drive, timestamp: stamp });
    }

    if (action === 'upsert') {
      const keyCol = String(body.key_col || cols[0]);
      const data = body.row || {};
      const keyVal = String(data[keyCol] || '');
      if (!keyVal) return jsonOut_({ ok: false, error: 'Missing key value for ' + keyCol });
      const keyIdx = cols.indexOf(keyCol);
      if (keyIdx === -1) return jsonOut_({ ok: false, error: 'Invalid key_col: ' + keyCol });

      const vals = sh.getDataRange().getValues();
      let foundRow = -1;
      for (let r = 1; r < vals.length; r++) {
        if (String(vals[r][keyIdx]) === keyVal) { foundRow = r + 1; break; }
      }
      const rowArr = cols.map(function (c, i) {
        if ((c === 'updated_at' || (c === 'created_at' && foundRow === -1)) && !data[c]) return stamp;
        if (data[c] === undefined && foundRow !== -1) return vals[foundRow - 1][i];
        const v = data[c];
        return typeof v === 'object' && v !== null ? JSON.stringify(v) : (v !== undefined ? v : '');
      });
      if (foundRow !== -1) {
        sh.getRange(foundRow, 1, 1, cols.length).setValues([rowArr]);
      } else {
        sh.appendRow(rowArr);
      }
      const drive = body.sync_drive === false ? null : saveSnapshotToDrive_(ss);
      return jsonOut_({ ok: true, action: 'upsert', table: table, updated: foundRow !== -1, drive: drive, timestamp: stamp });
    }

    if (action === 'delete') {
      if (String(body.admin_key || '') !== ADMIN_KEY) {
        return jsonOut_({ ok: false, error: 'Unauthorized admin_key' });
      }
      const keyCol = String(body.key_col || cols[0]);
      const keyVal = String(body.key_val || '');
      const keyIdx = cols.indexOf(keyCol);
      if (keyIdx === -1 || !keyVal) return jsonOut_({ ok: false, error: 'Invalid delete key' });
      const vals = sh.getDataRange().getValues();
      for (let r = vals.length - 1; r >= 1; r--) {
        if (String(vals[r][keyIdx]) === keyVal) {
          sh.deleteRow(r + 1);
          saveSnapshotToDrive_(ss);
          return jsonOut_({ ok: true, deleted: keyVal });
        }
      }
      return jsonOut_({ ok: false, error: 'Row not found' });
    }

    return jsonOut_({ ok: false, error: 'Unknown POST action: ' + action });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (_) {}
  }
}
