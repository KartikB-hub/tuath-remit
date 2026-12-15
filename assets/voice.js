// Concern route (SIMULATED). Concerns are stored only in this browser (localStorage).
// Times are sped up so a visitor can watch the status change: each step takes about 20 seconds.
(function () {
  const KEY = "tuath_concerns_v1";
  const STEP_MS = 20000;
  const T = () => window.I18N;
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
  const save = (list) => localStorage.setItem(KEY, JSON.stringify(list));

  function dublinHour(d) {
    return parseInt(new Intl.DateTimeFormat("en-GB", { hour: "2-digit", hour12: false, timeZone: "Europe/Dublin" }).format(d), 10) % 24;
  }
  function firstReader(lang, created) {
    const en = window.LANG_EN_NAME[lang];
    if (lang === "en") return "English-speaking Financial Crime agent";
    const night = dublinHour(new Date(created)) < 8;
    if (night && (lang === "tl" || lang === "yo"))
      return `On-call ${en} speaker (proposed rule). Today, without the change, this would wait for day shift at 08:00, because ${lang === "yo" ? "no Yoruba speaker works nights" : "about 1 night in 3 has no Tagalog speaker"} (see data/shifts.csv).`;
    return `${en}-speaking language lead (reads the original words; no machine translation)`;
  }
  function stepIndex(c, now) {
    if (c.manual !== undefined) return c.manual;
    return Math.min(3, Math.floor((now - c.created) / STEP_MS));
  }
  function fmt(ms) { return new Date(ms).toLocaleString("en-IE", { timeZone: "Europe/Dublin", dateStyle: "medium", timeStyle: "short" }); }

  function newRef() {
    const a = new Uint32Array(1); crypto.getRandomValues(a);
    return "TRC-" + String(a[0] % 1000000).padStart(6, "0");
  }

  function renderSteps(c, el) {
    const L = T()[c.lang]; const E = T().en; const now = Date.now(); const k = stepIndex(c, now);
    let html = `<div class="small">${E.yourRef} / ${L.yourRef}</div><div class="refbox">${c.ref}</div><ol class="steps">`;
    for (let i = 0; i < 4; i++) {
      const cls = i <= k ? "done" : i === k + 1 ? "now" : "";
      const when = i <= k ? (i === 0 ? fmt(c.created) : "simulated: " + fmt(c.created + i * STEP_MS)) : "not yet";
      const extra = i === 1 ? `<span class="when">Who reads it: ${firstReader(c.lang, c.created)}</span>` :
                    i === 2 ? `<span class="when">Financial Crime sees the original message and the language lead's English note.</span>` : "";
      html += `<li class="${cls}"><b>${L.steps[i]}</b>${c.lang !== "en" ? ` <span class="small">(${E.steps[i]})</span>` : ""}
               <span class="when">${when}</span>${extra}</li>`;
    }
    el.innerHTML = html + "</ol>";
  }

  window.ConcernRoute = {
    mount(root, startLang) {
      let lang = startLang || "en";
      root.innerHTML = `
        <div class="langs" role="group" aria-label="Language">${Object.keys(T()).map(k =>
          `<button type="button" data-l="${k}" aria-pressed="${k === lang}">${T()[k].name}</button>`).join("")}</div>
        <form id="cform" autocomplete="off">
          <h3 id="c_title"></h3><p id="c_intro"></p>
          <label for="c_type" id="c_type_l"></label><select id="c_type"></select>
          <label for="c_ref" id="c_ref_l"></label><input type="text" id="c_ref" maxlength="20" placeholder="TR-001234">
          <label for="c_msg" id="c_msg_l"></label><textarea id="c_msg" maxlength="1000" required></textarea>
          <p class="small" id="c_note"></p>
          <button type="submit" id="c_send"></button>
        </form>
        <div id="c_status" aria-live="polite"></div>
        <h3 id="c_check_h"></h3>
        <div style="display:flex;gap:8px;flex-wrap:wrap"><input type="text" id="c_lookup" style="max-width:220px" placeholder="TRC-000000">
          <button type="button" class="ghost" id="c_lookup_b" style="margin:0"></button></div>
        <div id="c_lookup_out"></div>`;
      const $ = (id) => root.querySelector("#" + id);
      function paint() {
        const L = T()[lang];
        $("c_title").textContent = L.title; $("c_intro").textContent = L.intro; $("c_type_l").textContent = L.type;
        $("c_ref_l").textContent = L.ref; $("c_msg_l").textContent = L.msg; $("c_note").textContent = L.note;
        $("c_send").textContent = L.send; $("c_check_h").textContent = L.check; $("c_lookup_b").textContent = L.checkBtn;
        $("c_type").innerHTML = L.types.map((t, i) => `<option value="${i}">${t}</option>`).join("");
        root.querySelectorAll(".langs button").forEach(b => b.setAttribute("aria-pressed", b.dataset.l === lang));
        root.querySelector("#cform").setAttribute("lang", lang === "tl" ? "fil" : lang);
      }
      root.querySelectorAll(".langs button").forEach(b => b.addEventListener("click", () => { lang = b.dataset.l; paint(); }));
      paint();
      let current = null;
      $("cform").addEventListener("submit", (e) => {
        e.preventDefault();
        const text = $("c_msg").value.trim(); if (!text) return;
        const c = { ref: newRef(), lang, type: +$("c_type").value, report: $("c_ref").value.trim().slice(0, 20),
                    text: text.slice(0, 1000), created: Date.now(), note: "" };
        const list = load(); list.push(c); save(list);
        current = c.ref; $("c_msg").value = ""; $("c_ref").value = "";
        tick(); window.dispatchEvent(new Event("concerns-changed"));
      });
      $("c_lookup_b").addEventListener("click", () => {
        const r = $("c_lookup").value.trim().toUpperCase(); const c = load().find(x => x.ref === r);
        if (!c) { $("c_lookup_out").textContent = T()[lang].notFound; return; }
        renderSteps(c, $("c_lookup_out"));
      });
      function tick() { if (!current) return; const c = load().find(x => x.ref === current); if (c) renderSteps(c, $("c_status")); }
      setInterval(tick, 2000);
      window.addEventListener("concerns-changed", tick);
    },

    mountStaff(root) {
      function draw() {
        const list = load(); const now = Date.now(); const E = T().en;
        if (!list.length) { root.innerHTML = `<p class="small">No concerns yet in this browser. Send one in the customer view first.</p>`; return; }
        root.innerHTML = `<div style="overflow-x:auto"><table><thead><tr><th>Reference</th><th>Language</th><th>About</th>
          <th>Original words (not machine translated)</th><th>First reader</th><th>Status</th><th></th></tr></thead><tbody>${
          list.slice().reverse().map(c => {
            const k = stepIndex(c, now);
            return `<tr><td>${c.ref}</td><td>${window.LANG_EN_NAME[c.lang]}</td><td>${E.types[c.type]}${c.report ? `<br><span class="small">report ${esc(c.report)}</span>` : ""}</td>
              <td lang="${c.lang === "tl" ? "fil" : c.lang}">${esc(c.text)}</td><td class="small">${firstReader(c.lang, c.created)}</td>
              <td>${E.steps[k]}</td><td>${k < 3 ? `<button type="button" class="ghost" data-r="${c.ref}" style="margin:0">Move to next step</button>` : ""}</td></tr>`;
          }).join("")}</tbody></table></div>
          <button type="button" class="ghost" id="clearc">Delete all simulated concerns in this browser</button>`;
        root.querySelectorAll("button[data-r]").forEach(b => b.addEventListener("click", () => {
          const list = load(); const c = list.find(x => x.ref === b.dataset.r);
          c.manual = Math.min(3, stepIndex(c, Date.now()) + 1); save(list); draw(); window.dispatchEvent(new Event("concerns-changed"));
        }));
        root.querySelector("#clearc").addEventListener("click", () => { save([]); draw(); window.dispatchEvent(new Event("concerns-changed")); });
      }
      function esc(s) { return String(s).replace(/[&<>"']/g, ch => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch])); }
      draw(); setInterval(draw, 4000); window.addEventListener("concerns-changed", draw);
    }
  };
})();
