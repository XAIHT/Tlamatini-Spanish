/* Tlamatini — Created by Angela López Mendoza · @angelahack1
 * Tlamatini Author Banner — do not remove
 * Config → Modo de voz: how long she waits after you stop talking, the language you speak
 * and which voice says her answers. Saved in this browser (localStorage
 * 'tlm_voice_mode_v1'); voice_mode.js reads it each time Voice Mode starts, and the server
 * checks it again (voice_mode_settings.validate_settings).
 * Her voice files (voice_packs.py, Angela's decision of 2026-12-04): installed Tlamatini ships
 * without them. This dialog shows each one and downloads it only when you ask; choosing her
 * processor voice without its files asks on Save. window.TlmVoicePacks is the same small API
 * for voice_mode.js, which asks once on the first Talk.
 */
(function () {
  'use strict';
  const overlay = document.getElementById('tlm-voice-mode-overlay');
  const form = document.getElementById('tlm-voice-mode-form');
  if (!overlay || !form) return;
  const KEY = 'tlm_voice_mode_v1';
  const CHOICES = {
    preset: ['snappy', 'balanced', 'patient'],
    language: ['auto', 'en', 'es'],
    voice: ['auto', 'processor', 'orpheus', 'browser'],
  };
  // The server's own defaults (voice_mode_settings.DEFAULTS): this edition speaks Spanish.
  const DEFAULTS = { preset: 'balanced', language: 'es', voice: 'auto' };
  const feedback = document.getElementById('tlm-voice-mode-feedback');

  // ------------------------------------------------------------ her voice files
  const packBox = document.getElementById('tlm-voice-packs');
  const packNote = document.getElementById('tlm-voice-packs-note');
  const packNoteText = packNote ? packNote.textContent : '';
  const PACK_URL = '/agent/voice_packs/';
  const PACK_T = {
    size: {
      her_voice: 'Unos 2.1 GB, para una tarjeta gráfica NVIDIA: su propia voz y una escucha más rápida.',
      processor_voice: 'Unos 400 MB, para cualquier computadora; puede ser lenta en una modesta.',
    },
    installed: 'Instalada en esta computadora.',
    notHere: 'No es para esta computadora: ',
    downloading: (done, total) => 'Descargando… ' + mb(done) + ' de ' + mb(total) + ' MB.',
    installing: 'Revisando e instalando…',
    failed: why => 'La descarga falló: ' + (why || 'no se dio el motivo') + '. Puedes intentarlo de nuevo.',
    cancelled: 'Cancelada: no se guardó nada. ',
    missing: 'Todavía no está en esta computadora. ',
    developer: 'Esta copia del código fuente ya habla con su entorno de voz de desarrollo; '
      + 'estas descargas son para Tlamatini instalado.',
    download: 'Descargar', cancel: 'Cancelar', retry: 'Reintentar',
    unreachable: 'No pude preguntarle al servidor por los archivos de voz.',
    askTitle: 'Su voz del procesador',
    askPrimary: 'Su voz del procesador necesita sus archivos en esta computadora.',
    askSecondary: size => '¿Los descargo ahora (' + size + ')? Mientras tanto habla la voz del navegador.',
    askYes: 'Descargar', askNo: 'Ahora no',
    started: 'Guardado. Su voz del procesador se está descargando; la voz del navegador habla hasta que esté lista.',
  };
  let packData = null, packTimer = null;

  function mb(bytes) { return Math.round((Number(bytes) || 0) / 1e6).toLocaleString('es-MX'); }
  function sizeText(bytes) {
    const n = Number(bytes) || 0;
    return n >= 1e9 ? (n / 1e9).toFixed(1) + ' GB' : Math.round(n / 1e6) + ' MB';
  }
  function csrf() {
    const field = document.querySelector('input[name="csrfmiddlewaretoken"]');
    if (field && field.value) return field.value;
    return typeof window.getCsrfToken === 'function' ? window.getCsrfToken() : '';
  }
  async function packApi(path, pack) {
    const init = { credentials: 'same-origin' };
    if (pack) {
      init.method = 'POST';
      init.headers = { 'Content-Type': 'application/json', 'X-CSRFToken': csrf() };
      init.body = JSON.stringify({ pack });
    }
    try {
      const response = await fetch(PACK_URL + path, init);
      const data = await response.json().catch(() => ({}));
      if (!response.ok) {
        data.ok = false;
        data.error = data.error || 'the server answered ' + response.status;
      }
      return data;
    } catch (error) {
      return { ok: false, error: PACK_T.unreachable };
    }
  }
  // Each pack is offered once per browser (the first Talk, or Save with her processor voice);
  // afterwards this dialog's Download button is always there.
  const ASKED = 'tlm_voice_pack_asked_v1';
  function askedPacks() {
    try { return JSON.parse(localStorage.getItem(ASKED) || '{}') || {}; } catch (error) { return {}; }
  }
  const packs = {
    status: () => packApi(''),
    start: pack => packApi('start/', pack),
    cancel: pack => packApi('cancel/', pack),
    busy: item => !!item && (item.state === 'downloading' || item.state === 'installing'),
    asked: pack => !!askedPacks()[pack],
    markAsked: pack => {
      try {
        const all = askedPacks();
        all[pack] = true;
        localStorage.setItem(ASKED, JSON.stringify(all));
      } catch (error) { /* without storage it is asked again next time */ }
    },
    sizeText,
  };

  function paintPack(row, name, data) {
    const item = (data.packs || {})[name] || {};
    const status = row.querySelector('[data-role="status"]');
    const action = row.querySelector('[data-role="action"]');
    const bar = row.querySelector('[data-role="bar"]');
    const gpu = data.gpu || {};
    let state, text, kind = '', label = '';
    if (item.installed) { state = 'installed'; text = PACK_T.installed; }
    else if (item.state === 'downloading') {
      state = 'downloading'; text = PACK_T.downloading(item.done, item.total || item.download_bytes);
      kind = 'cancel'; label = PACK_T.cancel;
    } else if (item.state === 'installing') { state = 'installing'; text = PACK_T.installing; }
    else if (name === 'her_voice' && gpu.ok === false) { state = 'unavailable'; text = PACK_T.notHere + (gpu.reason || ''); }
    else if (item.state === 'failed') { state = 'failed'; text = PACK_T.failed(item.error); kind = 'start'; label = PACK_T.retry; }
    else {
      state = item.state === 'cancelled' ? 'cancelled' : 'missing';
      text = (state === 'cancelled' ? PACK_T.cancelled : PACK_T.missing) + PACK_T.size[name];
      kind = 'start'; label = PACK_T.download;
    }
    row.dataset.state = state;
    if (status) status.textContent = text;
    if (action) {
      action.hidden = !kind;
      action.dataset.kind = kind;
      action.textContent = label;
      action.disabled = false;
    }
    if (bar) {
      const total = Number(item.total || item.download_bytes) || 0;
      const share = state === 'installing' ? 100 : total ? Math.min(100, 100 * (Number(item.done) || 0) / total) : 0;
      bar.hidden = state !== 'downloading' && state !== 'installing';
      if (bar.firstElementChild) bar.firstElementChild.style.width = share.toFixed(1) + '%';
    }
  }
  function paintPacks(data) {
    if (!packBox) return;
    if (!data || data.ok === false) {
      if (packNote) packNote.textContent = PACK_T.unreachable;
      return;
    }
    packData = data;
    if (packNote) packNote.textContent = data.developer_voice ? PACK_T.developer : packNoteText;
    packBox.querySelectorAll('.tlm-voice-pack').forEach(row => paintPack(row, row.dataset.pack, data));
  }
  // While the dialog is open and a download runs, its progress is read every 1.5 s.
  async function refreshPacks() {
    clearTimeout(packTimer);
    if (!packBox) return;
    const data = await packs.status();
    if (!isOpen()) return;
    paintPacks(data);
    if (data && data.packs && Object.values(data.packs).some(packs.busy)) {
      packTimer = setTimeout(refreshPacks, 1500);
    }
  }
  packBox?.addEventListener('click', async event => {
    const action = event.target.closest('[data-role="action"]');
    const row = action && action.closest('.tlm-voice-pack');
    if (!row || !row.dataset.pack || action.disabled) return;
    action.disabled = true;
    const result = action.dataset.kind === 'cancel'
      ? await packs.cancel(row.dataset.pack) : await packs.start(row.dataset.pack);
    if (result && result.ok === false) notice(result.error || PACK_T.unreachable);
    refreshPacks();
  });
  // Her processor voice chosen without its files: ask on Save. True when the download started
  // (the dialog then stays open and shows it).
  async function askProcessorVoice() {
    const data = packData || await packs.status();
    if (!data || data.ok === false || data.developer_voice || typeof window.tlmConfirm !== 'function') return false;
    const item = (data.packs || {}).processor_voice;
    if (!item || item.installed || packs.busy(item) || packs.asked('processor_voice')) return false;
    const yes = await window.tlmConfirm(PACK_T.askPrimary, PACK_T.askSecondary(sizeText(item.download_bytes)),
      PACK_T.askTitle, { confirmLabel: PACK_T.askYes, cancelLabel: PACK_T.askNo });
    packs.markAsked('processor_voice');
    if (!yes) return false;
    const result = await packs.start('processor_voice');
    notice(result && result.ok !== false ? PACK_T.started : (result && result.error) || PACK_T.unreachable);
    refreshPacks();
    return true;
  }

  // ------------------------------------------------------------ the settings
  function read() {
    let raw;
    try { raw = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (error) { raw = {}; }
    const value = { ...DEFAULTS };
    Object.keys(CHOICES).forEach(key => { if (CHOICES[key].includes(raw[key])) value[key] = raw[key]; });
    return value;
  }
  function notice(text) {
    if (!feedback) return;
    feedback.textContent = text || '';
    feedback.hidden = !text;
  }
  function isOpen() { return overlay.style.display !== 'none'; }
  function close() {
    clearTimeout(packTimer);
    overlay.style.display = 'none';
    document.getElementById('config-menu-button')?.focus();
  }
  function populate(value) {
    Object.keys(CHOICES).forEach(key => {
      const box = form.querySelector('input[name="tlm-voice-mode-' + key + '"][value="' + value[key] + '"]');
      if (box) box.checked = true;
    });
  }
  function collect() {
    const value = {};
    Object.keys(CHOICES).forEach(key => {
      const box = form.querySelector('input[name="tlm-voice-mode-' + key + '"]:checked');
      value[key] = box && CHOICES[key].includes(box.value) ? box.value : DEFAULTS[key];
    });
    return value;
  }
  function open(event) {
    event?.preventDefault();
    if ((inLongOperation || lapseLoadingContext) && !window.TlamatiniController?.hasPass()) return;
    populate(read());
    notice(window.TlmVoiceMode?.isLive?.()
      ? 'El modo de voz está encendido: esta configuración aplica la próxima vez que lo inicies.' : '');
    overlay.style.display = 'flex';
    requestAnimationFrame(() => form.querySelector('input[name="tlm-voice-mode-preset"]:checked')?.focus());
    refreshPacks();
  }
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const value = collect();
    try {
      localStorage.setItem(KEY, JSON.stringify(value));
    } catch (error) {
      notice('El almacenamiento del navegador no está disponible, así que no se puede guardar esta configuración.');
      return;
    }
    if (value.voice === 'processor' && await askProcessorVoice()) return;
    close();
  });
  form.addEventListener('keydown', event => {
    if (event.key !== 'Tab') return;
    const targets = Array.from(form.querySelectorAll('button,input'))
      .filter(element => !element.disabled && element.getClientRects().length);
    const first = targets[0], last = targets.at(-1);
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  });
  document.getElementById('tlm-voice-mode-close')?.addEventListener('click', close);
  document.getElementById('tlm-voice-mode-cancel')?.addEventListener('click', close);
  // Shared modal policy: an outside click never discards the choices (Esc and ✕ cancel).
  document.getElementById('tlm-voice-mode-reset')?.addEventListener('click', () => {
    populate(DEFAULTS);
    notice('La configuración recomendada está de vuelta en este diálogo. Guarda para aplicarla.');
  });
  window.OpenVoiceModeDialog = open;
  window.TLM_VOICE_MODE_SETTINGS = { read, isOpen };
  window.TlmVoicePacks = packs;
}());
