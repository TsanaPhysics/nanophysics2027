/**
 * GitHub Pages <-> Google Sheets + Local JSON Offline Queue Client
 * Course 4014971 Physical Nanotechnology (RBRU) — Dual-Sync Layer
 */
(function (root) {
  'use strict';

  const LS_QUEUE = 'gsheets_db_offline_queue_v1';
  const LS_CACHE = 'gsheets_db_local_cache_v1';
  const LS_URL_OVERRIDE = 'gsheets_db_url_override';

  let config = {
    mode: 'auto',
    gas_webapp_url: '',
    drive_json_filename: 'nanophysics2027_database_snapshot.json',
    dual_sync_on_php: true
  };

  function getUrl() {
    try {
      const ov = root.localStorage && root.localStorage.getItem(LS_URL_OVERRIDE);
      if (ov && ov.trim()) return ov.trim();
    } catch (_) {}
    return String(config.gas_webapp_url || '').trim();
  }

  function setUrl(url) {
    const clean = String(url || '').trim();
    try {
      if (root.localStorage) {
        if (clean) root.localStorage.setItem(LS_URL_OVERRIDE, clean);
        else root.localStorage.removeItem(LS_URL_OVERRIDE);
      }
    } catch (_) {}
    if (clean) flushQueue().catch(() => {});
  }

  function isStaticHost() {
    if (config.mode === 'cloud') return true;
    if (config.mode === 'php') return false;
    const h = (root.location && root.location.hostname) ? root.location.hostname : '';
    const p = (root.location && root.location.protocol) ? root.location.protocol : '';
    return p === 'file:' || h.endsWith('.github.io') || h.endsWith('.pages.dev') || h.endsWith('.netlify.app') || h.endsWith('.vercel.app');
  }

  function loadJson(key, fallback) {
    try {
      const raw = root.localStorage && root.localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (_) {
      return fallback;
    }
  }

  function saveJson(key, val) {
    try {
      if (root.localStorage) root.localStorage.setItem(key, JSON.stringify(val));
    } catch (_) {}
  }

  async function init(configPath) {
    try {
      const res = await fetch((configPath || 'data/cloud-config.json') + '?v=' + Date.now());
      if (res.ok) config = Object.assign({}, config, await res.json());
    } catch (_) {}
    if (getUrl()) flushQueue().catch(() => {});
    return config;
  }

  async function postGas(payload) {
    const url = getUrl();
    if (!url) throw new Error('gas_webapp_url is not configured');
    // IMPORTANT: text/plain avoids CORS preflight on script.google.com
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify(payload)
    });
    return JSON.parse(await res.text());
  }

  async function getGas(params) {
    const url = getUrl();
    if (!url) throw new Error('gas_webapp_url is not configured');
    const sep = url.includes('?') ? '&' : '?';
    const res = await fetch(url + sep + new URLSearchParams(params).toString(), { method: 'GET' });
    return JSON.parse(await res.text());
  }

  async function list(table, filter) {
    const params = { action: 'list', table: table };
    if (filter && typeof filter === 'object') {
      const keys = Object.keys(filter);
      if (keys.length) {
        params.filter_col = keys[0];
        params.filter_val = filter[keys[0]];
      }
    }
    try {
      const data = await getGas(params);
      if (data && data.ok) {
        const cache = loadJson(LS_CACHE, {});
        cache[table] = data.rows || [];
        saveJson(LS_CACHE, cache);
        return data;
      }
    } catch (_) {}
    const cache = loadJson(LS_CACHE, {});
    return { ok: true, offline: true, table: table, rows: cache[table] || [] };
  }

  async function mutate(payload) {
    try {
      const res = await postGas(payload);
      if (res && res.ok) return res;
    } catch (_) {}
    const q = loadJson(LS_QUEUE, []);
    q.push({ payload: payload, queued_at: new Date().toISOString() });
    saveJson(LS_QUEUE, q);
    return { ok: true, queued: true, pending: q.length };
  }

  function insert(table, row, options) {
    return mutate(Object.assign({ action: 'insert', table: table, row: row }, options || {}));
  }

  function upsert(table, keyCol, row, options) {
    return mutate(Object.assign({ action: 'upsert', table: table, key_col: keyCol, row: row }, options || {}));
  }

  function remove(table, keyCol, keyVal, adminKey) {
    return mutate({ action: 'delete', table: table, key_col: keyCol, key_val: keyVal, admin_key: adminKey });
  }

  /**
   * Dual-Sync: หากเปิด dual_sync_on_php และตั้งค่า gas_webapp_url ไว้
   * จะส่งสำเนาขึ้น Google Sheets + Drive JSON โดยอัตโนมัติ (ไม่บล็อกการทำงานหลัก)
   */
  function dualSync(table, row, keyCol) {
    if (!getUrl()) return Promise.resolve({ ok: false, skipped: true });
    if (!isStaticHost() && !config.dual_sync_on_php) return Promise.resolve({ ok: false, skipped: true });
    return keyCol ? upsert(table, keyCol, row) : insert(table, row);
  }

  async function flushQueue() {
    const q = loadJson(LS_QUEUE, []);
    if (!q.length || !getUrl()) return { flushed: 0, remaining: q.length };
    const rest = [];
    let flushed = 0;
    for (const item of q) {
      try {
        const res = await postGas(item.payload);
        if (res && res.ok) flushed++;
        else rest.push(item);
      } catch (_) {
        rest.push(item);
      }
    }
    saveJson(LS_QUEUE, rest);
    return { flushed: flushed, remaining: rest.length };
  }

  async function exportJson(adminKey) {
    let snap = null;
    try {
      const res = await getGas({ action: 'export_json', admin_key: adminKey });
      if (res && res.ok) snap = res.snapshot;
    } catch (_) {}
    if (!snap) snap = { exported_at: new Date().toISOString(), offline: true, tables: loadJson(LS_CACHE, {}) };
    if (typeof document !== 'undefined' && typeof Blob !== 'undefined') {
      const blob = new Blob([JSON.stringify(snap, null, 2)], { type: 'application/json;charset=utf-8' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'nanophysics2027_backup_' + new Date().toISOString().slice(0, 10) + '.json';
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    }
    return snap;
  }

  if (typeof root.addEventListener === 'function') {
    root.addEventListener('online', () => { flushQueue().catch(() => {}); });
  }

  root.GSheetsDB = {
    init,
    getUrl,
    setUrl,
    isStaticHost,
    list,
    insert,
    upsert,
    remove,
    dualSync,
    flushQueue,
    exportJson
  };

  if (typeof root.document !== 'undefined') {
    const cfgPath = root.location && root.location.pathname.includes('/simulations/')
      ? '../../data/cloud-config.json'
      : 'data/cloud-config.json';
    init(cfgPath).catch(() => {});
  }
})(typeof window !== 'undefined' ? window : globalThis);
