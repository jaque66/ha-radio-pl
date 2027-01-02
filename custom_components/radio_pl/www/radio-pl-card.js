/* Radio Aurora - karta Lovelace (integracja radio_pl).
 * Wybór stacji RMF ON i Eurozet, wybór jednego lub wielu odtwarzaczy HA naraz,
 * co gra (tytuł z RMF ON / ICY), sterowanie (pauza, stop, głośność, wyciszenie).
 */
const RPL_VER = '1.9.0';
const SUPPORT_PLAY_MEDIA = 512;
// jezyk karty: opcja language w konfiguracji, jezyk Aurora One, jezyk uzytkownika HA; polski domyslnie
const EN = {"Razem": "Together", "Którym urządzeniem sterujesz": "Device to control", "wybrane: ": "selected: ", "nic nie gra": "nothing playing", "Wybierz stację dla tego urządzenia": "Choose a station for this device", "Wycisz": "Mute", "Ciszej": "Volume down", "Głośniej": "Volume up", "Szukaj stacji…": "Search stations…", "Wczytuję stacje…": "Loading stations…", "Nie udało się wczytać stacji. Sprawdź, czy integracja „Radio Aurora” jest dodana.": "Could not load the stations. Check that the “Radio Aurora” integration is added.", "Najpierw wybierz urządzenia, na których ma grać radio.": "First choose the devices to play the radio on.", "Lista stacji jest pusta.": "The station list is empty.", "Nie udało się zmienić stacji.": "Could not change the station.", "Radio wyłączy się za ": "Radio will turn off in ", "Minutnik wyłączony": "Timer off", "To urządzenie": "This device", "Urządzenia": "Devices", "Wybierz urządzenia": "Choose devices", "To urządzenie (ta przeglądarka)": "This device (this browser)", "✓ wybrane · ": "✓ selected · ", "gra": "playing", "pauza": "paused", "bezczynny": "idle", "wyłączony": "off", "włączony": "on", "czuwanie": "standby", "buforowanie": "buffering", "Brak dostępnych odtwarzaczy obsługujących odtwarzanie adresów.": "No available players that can play stream addresses.", "Wszystkie stacje": "All stations", "Ulubione": "Favourites", "Wszystkie kategorie": "All categories", "Grupa": "Group", "Kategoria": "Category", "Ulubiona": "Favourite", "Pokaż więcej": "Show more", "Dotknij serca przy stacji, aby dodać ją do ulubionych.": "Tap the heart next to a station to add it to favourites.", "Brak stacji dla tego wyszukiwania.": "No stations match this search.", "Nic nie gra": "Nothing is playing", "Wybierz stację z listy": "Choose a station from the list", "Wybierz urządzenia i stację": "Choose devices and a station", "Wiadomości lub reklamy": "News or adverts", " · wyłączy się za ": " · turns off in ", "Wyłącz radio za:": "Turn the radio off in:", "Anuluj minutnik": "Cancel timer", "Przełączam…": "Switching…", "Pauza": "Paused", "Na żywo": "Live", " urządzenia naraz": " devices at once", "Wyłącz po czasie": "Sleep timer", "Poprzednia stacja": "Previous station", "Następna stacja": "Next station", "Pauza / wznów": "Pause / resume", "Zatrzymaj": "Stop"};
// nazwy grup i kategorii (klucze i zapamietany wybor zostaja po polsku)
const EN_CAT = {"Grupa ZET": "ZET Group", "Eska i VOX": "Eska and VOX", "Złote Przeboje i TOK FM": "Złote Przeboje and TOK FM", "Polskie Radio": "Polish Radio", "Internetowe": "Internet radio", "Disco i dance": "Disco and dance", "Lokalne": "Local", "Świat": "World", "Główne": "Main", "Polska muzyka": "Polish music", "Dekady": "Decades", "Impreza": "Party", "Odprężenie": "Relax", "Muzyka klasyczna": "Classical music", "Muzyka świata": "World music", "Listy przebojów": "Charts", "Okazja": "Occasions", "RMF MAXX w miastach": "RMF MAXX in cities", "Pozostałe": "Other", "Popularne": "Popular", "Polecane": "Recommended", "W pracy": "At work", "Ogólnopolskie": "Nationwide", "Tematyczne": "Themed", "Regionalne": "Regional", "Informacje i publicystyka": "News and talk", "Jazz i spokojne": "Jazz and chill", "Taneczne": "Dance", "TOK FM i KISS FM": "TOK FM and KISS FM", "Śląsk i Zagłębie": "Silesia", "Disco i italo": "Disco and italo", "Eska w miastach": "Eska in cities", "Informacyjne": "News", "Inne": "Other", "Inne miasta": "Other cities", "Jazz i klasyka": "Jazz and classical", "Klubowe i elektroniczne": "Club and electronic", "Muzyka różna": "Mixed music", "Radio Plus i Planeta": "Radio Plus and Planeta", "Studenckie": "Student"};
let LNG = 'pl';
const t_ = (s) => (LNG === 'en' && EN[s] !== undefined ? EN[s] : s), tc = (s) => (LNG === 'en' && EN_CAT[s] !== undefined ? EN_CAT[s] : s);
const langOf = (c, h) => { const l = String((c && c.language) || document.documentElement.getAttribute('data-ao-lang') || (h && ((h.locale && h.locale.language) || h.language)) || 'pl').toLowerCase(); return l.startsWith('pl') ? 'pl' : 'en'; };
const LS = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* ignore */ } },
};
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
// klucz porównawczy adresu strumienia: ostatni element ścieżki (serwery CDN zmieniają host przy przekierowaniu)
// klucz strumienia: ostatni czlon adresu, a gdy jest ogolny (stream, live, ;.mp3...) caly adres z serwerem
const urlKey = (u) => { try { const x = new URL(u), p = x.pathname.split('/').filter(Boolean), k = (p[p.length - 1] || '').toLowerCase(); return /^(;.*|stream|live|mp3|aac|mp3_128|(radio|live|listen|stream)\.(mp3|aac)|.*\.m3u8)?$/.test(k) ? (x.host + x.pathname).toLowerCase() : k; } catch (e) { return ''; } };
const initials = (n) => { const w = String(n).replace(/RMF|ZET|Radio/gi, (m) => m).split(/\s+/).filter(Boolean); return (w[0] === 'Radio' && w[1] ? w[1] : w[0] || '').slice(0, 3).toUpperCase(); };

const CSS = `
:host { display: block; } [hidden] { display: none !important; }
ha-card { padding: 14px 14px 16px; overflow: visible; }
.hd { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.hd h2 { margin: 0; font-size: 18px; font-weight: 700; flex: 1; color: var(--primary-text-color); }
button { font: inherit; color: inherit; cursor: pointer; }
.pill { border: 1px solid var(--divider-color); background: transparent; border-radius: 99px; padding: 6px 12px; font-size: 13px; font-weight: 600; color: var(--primary-text-color); white-space: nowrap; }
.pill.act { background: var(--primary-color); border-color: var(--primary-color); color: var(--text-primary-color, #fff); }
.dv { display: flex; align-items: center; gap: 8px; padding: 7px 8px; border-radius: 10px; border: 1px solid transparent; background: transparent; text-align: left; color: var(--primary-text-color); min-width: 0; }
.dv.on { border-color: var(--primary-color); background: color-mix(in srgb, var(--primary-color) 14%, transparent); }
.dv ha-icon { --mdc-icon-size: 20px; flex: none; color: var(--secondary-text-color); } .dv.on ha-icon { color: var(--primary-color); }
.dv > span { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 13px; }
.dv small { font-size: 10.5px; color: var(--secondary-text-color); }
.dv.off { opacity: .55; } .dv.off small { color: #ff9a5c; font-weight: 600; }
.slp { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; padding: 8px 4px 2px; } .slp span { font-size: 12px; opacity: .7; margin-right: 2px; } .slp button { border: 1px solid var(--divider-color); border-radius: 999px; background: transparent; color: var(--primary-text-color); font-size: 12.5px; padding: 5px 11px; cursor: pointer; } .slp button.x { border-color: var(--error-color, #e5576f); color: var(--error-color, #e5576f); } .npg { display: block; } .ib.on { outline: 2px solid var(--primary-text-color); outline-offset: 2px; }
.npw { display: flex; flex-direction: column; gap: 8px; margin-bottom: 12px; } .npw .np { margin-bottom: 0; }
.np { display: flex; flex-wrap: wrap; align-items: center; gap: 14px; padding: 12px; border-radius: 16px; background: var(--secondary-background-color); margin-bottom: 12px; }
.cv { width: 64px; height: 64px; border-radius: 14px; flex: none; background: var(--divider-color) center/cover no-repeat; display: grid; place-items: center; font-weight: 800; color: #fff; font-size: 18px; overflow: hidden; }
.ti { flex: 1; min-width: 0; } .ti b { display: block; font-size: 15px; color: var(--primary-text-color); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ti span { display: block; font-size: 13px; color: var(--secondary-text-color); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; margin-top: 2px; }
.ti small { display: block; font-size: 11px; color: var(--secondary-text-color); margin-top: 3px; opacity: .85; }
.ct { display: flex; flex: 1 0 100%; align-items: center; justify-content: center; gap: 8px; } .ib.pp { width: 54px; height: 54px; } .ib { width: 44px; height: 44px; border-radius: 50%; border: 0; background: var(--primary-color); color: var(--text-primary-color, #fff); display: grid; place-items: center; }
.ib.s { background: transparent; color: var(--primary-text-color); border: 1px solid var(--divider-color); } .ib ha-icon { --mdc-icon-size: 24px; } .ib[disabled] { opacity: .4; cursor: default; }
.vol { display: flex; align-items: center; gap: 10px; margin: 0 4px 12px; } .vol ha-icon { --mdc-icon-size: 22px; color: var(--secondary-text-color); cursor: pointer; } .vol input { flex: 1; accent-color: var(--primary-color); } .un { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 10px; } .un button { flex: 1 1 120px; min-width: 0; max-width: 100%; display: flex; flex-direction: column; align-items: flex-start; gap: 1px; padding: 7px 12px; border: 1px solid var(--divider-color); border-radius: 14px; background: transparent; color: var(--primary-text-color); text-align: left; } .un button.on { border-color: var(--primary-color); background: color-mix(in srgb, var(--primary-color) 16%, transparent); box-shadow: inset 0 0 0 1px var(--primary-color); } .un b, .un small { max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; } .un b { font-size: 13px; font-weight: 600; } .un small { font-size: 11px; color: var(--secondary-text-color); }
.vst { display: flex; align-items: center; gap: 8px; margin: 0 4px 12px; } .vol[hidden], .vst[hidden] { display: none; } .vst button { flex: 1 1 0; min-width: 0; height: 42px; padding: 0; border: 0; border-radius: 14px; background: rgba(127,127,127,.16); color: var(--primary-text-color); display: grid; place-items: center; cursor: pointer; touch-action: manipulation; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; } .vst button[data-v="mute"] { flex: 0 0 48px; } .vst button:active { background: color-mix(in srgb, var(--primary-color) 35%, transparent); } .vst ha-icon { --mdc-icon-size: 22px; pointer-events: none; }
.vol span { width: 36px; text-align: right; font-size: 12px; color: var(--secondary-text-color); }
.srch { display: flex; margin-bottom: 8px; } .srch input { flex: 1; border: 1px solid var(--divider-color); background: var(--card-background-color); color: var(--primary-text-color); border-radius: 12px; padding: 9px 12px; font: inherit; outline: none; } .srch input:focus { border-color: var(--primary-color); }
/* listy rozwijane (grupa, kategoria, urzadzenia) */
.sels { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-bottom: 10px; } .sels.one { grid-template-columns: minmax(0, 1fr); }
.rs { margin-bottom: 14px; } .dd { position: relative; min-width: 0; } .dd.open { z-index: 20; }
.ddb { width: 100%; box-sizing: border-box; display: flex; align-items: center; gap: 10px; min-height: 50px; padding: 6px 12px; border-radius: 16px; border: 1px solid var(--divider-color); background: var(--secondary-background-color); color: var(--primary-text-color); text-align: left; }
.ddb ha-icon { --mdc-icon-size: 20px; flex: none; color: var(--secondary-text-color); } .ddb .ch { transition: transform .16s ease-out; } .dd.open .ddb { border-color: var(--primary-color); } .dd.open .ch { transform: rotate(180deg); }
.ddb > span { flex: 1; min-width: 0; } .ddb small { display: block; font-size: 11px; color: var(--secondary-text-color); } .ddb b { display: block; font-size: 14.5px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.ddm { position: absolute; left: 0; right: 0; top: calc(100% + 6px); max-height: 360px; overflow-y: auto; overscroll-behavior: contain; display: flex; flex-direction: column; gap: 2px; padding: 6px; border-radius: 18px; border: 1px solid var(--divider-color); background: var(--rpl-menu-bg, var(--ha-card-background, var(--card-background-color, #1c2433))); color: var(--primary-text-color); box-shadow: 0 16px 44px rgba(0, 0, 0, .35); animation: ddm .16s ease-out; }
.dd.up .ddm { top: auto; bottom: calc(100% + 6px); } @keyframes ddm { from { opacity: 0; transform: translateY(-4px); } } @media (prefers-reduced-motion: reduce) { .ddm { animation: none; } .ddb .ch { transition: none; } }
.oi { flex: none; display: flex; align-items: center; gap: 10px; min-height: 42px; padding: 6px 12px; border: 0; border-radius: 12px; background: none; color: inherit; text-align: left; font-size: 14.5px; } .oi b { flex: 1; min-width: 0; font-weight: 500; } .oi small { font-size: 12px; color: var(--secondary-text-color); } .oi ha-icon { --mdc-icon-size: 18px; flex: none; color: var(--primary-color); }
.oi.on { background: color-mix(in srgb, var(--primary-color) 14%, transparent); } .oi.on b { font-weight: 700; } .oi:hover { background: color-mix(in srgb, currentColor 8%, transparent); } .ddm .dv { flex: none; } .ddb:focus-visible, .oi:focus-visible, .dv:focus-visible { outline: 2px solid var(--primary-color); outline-offset: -2px; }
.sec { display: flex; align-items: baseline; gap: 8px; margin: 10px 2px 2px; font-size: 14px; font-weight: 700; color: var(--primary-text-color); } .sec small { font-size: 12px; font-weight: 500; color: var(--secondary-text-color); } .sec:first-child { margin-top: 0; }
.grid { display: flex; flex-direction: column; gap: 6px; }
.tl { position: relative; display: flex; align-items: center; gap: 12px; padding: 7px 8px; border-radius: 14px; cursor: pointer; border: 1px solid var(--divider-color); background: transparent; color: var(--primary-text-color); min-width: 0; }
.tl.on { border-color: var(--primary-color); background: color-mix(in srgb, var(--primary-color) 14%, transparent); box-shadow: 0 0 0 1px var(--primary-color) inset; }
.tl .lg { width: 46px; height: 46px; flex: none; border-radius: 11px; background: #888 center/cover no-repeat; display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 13px; overflow: hidden; }
.tl .nm { flex: 1; min-width: 0; } .tl .nm b { display: block; font-size: 15px; font-weight: 600; line-height: 1.25; overflow-wrap: anywhere; } .tl .nm small { display: block; margin-top: 2px; font-size: 12px; color: var(--secondary-text-color); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tl .fv { flex: none; width: 40px; height: 40px; border: 0; background: transparent; color: var(--secondary-text-color); display: grid; place-items: center; border-radius: 50%; } .tl .fv.on { color: #e5576f; } .tl .fv ha-icon { --mdc-icon-size: 21px; }
.eq { flex: none; display: flex; gap: 2px; align-items: flex-end; height: 12px; } .eq i { width: 3px; background: var(--primary-color); border-radius: 1px; animation: eq 1s ease-in-out infinite; } .eq i:nth-child(2) { animation-delay: .25s; } .eq i:nth-child(3) { animation-delay: .5s; }
@keyframes eq { 0%, 100% { height: 3px; } 50% { height: 12px; } } @media (prefers-reduced-motion: reduce) { .eq i { animation: none; height: 8px; } }
.more { display: block; margin: 10px auto 0; } .empty { padding: 18px; text-align: center; color: var(--secondary-text-color); font-size: 13px; grid-column: 1 / -1; }
.msg { margin: 0 0 8px; padding: 8px 12px; border-radius: 10px; background: color-mix(in srgb, var(--warning-color, #e0a420) 22%, transparent); font-size: 13px; color: var(--primary-text-color); }
/* szeroka karta (tablet, komputer): stacje po lewej, odtwarzacz po prawej; waska (telefon): odtwarzacz nad stacjami */
:host { container-type: inline-size; } .hd h2:empty { min-height: 1px; }
@container (min-width: 760px) {
  ha-card { overflow: visible; padding: 16px; } .wr { display: grid; grid-template-columns: minmax(0, 1fr) clamp(300px, 34%, 420px); gap: 18px; align-items: start; }
  .lf { grid-column: 1; grid-row: 1; min-width: 0; } .rt { grid-column: 2; grid-row: 1; min-width: 0; align-self: stretch; } .rs { position: sticky; top: 0; z-index: 2; margin-bottom: 0; }
  .vol { margin: 0 4px 12px; } .slp { justify-content: center; }
  .npg:only-child .np, .npw > .np:only-child { flex-direction: column; text-align: center; padding: 22px 18px; gap: 16px; } .npg:only-child .cv, .npw > .np:only-child .cv { width: min(220px, 70%); height: auto; aspect-ratio: 1; border-radius: 22px; font-size: 44px; }
  .npw > .np:only-child .cv { width: 120px; } .npw > .np:only-child .cv ha-icon { --mdc-icon-size: 56px; } .npg:only-child .ti, .npw > .np:only-child .ti { flex: none; width: 100%; } .npg:only-child .ti b, .npw > .np:only-child .ti b { font-size: 20px; } .npg:only-child .ti span, .npw > .np:only-child .ti span { font-size: 15px; white-space: normal; } .npg:only-child .ti small, .npw > .np:only-child .ti small { font-size: 12.5px; }
  .npg:only-child .ct { flex: none; width: 100%; } .npg:only-child .ib.pp { width: 60px; height: 60px; }
}
/* atrybut fill (stala wysokosc nadana z zewnatrz): przewija sie tylko lista stacji, odtwarzacz zawsze widoczny w calosci */
:host([fill]) { height: 100%; container-type: size; }
@container (min-width: 760px) {
  :host([fill]) ha-card { height: 100%; box-sizing: border-box; } :host([fill]) .wr { height: 100%; grid-template-rows: minmax(0, 1fr); align-items: stretch; }
  :host([fill]) .lf { display: flex; flex-direction: column; min-height: 0; } :host([fill]) .srch, :host([fill]) .sels { flex: none; } :host([fill]) .grid { flex: 1; min-height: 0; overflow-y: auto; overscroll-behavior: contain; border-radius: 14px; } :host([fill]) .grid > * { flex: none; }
  :host([fill]) .rt { min-height: 0; } :host([fill]) .rs { position: relative; top: auto; height: 100%; display: flex; flex-direction: column; } :host([fill]) .rs > * { flex: none; } :host([fill]) .npw { flex: 0 1 auto; min-height: 0; overflow-y: auto; border-radius: 16px; margin-bottom: 10px; }
  :host([fill]) .vol { margin-bottom: 8px; } :host([fill]) .npg:only-child .np, :host([fill]) .npw > .np:only-child { padding: 14px 16px; gap: 10px; }
  :host([fill]) .npg:only-child .cv { width: clamp(72px, calc(100cqh - 318px), 220px); } :host([fill]) .npw > .np:only-child .cv { width: clamp(72px, calc(100cqh - 300px), 120px); } :host([fill]) .npg:only-child .ib.pp { width: 54px; height: 54px; }
  :host([fill]) .mu .npg:only-child .cv { width: clamp(64px, calc(100cqh - 430px), 200px); } :host([fill]) .mu .npw > .np:only-child .cv { width: clamp(64px, calc(100cqh - 410px), 110px); }
}
`;

class RadioPlCard extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({mode: 'open'});
    this._tab = LS.get('radio_pl_tab', 'all'); this._cat = LS.get('radio_pl_cat', ''); this._q = ''; this._lim = 60; this._open = '';
    this._fav = new Set(LS.get('radio_pl_fav', [])); this._sel = null; this._np = {}; this._npAt = 0;
  }
  setConfig(c) { this._cfg = Object.assign({title: 'Radio'}, c || {}); if (!this._built) this._build(); }
  getCardSize() { return 8; }
  static get rplFill() { return true; }   // dashboard moze sprawdzic, czy karta zna atrybut fill
  static getStubConfig() { return {title: 'Radio'}; }
  connectedCallback() {
    this._timer = setInterval(() => this._tick(), 20000);
    this._outF = (e) => { if (this._open && (e.type === 'keydown' ? e.key === 'Escape' : !e.composedPath().some((x) => x.classList && x.classList.contains('dd') && x.classList.contains('open')))) this._dd(''); };
    window.addEventListener('pointerdown', this._outF, true); window.addEventListener('keydown', this._outF, true);
  }
  disconnectedCallback() { clearInterval(this._timer); window.removeEventListener('pointerdown', this._outF, true); window.removeEventListener('keydown', this._outF, true); if (this._open) this._dd(''); }

  set hass(h) {
    this._hass = h; const lg = langOf(this._cfg, h), ch = lg !== this._lng; if (ch) { this._lng = lg; LNG = lg; }
    if (!this._built) return;
    if (ch) this._relabel();
    if (!this._loaded) this._load();
    this._refreshState();
  }

  _build() {
    this._built = true; this._slpIv = setInterval(() => { if (this.isConnected && this._hass && this._stations && this._ctl) this._renderNp(); }, 30000);   // odswiezanie czasu do wylaczenia
    const dd = (k) => `<div class="dd" id="dd-${k}"><button class="ddb" data-dd="${k}" aria-haspopup="listbox" aria-expanded="false"></button><div class="ddm" hidden></div></div>`;
    this.shadowRoot.innerHTML = `<style>${CSS}</style><ha-card>
      <div class="wr"><div class="rt"><div class="rs"><div class="hd"><h2></h2></div>
      <div class="msg" id="msg" hidden></div>
      <div class="un" id="un" role="group" aria-label="${t_('Którym urządzeniem sterujesz')}" hidden></div>
      <div class="npw" id="np"></div>
      <div class="vol" id="vol"><ha-icon id="mute" icon="mdi:volume-high"></ha-icon><input id="vr" type="range" min="0" max="100" step="1"><span id="vv"></span></div>
      <div class="vst" id="vst" hidden><button data-v="mute" aria-label="${t_('Wycisz')}"><ha-icon icon="mdi:volume-mute"></ha-icon></button><button data-v="down" aria-label="${t_('Ciszej')}"><ha-icon icon="mdi:volume-minus"></ha-icon></button><button data-v="up" aria-label="${t_('Głośniej')}"><ha-icon icon="mdi:volume-plus"></ha-icon></button></div>
      ${dd('dev')}</div></div>
      <div class="lf">      <div class="srch"><input id="q" type="search" placeholder="${t_('Szukaj stacji…')}" autocomplete="off"></div>
      <div class="sels" id="sels">${dd('net')}${dd('cat')}</div>
      <div class="grid" id="grid"><div class="empty">${t_('Wczytuję stacje…')}</div></div></div></div>
    </ha-card>`;
    const $ = (id) => this.shadowRoot.getElementById(id);
    this.shadowRoot.querySelector('h2').textContent = this._cfg.title; this.shadowRoot.querySelector('.hd').hidden = !this._cfg.title;
    this.shadowRoot.querySelectorAll('.dd').forEach((b) => { b.onclick = (e) => this._ddClick(e); });
    $('q').oninput = (e) => { this._q = e.target.value.trim().toLowerCase(); this._lim = 60; this._renderGrid(); };
    $('vr').oninput = (e) => { const val = +e.target.value; this._volAt = Date.now(); $('vv').textContent = val + '%'; clearTimeout(this._vt); this._vt = setTimeout(() => this._setVol(val / 100), 150); };   // wartosc czytana od razu: po zakonczeniu zdarzenia e.target wskazuje host karty (NaN -> blad "expected float")
    $('mute').onclick = () => this._call('media_player', 'volume_mute', {entity_id: this._volSplit().sl, is_volume_muted: !this._muted()});
    this._vstBind($('vst'));
    $('grid').onclick = (e) => this._gridClick(e);
    $('np').onclick = (e) => this._npClick(e);
    $('un').onclick = (e) => { const b = e.target.closest('[data-un]'); if (!b) return; this._foc = b.dataset.un; this._slpMenu = null; this._volAt = 0; this._npAtS = {}; this._refreshState(true); };
  }

  // napisy narysowane przed poznaniem jezyka uzytkownika
  _relabel() {
    this.shadowRoot.getElementById('q').placeholder = t_('Szukaj stacji…');
    if (this._stations) { this._renderTabs(); this._renderGrid(); this._renderDevs(); this._renderUn(); this._renderNp(); } else { const e = this.shadowRoot.querySelector('#grid .empty'); if (e) e.textContent = t_('Wczytuję stacje…'); }
  }

  async _load() {
    this._loaded = true;
    try {
      const r = await this._hass.callWS({type: 'radio_pl/stations'});
      this._stations = r.stations; this._groups = r.groups; this._byKey = {};
      r.stations.forEach((s) => { [s.mp3, s.aac, s.hls].forEach((u) => { const k = u && urlKey(u); if (k) this._byKey[k] = s; }); });
      this._defTargets = r.targets || [];
      const saved = LS.get('radio_pl_sel', null);
      this._sel = Array.isArray(saved) ? saved : this._defTargets.slice();
      if (!['all', 'fav'].includes(this._tab) && !this._nets().includes(this._tab)) this._tab = 'all';
      if (this._cat && !this._cats(this._tab).includes(this._cat)) this._cat = '';
      this._renderTabs(); this._renderGrid(); this._renderDevs(); this._refreshState(true);
    } catch (e) {
      this._loaded = false;
      this.shadowRoot.getElementById('grid').innerHTML = `<div class="empty">${t_('Nie udało się wczytać stacji. Sprawdź, czy integracja „Radio Aurora” jest dodana.')}</div>`;
    }
  }

  // ------------------------------------------------------------------ dane
  _players() {
    const st = this._hass.states, only = this._cfg.players, me = this._selfEnt();
    const L = Object.keys(st).filter((e) => e !== me && e.startsWith('media_player.') && (only ? only.includes(e) : ((st[e].attributes.supported_features || 0) & SUPPORT_PLAY_MEDIA)))
      .sort((a, b) => (st[a].attributes.friendly_name || a).localeCompare(st[b].attributes.friendly_name || b, 'pl'));
    return me ? [me].concat(L) : L;
  }
  // odtwarzacz Browser Mod tej przegladarki: dziala niezaleznie od adresu (lokalnie i z zewnatrz maja rozne identyfikatory, wiec zawsze bierzemy biezacy)
  _selfEnt() { const bm = window.browser_mod, id = bm && bm.browserID, e = id ? 'media_player.' + String(id).toLowerCase().replace(/[^a-z0-9_]/g, '_') : ''; return e && this._hass && this._hass.states[e] ? e : ''; }
  _targets() { const vis = new Set(this._players()); return (this._sel || []).filter((e) => this._hass.states[e] && vis.has(e)); }   // tylko urzadzenia z listy tej karty (zapamietany wybor moze zawierac odtwarzacze spoza niej)
  _muted() { const t = this._volSplit().sl[0]; return !!(t && this._hass.states[t].attributes.is_volume_muted); }
  // odtwarzacze, na ktorych integracja uruchomila stacje (czujnik radio_pl_now_playing): dziala tez dla urzadzen, ktore podmieniaja adres strumienia (np. ESPHome)
  _sensorPlayers() { const s = this._hass.states['sensor.radio_pl_now_playing']; return (s && s.attributes && s.attributes.players) || {}; }
  _stationOf(eid) {
    const a = (this._hass.states[eid] || {}).attributes || {}; if (!this._byKey) return null;
    if (a.media_content_id) { const k = urlKey(a.media_content_id); if (this._byKey[k]) return this._byKey[k]; }
    const sp = this._sensorPlayers()[eid]; return sp ? (this._stations || []).find((x) => x.id === sp.station) || null : null;
  }
  // wszystkie odtwarzacze grajace stacje radiowa (wybrane w karcie lub uruchomione gdzie indziej)
  _playing(all) {
    const f = all ? '' : this._foc1(); if (f) return this._playing(true).filter((e) => this._cn(e) === f);
    const st = this._hass.states, ids = new Set([...this._targets(), ...Object.keys(this._sensorPlayers())]); const out = [];
    const sp = this._sensorPlayers();
    // odtwarzacze, które nie zgłaszają stanu „playing” (Android TV, Companion App), uznajemy za grające, dopóki są włączone, a sensor mówi, że mają stację
    ids.forEach((e) => { const s = st[e]; if (s && (['playing', 'paused', 'buffering'].includes(s.state) || (sp[e] && sp[e].confirmed === false && !['off', 'unavailable', 'unknown', 'standby'].includes(s.state))) && this._stationOf(e)) out.push(e); }); return out;
  }
  // ---- kilka urządzeń, na każdym inna stacja: karta steruje jednym wybranym urządzeniem albo wszystkimi wybranymi („Razem”)
  // odbiornik TV ma dwie encje (Cast i przeglądarkę) - czujnik podaje, która z nich zgłasza grającą stację
  _cn(e) { const a = ((this._hass.states['sensor.radio_pl_now_playing'] || {}).attributes || {}).alias || {}; return a[e] && this._hass.states[a[e]] ? a[e] : e; }
  _units() { const m = new Map(); this._targets().forEach((e) => { const id = this._cn(e); if (!m.has(id)) m.set(id, {id, t: e, sel: true}); }); this._playing(true).forEach((e) => { const id = this._cn(e); if (!m.has(id)) m.set(id, {id, t: e, sel: false}); }); return [...m.values()]; }
  _foc1() {   // sterowane urządzenie; '' = razem
    const U = this._units(); if (U.length < 2) return ''; if (this._foc && U.some((u) => u.id === this._foc)) return this._foc; const S = U.filter((u) => u.sel);
    if (S.length > 1) return ''; const P = this._playing(true).map((e) => this._cn(e)); return S.length && P.includes(S[0].id) ? S[0].id : P[0] || U[0].id; }
  _playT() { const f = this._foc1(); return f ? [this._units().find((u) => u.id === f).t] : this._targets(); }
  _renderUn() {
    const box = this.shadowRoot.getElementById('un'), U = this._units(), on = U.length > 1; box.hidden = !on; this.shadowRoot.querySelector('ha-card').classList.toggle('mu', on); if (!on) { box.innerHTML = ''; return; }
    const f = this._foc1(), me = this._cn(this._selfEnt()), n = U.filter((u) => u.sel).length, nm = (u) => (u.id === me ? t_('To urządzenie') : this._hass.states[u.t].attributes.friendly_name || u.t);
    const h = (n > 1 ? `<button data-un="*" class="${f ? '' : 'on'}" aria-pressed="${!f}"><b>${t_('Razem')}</b><small>${t_('wybrane: ')}${n}</small></button>` : '') + U.map((u) => { const s = this._playing(true).includes(u.id) ? this._stationOf(u.id) : null; return `<button data-un="${esc(u.id)}" class="${f === u.id ? 'on' : ''}" aria-pressed="${f === u.id}"><b>${esc(nm(u))}</b><small>${esc(s ? s.name : t_('nic nie gra'))}</small></button>`; }).join(''); if (box._h !== h) { box._h = h; box.innerHTML = h; }
  }
  // pierwszy grajacy odtwarzacz radiowy
  // grajace odtwarzacze pogrupowane wg stacji: osobny blok „teraz gra” dla kazdej stacji
  _npGroups() {
    const m = new Map();
    this._playing().forEach((e) => { const st = this._stationOf(e); if (!st) return; if (!m.has(st.id)) m.set(st.id, {st, eids: [], state: this._hass.states[e].state}); const g = m.get(st.id); g.eids.push(e); if (this._hass.states[e].state === 'playing') g.state = 'playing'; });
    return [...m.values()];
  }
  _active() { const l = this._playing(); if (!l.length) return null; const e = l[0]; return {eid: e, st: this._stationOf(e), state: this._hass.states[e].state}; }
  // urzadzenia, na ktorych dzialaja przyciski: te, na ktorych gra radio; gdy nic nie gra - wybrane w karcie
  _ctl() { const f = this._foc1(); if (f) return [f]; const p = this._playing(), S = new Set(this._targets().map((e) => this._cn(e))), s = p.filter((e) => S.has(this._cn(e))); return s.length ? s : p.length && !S.size ? p : this._targets(); }
  _call(d, s, data) { return this._hass.callService(d, s, data); }
  _toast(t) { const m = this.shadowRoot.getElementById('msg'); m.textContent = t; m.hidden = false; clearTimeout(this._mt); this._mt = setTimeout(() => { m.hidden = true; }, 4000); }
  // głośność krokami (Android TV Remote): encja, która umie tylko ciszej / głośniej, albo Cast bez regulacji (dekoder przez HDMI) z encją Remote o tej samej nazwie
  _stepEnt(e) {
    const st = this._hass.states, a = st[e].attributes, f = +a.supported_features || 0, off = (x) => ['off', 'unavailable', 'unknown'].includes(st[x].state);
    if ((f & 4) && a.volume_level != null) return ''; if ((f & 1024) && !(f & 4)) return off(e) ? '' : e;
    const R = this._hass.entities || {}, n = String(a.friendly_name || '').trim().toLowerCase(); if (!n) return '';
    return Object.keys(R).find((x) => x !== e && R[x].platform === 'androidtv_remote' && x.startsWith('media_player.') && st[x] && !off(x) && ((+st[x].attributes.supported_features || 0) & 1024) && String(st[x].attributes.friendly_name || '').trim().toLowerCase() === n) || '';
  }
  _volSplit() { const sl = [], sp = []; this._ctl().forEach((e) => { const t = this._stepEnt(e); if (t) { if (!sp.includes(t)) sp.push(t); } else sl.push(e); }); return {sl, sp}; }
  _volStep(k) { const t = this._volSplit().sp; if (!t.length) return; if (k === 'mute') this._call('media_player', 'volume_mute', {entity_id: t, is_volume_muted: this._hass.states[t[0]].attributes.is_volume_muted !== true}); else this._call('media_player', k === 'up' ? 'volume_up' : 'volume_down', {entity_id: t}); }
  _vstBind(w) {   // dotknięcie = jeden krok, przytrzymanie powtarza (najwyżej 8 s)
    let tm = 0, iv = 0, rep = false; const stop = () => { clearTimeout(tm); clearInterval(iv); tm = iv = 0; }, hit = (e) => e.target.closest('[data-v]');
    w.addEventListener('pointerdown', (e) => { stop(); rep = false; const b = hit(e); if (!b || b.dataset.v === 'mute') return; const k = b.dataset.v, t0 = Date.now(); tm = setTimeout(() => { rep = true; this._volStep(k); iv = setInterval(() => { if (!this.isConnected || document.hidden || Date.now() - t0 > 8000) stop(); else this._volStep(k); }, 250); }, 450); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach((x) => w.addEventListener(x, stop)); w.addEventListener('contextmenu', (e) => e.preventDefault());
    w.addEventListener('click', (e) => { const b = hit(e); stop(); if (!b) return; if (rep) { rep = false; return; } this._volStep(b.dataset.v); });
  }
  _setVol(v) { const t = this._volSplit().sl; if (t.length) this._call('media_player', 'volume_set', {entity_id: t, volume_level: v}); }

  // ------------------------------------------------------------------ akcje
  _gridClick(e) {
    const fv = e.target.closest('[data-fav]');
    if (fv) { const id = fv.dataset.fav; if (this._fav.has(id)) this._fav.delete(id); else this._fav.add(id); LS.set('radio_pl_fav', [...this._fav]); this._renderTabs(); this._renderGrid(); return; }
    if (e.target.closest('#more')) { this._lim += 60; this._renderGrid(); return; }
    const tl = e.target.closest('[data-st]'); if (!tl) return;
    const t = this._playT();
    if (!t.length) { this._dd('dev'); this._toast(t_('Najpierw wybierz urządzenia, na których ma grać radio.')); return; }
    this._step = null; clearTimeout(this._stepT);
    this._call('radio_pl', 'play', {station: tl.dataset.st, entity_id: t});
    this._npAtS = {}; setTimeout(() => this._tick(), 2500);
  }
  // poprzednia / nastepna stacja z listy po lewej (wybrana grupa, kategoria, szukanie). Kilka szybkich dotkniec przeskakuje kilka stacji i uruchamia dopiero ostatnia
  _skip(g, d) {
    const l = this._list(); if (!l.length) { this._toast(t_('Lista stacji jest pusta.')); return; }
    const p = this._stepOf(g), i = l.findIndex((s) => s.id === (p || g.st).id), nx = l[i < 0 ? (d > 0 ? 0 : l.length - 1) : (i + d + l.length) % l.length];
    if (l.length === 1 && i === 0) return;
    const w = this._step = {from: g.st.id, st: nx, eids: g.eids.slice(), t: Date.now()}; this._renderNp(); clearTimeout(this._stepT);
    this._stepT = setTimeout(() => {
      this._npAtS = {}; setTimeout(() => this._tick(), 2500); setTimeout(() => { if (this._step === w) { this._step = null; this._renderNp(); } }, 9000);
      if (nx.id === g.st.id) { this._step = null; this._renderNp(); return; }
      Promise.resolve(this._call('radio_pl', 'play', {station: nx.id, entity_id: w.eids})).catch(() => { if (this._step === w) { this._step = null; this._renderNp(); } this._toast(t_('Nie udało się zmienić stacji.')); });
    }, 700);
  }
  // stacja wybrana strzalka, zanim urzadzenie potwierdzi zmiane
  _stepOf(g) { const w = this._step; return w && w.from === g.st.id && w.eids.some((e) => g.eids.includes(e)) && Date.now() - w.t < 10000 ? w.st : null; }
  _npClick(e) {
    const sb = e.target.closest('[data-sl]'); if (sb) { const bk = sb.closest('[data-sid]'), gg = bk ? this._npGroups().find((x) => x.st.id === bk.dataset.sid) : null; if (gg) { this._call('radio_pl', 'sleep', {minutes: +sb.dataset.sl, entity_id: gg.eids}); this._slpMenu = null; this._toast(+sb.dataset.sl ? t_('Radio wyłączy się za ') + sb.dataset.sl + ' min' : t_('Minutnik wyłączony')); setTimeout(() => this._renderNp(), 300); } return; }
    const b = e.target.closest('[data-act]'); if (!b) return; const blk = b.closest('[data-sid]'), g = blk ? this._npGroups().find((x) => x.st.id === blk.dataset.sid) : null; if (!g) return;
    if (b.dataset.act === 'sleep') { this._slpMenu = this._slpMenu === g.st.id ? null : g.st.id; this._renderNp(); return; }
    if (b.dataset.act === 'prev' || b.dataset.act === 'next') { this._skip(g, b.dataset.act === 'next' ? 1 : -1); return; }
    if (b.dataset.act === 'stop') { this._step = null; clearTimeout(this._stepT); }
    if (b.dataset.act === 'pp') this._call('media_player', 'media_play_pause', {entity_id: g.eids});
    if (b.dataset.act === 'stop') this._call('radio_pl', 'stop', {entity_id: g.eids});
  }
  _toggleDev(eid) {
    const s = new Set(this._targets()); if (s.has(eid)) s.delete(eid); else s.add(eid);   // przy zmianie wyboru odrzucamy niewidoczne odtwarzacze
    this._sel = [...s]; this._foc = s.has(eid) && s.size === 1 ? this._cn(eid) : ''; LS.set('radio_pl_sel', this._sel); this._renderDevs(); this._refreshState(true);
    this._hass.callWS({type: 'radio_pl/set_targets', targets: this._sel}).catch(() => {});   // domyślne dla wszystkich ekranów (tylko administrator)
  }

  // ------------------------------------------------------------------ widok
  // otwiera jedna liste (net, cat, dev) albo zamyka wszystkie
  _dd(k) {
    this._open = k; const R = this.shadowRoot, card = R.querySelector('ha-card'); card.style.minHeight = '';
    R.querySelectorAll('.dd').forEach((d) => { const on = d.id === 'dd-' + k; d.classList.toggle('open', on); d.classList.remove('up'); d.querySelector('.ddm').hidden = !on; d.querySelector('.ddb').setAttribute('aria-expanded', on); });
    if (!k) return; if (k === 'dev') this._renderDevs(); else this._renderTabs();
    const d = R.getElementById('dd-' + k), m = d.querySelector('.ddm'), z = (d.getBoundingClientRect().width / d.offsetWidth) || 1, b = d.getBoundingClientRect(), cr = card.getBoundingClientRect(), fl = this.hasAttribute('fill'), dn = Math.min((window.innerHeight - b.bottom) / z - 90, fl ? (cr.bottom - b.bottom) / z - 20 : 1e4), up = Math.min(b.top / z - 90, (b.top - cr.top) / z - 14);   // z = skala interfejsu, 90 px zapasu na dok i naglowek
    const top = k === 'dev' && dn < Math.min(m.scrollHeight, 260) && up > dn; d.classList.toggle('up', top); m.style.maxHeight = Math.max(top ? 120 : 180, Math.min(420, top ? up : dn)) + 'px';
    const over = (m.getBoundingClientRect().bottom - card.getBoundingClientRect().bottom) / z + 14; if (!top && over > 0 && !this.hasAttribute('fill')) card.style.minHeight = card.offsetHeight + over + 'px';   // krotka lista stacji: karta rosnie, zeby menu nie zostalo przyciete
    const on = m.querySelector('.oi.on'); if (on) m.scrollTop = Math.max(0, on.offsetTop - 80);
  }
  _ddClick(e) {
    const b = e.target.closest('[data-dd]'); if (b) { this._dd(this._open === b.dataset.dd ? '' : b.dataset.dd); return; }
    const v = e.target.closest('[data-dev]'); if (v) { this._toggleDev(v.dataset.dev); return; }
    const o = e.target.closest('[data-v]'); if (!o) return;
    if (this._open === 'net') { this._tab = o.dataset.v; this._cat = ''; LS.set('radio_pl_tab', this._tab); } else this._cat = o.dataset.v;
    LS.set('radio_pl_cat', this._cat); this._lim = 60; this._dd(''); this._renderTabs(); this._renderGrid();
  }
  _ddBtn(k, icon, label, val) { this.shadowRoot.querySelector(`#dd-${k} .ddb`).innerHTML = `<ha-icon icon="${icon}"></ha-icon><span><small>${esc(label)}</small><b>${esc(val)}</b></span><ha-icon class="ch" icon="mdi:chevron-down"></ha-icon>`; }
  _renderDevs() {
    const box = this.shadowRoot.querySelector('#dd-dev .ddm'); if (!this._hass) return;
    const st = this._hass.states, sel = new Set(this._targets());
    const me0 = this._selfEnt(), nms = [...sel].map((e) => e === me0 ? t_('To urządzenie') : (st[e].attributes.friendly_name || e));
    this._ddBtn('dev', 'mdi:speaker-multiple', t_('Urządzenia') + (nms.length > 1 ? ` · ${nms.length}` : ''), nms.length ? nms.join(', ') : t_('Wybierz urządzenia'));
    if (this._open !== 'dev') return; const sct = box.scrollTop;
    const ps = this._players().sort((a, b) => (b === this._selfEnt()) - (a === this._selfEnt()) || (st[a].state === 'unavailable') - (st[b].state === 'unavailable'));   // niedostepne urzadzenia zostaja na liscie (na koncu) z opisem offline
    const me = this._selfEnt(), nm = (e) => e === me ? t_('To urządzenie (ta przeglądarka)') : (st[e].attributes.friendly_name || e), cnt = {}; ps.forEach((e) => { cnt[nm(e)] = (cnt[nm(e)] || 0) + 1; });
    box.innerHTML = (ps.length ? ps.map((e) => { const s = st[e], on = sel.has(e), dis = s.state === 'unavailable'; const icon = e === me ? 'mdi:cellphone-sound' : (s.attributes.icon) || (s.attributes.device_class === 'tv' ? 'mdi:television' : s.attributes.device_class === 'speaker' ? 'mdi:speaker' : 'mdi:cast-audio');
      return `<button class="dv${on ? ' on' : ''}${dis ? ' off' : ''}" data-dev="${esc(e)}"><ha-icon icon="${esc(icon)}"></ha-icon><span>${esc(nm(e))}<br><small>${on ? t_('✓ wybrane · ') : ''}${esc(t_(({playing: 'gra', paused: 'pauza', idle: 'bezczynny', off: 'wyłączony', on: 'włączony', unavailable: '⚠ offline', standby: 'czuwanie', buffering: 'buforowanie'})[s.state] || s.state))}${cnt[nm(e)] > 1 ? ' · ' + esc(e.replace('media_player.', '')) : ''}</small></span></button>`; }).join('')
      : `<div class="empty">${t_('Brak dostępnych odtwarzaczy obsługujących odtwarzanie adresów.')}</div>`);
    box.scrollTop = sct;
  }
  _renderTabs() {
    if (!this._groups) return; const S = this._stations || [], R = this.shadowRoot, cs = this._cats(this._tab), one = cs.length < 2;
    const nets = [['all', t_('Wszystkie stacje'), S.length], ['fav', t_('Ulubione'), S.filter((s) => this._fav.has(s.id)).length]].concat(this._nets().map((n) => [n, tc(n), S.filter((s) => this._net(s) === n).length]));
    const cats = [['', t_('Wszystkie kategorie'), S.filter((s) => this._net(s) === this._tab).length]].concat(cs.map((c) => [c, tc(c), S.filter((s) => this._net(s) === this._tab && s.groups.includes(c)).length]));
    const menu = (k, L, cur) => { R.querySelector(`#dd-${k} .ddm`).innerHTML = L.map(([v, n, c]) => `<button class="oi${v === cur ? ' on' : ''}" data-v="${esc(v)}"><b>${esc(n)}</b><small>${c}</small>${v === cur ? '<ha-icon icon="mdi:check"></ha-icon>' : ''}</button>`).join(''); };
    menu('net', nets, this._tab); menu('cat', cats, this._cat); R.getElementById('dd-cat').hidden = one; R.getElementById('sels').classList.toggle('one', one);
    this._ddBtn('net', this._tab === 'fav' ? 'mdi:heart' : 'mdi:radio-tower', t_('Grupa'), (nets.find((x) => x[0] === this._tab) || nets[0])[1]); this._ddBtn('cat', 'mdi:music-box-multiple-outline', t_('Kategoria'), this._cat ? tc(this._cat) : t_('Wszystkie kategorie'));
  }
  // grupa nadawcow (RMF, Grupa ZET...) i jej kategorie
  _net(s) { return s.net || s.provider; }
  _nets() { return [...new Set((this._groups || []).map((g) => g.provider))]; }
  _cats(net) { return (this._groups || []).filter((g) => g.provider === net).map((g) => g.name); }
  // naglowek nad stacja: w calej grupie kategoria (kazda stacja raz, pod pierwsza pasujaca), na liscie wszystkich grupa
  _sec(s) { if (this._tab === 'fav' || this._cat) return ''; return this._tab === 'all' ? this._net(s) : (this._cats(this._tab).find((c) => s.groups.includes(c)) || 'Pozostałe'); }
  _list() {
    let l = this._stations || [];
    if (this._tab === 'fav') l = l.filter((s) => this._fav.has(s.id)); else if (this._tab !== 'all') l = l.filter((s) => this._net(s) === this._tab && (!this._cat || s.groups.includes(this._cat)));
    if (this._q) l = l.filter((s) => s.name.toLowerCase().includes(this._q) || s.groups.concat(this._net(s)).some((g) => g.toLowerCase().includes(this._q) || tc(g).toLowerCase().includes(this._q)));
    if (this._tab !== 'fav' && !this._cat) { const o = this._tab === 'all' ? this._nets() : this._cats(this._tab), ix = (s) => { const i = o.indexOf(this._sec(s)); return i < 0 ? 999 : i; }; l = l.map((s, i) => [ix(s), i, s]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map((x) => x[2]); }
    return l;
  }
  _logo(s) { return s.logo ? `background-image:url('${esc(s.logo)}')` : `background:${esc(s.color || '#666')}`; }
  _renderGrid() {
    const g = this.shadowRoot.getElementById('grid'); if (!this._stations) return; const l = this._list(), act = new Map(this._npGroups().map((x) => [x.st.id, x.state])), shown = l.slice(0, this._lim), cnt = {}; let sec = ''; l.forEach((s) => { const k = this._sec(s); cnt[k] = (cnt[k] || 0) + 1; });
    g.innerHTML = shown.length ? shown.map((s) => { const on = act.has(s.id), fv = this._fav.has(s.id), gr = (this._tab === 'all' || this._tab === 'fav' ? [this._net(s)] : []).concat(s.groups || []).slice(0, 3).map(tc).join(' · '), k = this._sec(s), h = k && k !== sec ? `<div class="sec">${esc(tc(k))}<small>${cnt[k]}</small></div>` : ''; sec = k; return `${h}<div class="tl${on ? ' on' : ''}" data-st="${esc(s.id)}" role="button" tabindex="0"><div class="lg" style="${this._logo(s)}">${s.logo ? '' : esc(initials(s.name))}</div><div class="nm"><b>${esc(s.name)}</b>${gr ? `<small>${esc(gr)}</small>` : ''}</div>${on && act.get(s.id) === 'playing' ? '<div class="eq"><i></i><i></i><i></i></div>' : ''}<button class="fv${fv ? ' on' : ''}" data-fav="${esc(s.id)}" aria-label="${t_('Ulubiona')}"><ha-icon icon="${fv ? 'mdi:heart' : 'mdi:heart-outline'}"></ha-icon></button></div>`; }).join('')
      + (l.length > shown.length ? `<button class="pill more" id="more" style="grid-column:1/-1">${t_('Pokaż więcej')} (${l.length - shown.length})</button>` : '') : `<div class="empty">${this._tab === 'fav' ? t_('Dotknij serca przy stacji, aby dodać ją do ulubionych.') : t_('Brak stacji dla tego wyszukiwania.')}</div>`;
  }
  _refreshState(force) {
    if (!this._hass || !this._stations) return;
    const act = this._active(), key = JSON.stringify([this._foc1(), this._units(), this._playing(true).map((e) => (this._stationOf(e) || {}).id), this._npGroups().map((g) => [g.st.id, g.state, g.eids]), ((this._hass.states['sensor.radio_pl_now_playing'] || {attributes: {}}).attributes.sleep) || {}, this._ctl().map((e) => this._hass.states[e].state + (this._hass.states[e].attributes.volume_level ?? '') + this._stepEnt(e))]);
    if (key !== this._lastKey || force) { this._lastKey = key; this._renderUn(); this._renderNp(act); this._renderGrid(); this._renderVol(); this._renderDevs(); this._tick(); }
  }
  _renderVol() {
    const sv = this._volSplit(), t = sv.sl, vr = this.shadowRoot.getElementById('vr'), vv = this.shadowRoot.getElementById('vv'), mu = this.shadowRoot.getElementById('mute');
    const lv = t.map((e) => this._hass.states[e].attributes.volume_level).filter((x) => typeof x === 'number'); const v = lv.length ? Math.round(lv.reduce((a, b) => a + b, 0) / lv.length * 100) : 0;
    if (this.shadowRoot.activeElement !== vr && Date.now() - (this._volAt || 0) > 3000) { vr.value = v; vv.textContent = v + '%'; }   // po ruchu suwaka urzadzenie (np. ESPHome) potrzebuje chwili na potwierdzenie - nie cofamy suwaka vr.disabled = !t.length;
    const vw = this.shadowRoot.getElementById('vol'); if (vw) vw.hidden = (t.length > 0 || sv.sp.length > 0) && !lv.length; const vs = this.shadowRoot.getElementById('vst'); if (vs) vs.hidden = !sv.sp.length;   // urządzenia bez głośności (dekoder przez HDMI-CEC) - bez suwaka
    mu.setAttribute('icon', this._muted() ? 'mdi:volume-off' : v < 35 ? 'mdi:volume-low' : 'mdi:volume-high');
  }
  _renderNp() {
    const np = this.shadowRoot.getElementById('np'), gs = this._npGroups();
    if (!gs.length) { const names = this._ctl().map((e) => this._hass.states[e].attributes.friendly_name || e); np.innerHTML = `<div class="np"><div class="cv" style="background:var(--divider-color)"><ha-icon icon="mdi:radio"></ha-icon></div><div class="ti"><b>${t_('Nic nie gra')}</b><span>${this._foc1() ? t_('Wybierz stację dla tego urządzenia') : names.length ? t_('Wybierz stację z listy') : t_('Wybierz urządzenia i stację')}</span><small>${esc(names.join(', '))}</small></div></div>`; return; }
    const slAll = ((this._hass.states['sensor.radio_pl_now_playing'] || {attributes: {}}).attributes.sleep) || {};
    np.innerHTML = gs.map((g) => {
      const nx = this._stepOf(g), sv = nx || g.st, info = nx ? {} : this._np[g.st.id] || {}, cover = info.cover || sv.logo, track = info.title ? (info.artist ? info.artist + ' – ' + info.title : info.title) : (info.gap ? t_('Wiadomości lub reklamy') : '');
      const names = g.eids.map((e) => this._hass.states[e].attributes.friendly_name || e), n = g.eids.length;
      const ends = g.eids.map((e) => Date.parse(slAll[e])).filter((x) => x > 0), left = ends.length ? Math.max(1, Math.ceil((Math.min(...ends) - Date.now()) / 60000)) : 0;
      const lt = left ? t_(' · wyłączy się za ') + (left >= 60 ? Math.floor(left / 60) + (LNG === 'en' ? ' h ' : ' g ') + (left % 60 ? left % 60 + ' min' : '') : left + ' min') : '';
      const menu = this._slpMenu === g.st.id ? `<div class="slp"><span>${t_('Wyłącz radio za:')}</span>${[15, 30, 45, 60, 90, 120].map((m) => `<button data-sl="${m}">${m < 60 ? m + ' min' : m / 60 + (LNG === 'en' ? ' h' : ' g')}</button>`).join('')}${left ? `<button data-sl="0" class="x">${t_('Anuluj minutnik')}</button>` : ''}</div>` : '';
      return `<div class="npg" data-sid="${esc(g.st.id)}"><div class="np"><div class="cv" style="${cover ? `background-image:url('${esc(cover)}')` : `background:${esc(sv.color)}`}">${cover ? '' : esc(initials(sv.name))}</div>
      <div class="ti"><b>${esc(sv.name)}</b><span>${esc(nx ? t_('Przełączam…') : track || (g.state === 'paused' ? t_('Pauza') : t_('Na żywo')))}</span><small>${esc(names.join(', '))}${n > 1 ? ' · ' + n + t_(' urządzenia naraz') : ''}${esc(lt)}</small></div>
      <div class="ct"><button class="ib s${left ? ' on' : ''}" data-act="sleep" aria-label="${t_('Wyłącz po czasie')}" title="${t_('Wyłącz po czasie')}"><ha-icon icon="mdi:power-sleep"></ha-icon></button><button class="ib s" data-act="prev" aria-label="${t_('Poprzednia stacja')}" title="${t_('Poprzednia stacja')}"><ha-icon icon="mdi:skip-previous"></ha-icon></button><button class="ib pp" data-act="pp" aria-label="${t_('Pauza / wznów')}"><ha-icon icon="${(g.state === 'playing' || g.state === 'on') ? 'mdi:pause' : 'mdi:play'}"></ha-icon></button><button class="ib s" data-act="next" aria-label="${t_('Następna stacja')}" title="${t_('Następna stacja')}"><ha-icon icon="mdi:skip-next"></ha-icon></button><button class="ib s" data-act="stop" aria-label="${t_('Zatrzymaj')}"><ha-icon icon="mdi:stop"></ha-icon></button></div></div>${menu}</div>`;
    }).join('');
  }
  async _tick() {
    if (!this._hass || !this._stations) return; const gs = this._npGroups(); if (!gs.length) return; this._npAtS = this._npAtS || {}; let ch = false;
    for (const g of gs) {
      if (Date.now() - (this._npAtS[g.st.id] || 0) < 15000) continue; this._npAtS[g.st.id] = Date.now();
      try { const r = await this._hass.callWS({type: 'radio_pl/now_playing', station: g.st.id}); const old = JSON.stringify(this._np[g.st.id]); this._np[g.st.id] = r; if (old !== JSON.stringify(r)) ch = true; } catch (e) { /* ignore */ }
    }
    if (ch) this._renderNp();
  }
}
if (!customElements.get('radio-pl-card')) customElements.define('radio-pl-card', RadioPlCard);
window.customCards = window.customCards || [];
if (!window.customCards.some((c) => c.type === 'radio-pl-card')) window.customCards.push({type: 'radio-pl-card', name: 'Radio Aurora', description: 'Polskie stacje radiowe na dowolnych odtwarzaczach / Polish radio stations on any media player', preview: false});

console.info(`%c RADIO-PL-CARD %c ${RPL_VER} `, 'background:#e4002b;color:#fff;border-radius:3px 0 0 3px', 'background:#333;color:#fff;border-radius:0 3px 3px 0');
