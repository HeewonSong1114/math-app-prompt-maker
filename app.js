/* ================================================================
   수학 수업 웹앱 프롬프트 메이커 — 동작 코드
   ----------------------------------------------------------------
   문구나 선택지를 바꾸려면 이 파일이 아니라 config.js 를 고치세요.
   ================================================================ */

/* ── 상태 저장 ─────────────────────────────────────────── */
const STORE_KEY = "mathAppPromptMaker.v1";
const blank = () => ({
  school:"", grade:"", subject:"", units:[], unitCustom:"",
  n1:"", n2:"", forms:[], n3:"", level:"", devices:[], grouping:"", duration:"", n4:"",
  stages:[], n5:"", ai:"", mode:"direct", n6:"",
  appType:"single", storage:"none", gasMode:"later", gameMode:"follow", features:["mobile","feedback"], style:"clean",
  refMode:"none", refWhat:["mood"], refNote:"", n7:"",
  theme:"none", charMode:"none", charNote:"", n8:"", art:"draw", specMode:"inline", specV:2,
  classMode:"none", teacherEntry:"pw", answerInput:"coef",
  prompt:"", edited:false, maxStep:0
});
let S = blank();
let step = 0;
try { const saved = JSON.parse(localStorage.getItem(STORE_KEY)||"null"); if(saved){ S = Object.assign(blank(), saved); if(saved.specV!==2){ S.specMode="inline"; S.specV=2; } } } catch(e){}
function save(){ try{ localStorage.setItem(STORE_KEY, JSON.stringify(S)); }catch(e){} }

/* ── 유틸 ───────────────────────────────────────────────── */
const $ = s => document.querySelector(s);
const $$ = s => document.querySelectorAll(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const find = (arr,v) => arr.find(o=>o.v===v);
const labelsOf = (arr, vs) => vs.map(v => (find(arr,v)||{}).label).filter(Boolean);
const LAST = STEPS.length - 1;
const IDX = Object.fromEntries(STEPS.map((s,i)=>[s.id,i]));

function gradeText(){
  if(!S.school) return "";
  let t = SCHOOL[S.school].label + (S.grade ? " " + S.grade : "");
  if(S.school==="high" && S.subject) t += " · " + S.subject;
  return t;
}
function unitList(){
  const u = [...S.units];
  if(S.unitCustom.trim()) u.push(...S.unitCustom.split(/[,，\n]/).map(x=>x.trim()).filter(Boolean));
  return u;
}
function serverInfo(){
  if(S.appType==="firebase") return {cls:"hard", text:TEXT.server.firebase, guide:"g-firebase"};
  if(S.storage==="realtime") return {cls:"hard", text:TEXT.server.hard, guide:"g-firebase"};
  if(S.storage==="collect" || S.appType==="gas") return {cls:"mid", text:TEXT.server.gas, guide:"g-gas"};
  if(S.appType==="react") return {cls:"mid", text:TEXT.server.react, guide:"g-react"};
  return {cls:"ok", text:TEXT.server.ok, guide:"g-pages"};
}
function hasServer(){ return S.appType==="gas" || S.appType==="firebase" || S.storage==="collect" || S.storage==="realtime"; }
function featureList(){ return FEATURES.map(f => (f.server && !hasServer()) ? {...f, off:"서버가 필요한 기능"} : f); }
function cleanFeatures(){ if(!hasServer()) S.features = S.features.filter(v => !(find(FEATURES,v)||{}).server); }
function themeOf(){ return (typeof THEMES!=="undefined" && THEMES.find(t=>t.v===S.theme)) || null; }
function charMode(){ return (S.charMode==="theme" && !themeOf()) ? "none" : S.charMode; }
function attachList(){
  const a = [];
  if(S.refMode==="attach") a.push(TEXT.attachNames.ref);
  if(charMode()==="attach") a.push(TEXT.attachNames.char);
  if(themeOf() && S.specMode==="file") a.push(TEXT.attachNames.spec);
  return a.join(", ");
}
function aiHome(){ return TEXT.aiHome[S.ai] || TEXT.aiHome.other; }
function goStep(n){ step = n; renderStep(); window.scrollTo({top:0, behavior:"smooth"}); }

/* ── 화면 조각 ───────────────────────────────────────────── */
function optButtons(key, options, {multi=false, chips=false}={}){
  const cur = S[key];
  return `<div class="opts${chips?" chips":""}">` + options.map(o => {
    const on = multi ? cur.includes(o.v) : cur===o.v;
    return `<button type="button" class="opt${o.off?" off":""}" aria-pressed="${on}" ${o.off?`disabled title="${esc(o.off)}"`:""} data-key="${key}" data-v="${esc(o.v)}" data-multi="${multi}">
      <b>${esc(o.label)}</b>${o.desc && !chips ? `<span>${esc(o.desc)}</span>`:""}</button>`;
  }).join("") + `</div>`;
}
function group(label, inner, small=""){
  return `<div class="group"><div class="glabel">${esc(label)}${small?` <small>${esc(small)}</small>`:""}</div>${inner}</div>`;
}
function note(key, [label, ph], rows=4){
  return `<label class="field">${esc(label)} <small>${TEXT.optional}</small>
    <textarea data-note="${key}" rows="${rows}" placeholder="${esc(ph)}">${esc(S[key])}</textarea></label>`;
}
function serverBox(linkText, extraStyle=""){
  const si = serverInfo();
  return `<div class="server ${si.cls}" ${extraStyle}>${esc(si.text)} <a href="#${si.guide}" data-goguide="${si.guide}">${esc(linkText)}</a></div>`;
}

function themePeek(L){
  const th = themeOf();
  if(S.theme==="attach") return `<div class="notice info" style="margin-top:14px">📎 ${esc(L.themePeekAttach)}${S.refNote.trim()?`<br><span class="muted">${esc(S.refNote.trim())}</span>`:""}</div>`;
  if(!th) return `<div class="notice info" style="margin-top:14px">${esc(L.themePeekNone)}</div>`;
  const pick = p => ((th.summary||[]).find(x=>x.startsWith(p))||"");
  const concept = pick("콘셉트:").replace(/^콘셉트:\s*/,"");
  const items = (th.summary||[]).find(x=>/전용 아이템:/.test(x)) || "";
  const vocab = pick("세계관 표현:");
  const g = th.game;
  const game = !g ? "" : S.gameMode==="own"
    ? `<p><b>🎮 게임 형태:</b> 겉모습만 써요 (대표 게임 형태 ${esc(g.emoji)} ${esc(g.label)}는 따르지 않음)</p>`
    : `<p><b>🎮 게임 형태: ${esc(g.emoji)} ${esc(g.label)}</b> — ${esc(g.pitch)}</p><ol class="peek-loop">${g.loop.map(x=>`<li>${esc(x)}</li>`).join("")}</ol><p class="muted">잘 맞는 수업: ${esc(g.fits)}</p>`;
  return `<div class="theme-peek">
      <img src="themes/thumbs/${esc(th.v)}.png" alt="" loading="lazy" onerror="this.remove()">
      <div><div class="glabel">${esc(L.themePeek)}: <b>${esc(th.label)}</b> · ${esc(th.character||"")}</div>
        ${concept?`<p>${esc(concept)}</p>`:""}
        ${game}
        ${items?`<p class="muted">${esc(items)}</p>`:""}
        ${vocab?`<p class="muted">${esc(vocab)}</p>`:""}
        <p class="hint">${esc(L.themePeekTip)} <a href="themes/${esc(th.v)}.html" target="_blank" rel="noopener">${esc(th.label)} ↗</a></p></div>
    </div>`;
}

/* ── 단계 화면 ───────────────────────────────────────────── */
function renderStep(){
  const st = STEPS[step], L = st.labels || {}, sid = st.id;
  if(step > (S.maxStep||0)){ S.maxStep = step; save(); }
  let body = "";

  if(sid==="school"){
    body += group(L.school, optButtons("school", Object.entries(SCHOOL).map(([v,o])=>({v, label:o.label}))));
    if(S.school){
      body += group(L.grade, optButtons("grade", SCHOOL[S.school].grades.map(g=>({v:g,label:g})), {chips:true}));
      if(S.school==="high")
        body += group(L.subject, optButtons("subject", Object.keys(UNITS.high).map(g=>({v:g,label:g})), {chips:true}), L.subjectNote);
    }
    body += note("n1", st.note);
  }
  if(sid==="unit"){
    let list = [];
    if(S.school==="high") list = S.subject ? (UNITS.high[S.subject]||[]) : [];
    else if(S.school && S.grade) list = UNITS[S.school][S.grade]||[];
    if(list.length) body += group(L.units, optButtons("units", list.map(u=>({v:u,label:u})), {multi:true, chips:true}), TEXT.multi);
    else body += `<div class="notice info">${esc(!S.school ? L.needSchool : (S.school==="high" && S.subject ? L.noList : L.needGrade))}</div>`;
    body += `<label class="field">${esc(L.custom)} <small>(${esc(L.customNote)})</small>
      <input type="text" data-note="unitCustom" value="${esc(S.unitCustom)}" placeholder="${esc(L.customPlaceholder)}"></label>
      <p class="hint">${esc(L.customHint)}</p>`;
    body += note("n2", st.note);
  }
  if(sid==="form"){
    body += group(L.forms, optButtons("forms", FORMS, {multi:true}), TEXT.multi);
    body += themePeek(L);
    body += note("n3", st.note, 5);
  }
  if(sid==="level"){
    body += group(L.level, optButtons("level", LEVELS));
    body += group(L.devices, optButtons("devices", DEVICES, {multi:true, chips:true}), TEXT.multi);
    body += group(L.grouping, optButtons("grouping", GROUPING, {chips:true}));
    body += group(L.duration, optButtons("duration", DURATION, {chips:true}));
    body += note("n4", st.note);
  }
  if(sid==="stage"){
    body += group(L.stages, optButtons("stages", STAGES, {multi:true}), TEXT.multi);
    body += note("n5", st.note);
  }
  if(sid==="ai"){
    body += group(L.ai, optButtons("ai", AIS));
    const aiSel = find(AIS, S.ai);
    if(aiSel && aiSel.tip) body += `<div class="notice info" style="margin-top:10px">💡 ${esc(aiSel.tip)}</div>`;
    body += group(L.mode, optButtons("mode", MODES));
    body += note("n6", st.note);
  }
  if(sid==="app"){
    body += group(L.appType, optButtons("appType", APPTYPES));
    body += group(L.storage, optButtons("storage", STORAGE));
    if(S.appType==="gas" || S.storage==="collect") body += group(L.gasMode, optButtons("gasMode", GASMODES), L.gasModeNote);
    body += serverBox(L.guideLink);
    cleanFeatures();
    body += group(L.features, optButtons("features", featureList(), {multi:true, chips:true}), TEXT.multi);
    if(!hasServer()) body += `<div class="notice info" style="margin-top:10px">${esc(L.serverOnly)} <div style="margin-top:8px;display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn small" id="toGas">${esc(L.serverSwitch)}</button><button type="button" class="btn small" id="toFb">${esc(L.serverSwitchFb)}</button></div></div>`;
    if(hasServer()) body += group(L.classMode, optButtons("classMode", CLASSMODES));
    if(S.features.includes("teacher")) body += group(L.teacherEntry, optButtons("teacherEntry", TEACHERENTRY));
    body += group(L.answerInput, optButtons("answerInput", ANSWERINPUT), L.askNote);
    body += note("n7", st.note);
  }
  if(sid==="theme"){
    const list = (typeof THEMES!=="undefined" ? THEMES : []);
    const card = (v, label, desc, img, link, g) => `<div class="theme-card" aria-pressed="${S.theme===v}">
        <button type="button" class="theme-pick" data-theme="${esc(v)}">
          ${img ? `<img src="${esc(img)}" alt="${esc(label)} 미리보기" loading="lazy" onerror="this.style.visibility='hidden'">` : `<div class="theme-blank">${v==="attach"?"📎":"Aa"}</div>`}
          ${g ? `<em class="genre">${esc(g.emoji)} ${esc(g.label)}</em>` : ""}<b>${esc(label)}</b><span>${esc(desc)}</span></button>
        ${link ? `<a class="theme-link" href="${esc(link)}" target="_blank" rel="noopener">${esc(L.themeOpen)}</a>` : ""}
      </div>`;
    body += group(L.theme, `<div class="theme-grid">${
        list.map(t => card(t.v, t.label, t.desc, `themes/thumbs/${t.v}.png`, `themes/${t.v}.html`, t.game)).join("")
        + card("attach", L.themeAttach, L.themeAttachDesc, "", "")
        + card("none", L.themeNone, L.themeNoneDesc, "", "")}</div>
      <p class="hint"><a href="themes/" target="_blank" rel="noopener">${esc(L.gallery)}</a></p>
      <div class="notice info" style="margin-top:8px">${L.themeTip}</div>`, L.themeNote);
    if(themeOf() && themeOf().game){
      const g = themeOf().game;
      body += group(L.gameMode, optButtons("gameMode", GAMEMODES.map(m => ({...m, desc: m.desc.replace("{GENRE}", `${g.emoji} ${g.label} · ${g.pitch}`)}))), L.gameModeNote);
    }
    if(themeOf()){
      body += group(L.specMode, optButtons("specMode", SPECMODES), L.specModeNote);
      if(S.specMode==="file") body += `<div class="notice info" style="margin-top:10px"><button class="btn small specDl" type="button">${esc(L.specDownload)}</button> ${esc(L.specFileTip)}</div>`;
    }
    if(S.theme==="attach"){
      body += group(L.themeAttachRef, `<label class="field" style="margin-top:0">${esc(L.refDesc)} <small>(${esc(L.refDescNote)})</small>
        <textarea data-note="refNote" rows="3" placeholder="${esc(L.themeAttachPlaceholder)}">${esc(S.refNote)}</textarea></label>
        <div class="notice info" style="margin-top:10px">${L.refTip}</div>`, L.themeAttachNote);
    }
    if(S.theme==="none") body += group(L.style, optButtons("style", STYLES, {chips:true}));
    body += group(L.art, optButtons("art", ARTMODES), L.artNote);

    const modes = CHARMODES.filter(m => m.v!=="theme" || themeOf())
                           .map(m => m.v==="theme" ? {...m, desc: `${themeOf().character} · ${m.desc}`} : m);
    if(S.charMode==="theme" && !themeOf()) S.charMode = "none";
    body += group(L.char, optButtons("charMode", modes), L.charNote);
    if(S.charMode==="attach" || S.charMode==="describe"){
      body += `<label class="field">${esc(L.charDesc)} <small>(${esc(L.charDescNote)})</small>
        <textarea data-note="charNote" rows="3" placeholder="${esc(L.charPlaceholder)}">${esc(S.charNote)}</textarea></label>`;
      if(S.charMode==="attach") body += `<div class="notice info" style="margin-top:10px">${L.charTip}</div>`;
    }

    if(S.theme!=="attach") body += group(L.ref, optButtons("refMode", REFMODES), L.refNote);
    if(S.refMode==="attach" && S.theme!=="attach"){
      body += group(L.refWhat, optButtons("refWhat", REFWHAT, {multi:true, chips:true}), TEXT.multi);
      body += `<label class="field">${esc(L.refDesc)} <small>(${esc(L.refDescNote)})</small>
        <textarea data-note="refNote" rows="3" placeholder="${esc(L.refPlaceholder)}">${esc(S.refNote)}</textarea></label>
        <div class="notice info" style="margin-top:10px">${L.refTip}</div>`;
    }
    body += note("n8", st.note);
  }
  if(step===LAST){
    if(!S.prompt || !S.edited){ S.prompt = buildPrompt(); save(); }
    const missing = checkMissing();
    if(missing.length) body += `<div class="notice warn">${esc(TEXT.missing)} <b>${missing.map(esc).join(", ")}</b> · ${esc(TEXT.missingTail)}</div>`;
    if((S.appType==="gas" || S.storage==="collect") && S.gasMode!=="now") body += `<div class="notice info">${TEXT.gasLaterTip}</div>`;
    const att = attachList();
    if(att) body += `<div class="notice warn">${TEXT.attachReminder.replace("{LIST}", esc(att))}</div>`;
    const steps = TEXT.nextSteps.map((t,i) => (i===2 && att) ? TEXT.nextStepsAttach : t)
                                .map(t => `<li>${t.replace("{AI}", esc(aiHome())).replace("{LIST}", esc(att)).replace("{TIP}", (find(AIS,S.ai)||{}).tip ? `<br><span class="muted">💡 ${esc(find(AIS,S.ai).tip)}</span>` : "")}</li>`).join("");
    const picked = [gradeText(), unitList().join(", "), labelsOf(FORMS,S.forms).join("+"), (find(AIS,S.ai)||{}).label].filter(Boolean).join(" · ");
    body += `<div class="result-bar">
        <button class="btn green" id="copyBtn">${esc(TEXT.copy)}</button>
        <button class="btn" id="dlBtn">${esc(TEXT.download)}</button>
        ${themeOf() && S.specMode==="file" ? `<button class="btn specDl" type="button">${esc(STEPS[IDX.theme].labels.specDownload)}</button>` : ""}
        <button class="btn" id="regenBtn">${esc(TEXT.regen)}</button>
        <span class="count" id="count"></span></div>
      <div class="result-grid">
        <div>
          <textarea id="promptOut" spellcheck="false">${esc(S.prompt)}</textarea>
          <p class="hint">${esc(S.edited ? TEXT.editedHint : TEXT.editHint)}</p>
        </div>
        <aside class="result-side">
          ${serverBox(TEXT.guideLinkResult, 'style="margin-top:0"')}
          <div class="side-card"><h4>${esc(TEXT.nextTitle)}</h4><ol>${steps}</ol></div>
          <div class="side-card"><h4>${esc(TEXT.pickedTitle)}</h4>
            <div class="muted">${esc(picked || TEXT.pickedEmpty)}</div>
            <button class="btn small" style="margin-top:10px" data-go="0">${esc(TEXT.backToStart)}</button>
          </div>
        </aside>
      </div>`;
  }

  const nav = `<div class="navbtns">
      <button class="btn" id="prevBtn" ${step===0?"disabled":""}>${esc(TEXT.prev)}</button>
      <span class="kbd-hint">${TEXT.kbdHint}</span>
      ${step<LAST
        ? `<button class="btn primary" id="nextBtn">${esc(step===LAST-1 ? TEXT.makePrompt : TEXT.next)}</button>`
        : `<button class="btn" id="resetBtn">${esc(TEXT.reset)}</button>`}
    </div>`;

  $("#stepCard").innerHTML = `
    <div class="step-head"><span class="badge">${step+1} / ${STEPS.length}</span><h2>${esc(st.title)}</h2></div>
    <p class="lead">${esc(st.lead)}</p>${body}${nav}`;

  $(".layout").classList.toggle("wide", step===LAST);
  renderStepper(); renderSummary(); bindStep();
  if(step===LAST) updateCount();
}

function stepDone(i){
  const id = STEPS[i].id;
  return ({
    school: !!(S.school && S.grade && (S.school!=="high" || S.subject)),
    unit: unitList().length>0, form: S.forms.length>0, level: !!S.level, stage: S.stages.length>0, ai: !!S.ai,
    theme: S.maxStep>IDX.theme || S.theme!=="none", app: S.maxStep>IDX.app, result: false
  })[id];
}
function renderStepper(){
  $("#stepper").innerHTML = STEPS.map((s,i)=>`<li><button data-go="${i}" title="${esc(s.title)}" class="${i===step?"current":""} ${stepDone(i)?"done":""}">
    <span class="num">${stepDone(i)?"✓":i+1}</span><span class="lbl">${esc(s.title)}</span></button></li>`).join("");
  $$("#stepper [data-go]").forEach(b=>b.onclick=()=>goStep(+b.dataset.go));
}
function renderSummary(){
  const R = TEXT.summaryRows;
  const row = (k,v) => `<dt>${esc(k)}</dt><dd class="${v?"":"empty"}">${esc(v || TEXT.summaryEmpty)}</dd>`;
  const si = serverInfo();
  $("#summary").innerHTML = `<h3>${esc(TEXT.summaryTitle)}</h3><dl>
    ${row(R.target, gradeText())}
    ${row(R.units, unitList().join(", "))}
    ${row(R.theme, themeOf() ? themeOf().label : S.theme==="attach" ? STEPS[IDX.theme].labels.themeAttach : (S.maxStep>=IDX.theme ? (find(STYLES,S.style)||{}).label : ""))}
    ${row(R.forms, labelsOf(FORMS,S.forms).join(", "))}
    ${row(R.level, (find(LEVELS,S.level)||{}).label)}
    ${row(R.stages, labelsOf(STAGES,S.stages).join(", "))}
    ${row(R.ai, (find(AIS,S.ai)||{}).label)}
    ${row(R.app, (find(APPTYPES,S.appType)||{}).label)}
  </dl>
  <div class="server ${si.cls}">${esc(si.text)}</div>`;
}

function bindStep(){
  $$("#stepCard .opt").forEach(b=>{
    b.onclick = () => {
      const k=b.dataset.key, v=b.dataset.v, multi=b.dataset.multi==="true";
      if(multi){ S[k] = S[k].includes(v) ? S[k].filter(x=>x!==v) : [...S[k], v]; }
      else {
        const keep = ["mode","appType","storage","gasMode","gameMode","style","refMode","charMode","art","specMode","classMode","teacherEntry","answerInput"].includes(k);
        S[k] = (S[k]===v && !keep) ? "" : v;
        if(k==="school"){ S.grade=""; S.subject=""; S.units=[]; }
        if(k==="grade" && S.school!=="high"){ S.units=[]; }
        if(k==="subject"){ S.units=[]; }
        if(k==="storage" && v==="collect") S.appType = "gas";
        if(k==="appType" && v!=="gas" && S.storage==="collect") S.storage = "none";
        if(k==="appType" && v==="gas" && S.storage!=="realtime") S.storage = "collect";
        if(k==="appType" && v==="firebase") S.storage = "realtime";
        else if(k==="appType" && S.storage==="realtime" && v!=="gas") S.storage = "local";
      }
      const y = window.scrollY; save(); renderStep(); window.scrollTo(0, y);
    };
  });
  $$("#stepCard .theme-pick").forEach(b=>{
    b.onclick = () => { const was = S.theme; S.theme = b.dataset.theme;
      if(!themeOf() && S.charMode==="theme") S.charMode="none";
      if(themeOf() && S.charMode==="none") S.charMode="theme";
      if(S.theme==="attach"){ S.refMode="attach"; if(!S.refWhat.length) S.refWhat=["mood"]; }
      else if(was==="attach"){ S.refMode="none"; }
      const y = window.scrollY; save(); renderStep(); window.scrollTo(0, y); };
  });
  $$("#stepCard [data-note]").forEach(t=>{
    t.oninput = () => { S[t.dataset.note] = t.value; save(); renderSummary(); renderStepper(); };
  });
  $$("[data-goguide]").forEach(a=>a.onclick = e => { e.preventDefault(); openGuide(a.dataset.goguide); });
  $$("#stepCard [data-go]").forEach(b=>b.onclick=()=>goStep(+b.dataset.go));
  $$("#stepCard .specDl").forEach(b=>b.onclick=()=>{ const th=themeOf(); if(th) saveFile(th.specText, `${th.label} 디자인 사양.txt`); });
  const toGas=$("#toGas"); if(toGas) toGas.onclick=()=>{ S.appType="gas"; if(S.storage!=="realtime") S.storage="collect"; const y=window.scrollY; save(); renderStep(); window.scrollTo(0,y); };
  const toFb=$("#toFb"); if(toFb) toFb.onclick=()=>{ S.appType="firebase"; S.storage="realtime"; const y=window.scrollY; save(); renderStep(); window.scrollTo(0,y); };
  const prev=$("#prevBtn"), next=$("#nextBtn"), reset=$("#resetBtn");
  if(prev) prev.onclick=()=>goStep(step-1);
  if(next) next.onclick=()=>goStep(step+1);
  if(reset) reset.onclick=()=>{ if(confirm(TEXT.resetConfirm)){ S=blank(); save(); goStep(0); } };
  if(step===LAST){
    const out=$("#promptOut");
    out.oninput=()=>{ S.prompt=out.value; S.edited=true; save(); updateCount(); };
    $("#copyBtn").onclick=()=>copyText(out.value);
    $("#dlBtn").onclick=()=>download(out.value);
    $("#regenBtn").onclick=()=>{
      if(S.edited && !confirm(TEXT.regenConfirm)) return;
      S.edited=false; S.prompt=buildPrompt(); save(); renderStep();
    };
  }
}
function updateCount(){ const o=$("#promptOut"); if(o) $("#count").textContent = o.value.length.toLocaleString() + TEXT.charCount; }
function checkMissing(){
  return ["school","unit","form","level","stage","ai"].map(id=>IDX[id]).filter(i=>!stepDone(i)).map(i=>STEPS[i].title);
}

/* ── 프롬프트 조립 ─────────────────────────────────────────── */
function buildPrompt(){
  const L = [];
  const line = s => L.push(s);
  const bullets = arr => arr.forEach(s => line("- " + s));
  const target = gradeText() || "(학교급·학년 미정)";
  const units = unitList();
  const forms = S.forms.map(v=>find(FORMS,v)).filter(Boolean);
  const level = find(LEVELS,S.level);
  const stages = S.stages.map(v=>find(STAGES,v)).filter(Boolean);
  const ai = find(AIS,S.ai);
  const app = find(APPTYPES,S.appType);
  const stor = find(STORAGE,S.storage);
  const feats = S.features.map(v=>find(FEATURES,v)).filter(f => f && (!f.server || hasServer()));
  const style = find(STYLES,S.style);
  const fill = t => t.replaceAll("{학교급}", S.school ? SCHOOL[S.school].label : "학교").replaceAll("{대상}", target);

  line(`# 역할`);
  line(fill(PROMPT.role));
  line("");
  line(`# 만들 앱 한눈에 보기`);
  line(`- 대상: ${target}`);
  line(`- 단원: ${units.length?units.join(", "):"(교사가 지정하지 않음 — 대상 학년에 맞게 판단)"}`);
  line(`- 수업 형태: ${forms.length?forms.map(f=>f.label).join(" + "):"(미정)"}`);
  line(`- 수업 단계: ${stages.length?stages.map(s=>s.label).join(", "):"(미정)"}`);
  line(`- 학습자 수준: ${level?level.label+" ("+level.desc+")":"(미정)"}`);
  const env = [];
  if(S.devices.length) env.push("사용 기기 " + labelsOf(DEVICES,S.devices).join(", "));
  if(S.grouping) env.push("활동 인원 " + find(GROUPING,S.grouping).label);
  if(S.duration) env.push("활동 시간 " + find(DURATION,S.duration).label);
  if(env.length) line(`- 사용 환경: ${env.join(" / ")}`);
  line(`- 결과물: ${app.label}${stor?" · 데이터 "+stor.label:""}${(S.appType==="gas"||S.storage==="collect") ? " · " + (S.gasMode==="now" ? "처음부터 Apps Script로" : "먼저 단일 HTML로 다듬은 뒤 요청하면 Apps Script로 변환") : ""}`);
  const th = themeOf(), cm = charMode(), att = attachList();
  line(`- 테마: ${th ? th.label + " (레퍼런스 링크 참고)" : S.theme==="attach" ? "첨부한 레퍼런스를 테마로 사용" : (style ? style.label : "기본")}`);
  line(`- 캐릭터: ${({none:"없음", theme: th ? th.character + " (테마 기본 캐릭터)" : "없음", attach:"첨부한 캐릭터 이미지 사용", describe:"설명대로 새로 그리기"})[cm]}`);
  if(att) line(`- 함께 첨부한 자료: ${att}`);
  line("");

  if(S.n1.trim() || S.n2.trim()){
    line(`# 수업 맥락과 학습 목표`);
    if(S.n2.trim()) line(S.n2.trim());
    if(S.n1.trim()) line(`(학생·학급 정보) ${S.n1.trim()}`);
    line("");
  }
  if(S.n3.trim()){
    line(`# 교사가 구상한 활동 (가장 중요하게 반영)`);
    line(S.n3.trim());
    line("");
  }
  if(forms.length){
    line(`# 수업 형태에 따른 설계 요구사항`);
    forms.forEach(f=>{ line(`## ${f.label}`); bullets(f.req); });
    if(forms.length>1) line(`- 위 형태들을 따로 떼어 놓지 말고 하나의 자연스러운 활동 흐름으로 결합할 것`);
    line("");
  }
  if(stages.length || S.n5.trim()){
    line(`# 수업 단계 고려사항`);
    stages.forEach(s=>{ line(`## ${s.label}`); bullets(s.req); });
    if(S.n5.trim()) line(`- 앞뒤 수업 흐름: ${S.n5.trim()}`);
    line("");
  }
  if(level || S.devices.length || S.grouping || S.duration || S.n4.trim()){
    line(`# 학습자 수준과 사용 환경`);
    if(level) bullets(level.req);
    if(S.devices.includes("phone") || S.devices.includes("tablet")) line(`- ${PROMPT.env.touch}`);
    if(S.devices.includes("board")) line(`- ${PROMPT.env.board}`);
    if(S.grouping==="team"||S.grouping==="pair") line(`- ${PROMPT.env.group}`);
    if(S.grouping==="whole") line(`- ${PROMPT.env.whole}`);
    if(S.duration) line(`- ${PROMPT.env.duration.replace("{TIME}", find(DURATION,S.duration).label)}`);
    if(S.n4.trim()) line(`- 추가 정보: ${S.n4.trim()}`);
    line("");
  }

  if(th && th.game){
    const g = th.game;
    if(S.gameMode==="own"){
      line(`# 게임 형태`);
      line(`- ${PROMPT.gameOwn.replace("{THEME}", th.label).replace("{GENRE}", g.label)}`);
    } else {
      line(`# 게임 형태: ${g.label} (테마 ‘${th.label}’의 대표 게임 형태)`);
      bullets([...PROMPT.gameFollow, `한 줄 소개: ${g.pitch}`]);
      line(`## 게임 방법`); g.loop.forEach((x,i)=>line(`${i+1}. ${x}`));
      line(`## 화면 구성`); bullets([...g.layout, `수학 문제가 들어가는 자리: ${g.math}`]);
      line(`## 규칙과 보상`); bullets([...g.rules, `보상: ${g.rewards.join(", ")}`]);
      if(g.items && g.items.length){ line(`## 아이템의 게임 속 쓰임`); bullets(g.items); }
      if(g.art && g.art.length){ line(`## 게임용 그림 파일`); line(`- ${PROMPT.gameArtFiles}`); bullets(g.art); }
      if(g.extra_art && g.extra_art.length) line(`- ${PROMPT.gameArt.replace("{LIST}", g.extra_art.join(", "))}`);
    }
    line("");
  }

  line(`# 포함할 기능`);
  if(feats.length) bullets(feats.map(f=>f.req)); else line(`- 수업 목적에 꼭 필요한 기능만 넣을 것`);
  if(hasServer()) line(`- ${(find(CLASSMODES,S.classMode)||CLASSMODES[0]).req}`);
  if(S.features.includes("teacher")) line(`- ${(find(TEACHERENTRY,S.teacherEntry)||TEACHERENTRY[0]).req}`);
  line(`- ${(find(ANSWERINPUT,S.answerInput)||ANSWERINPUT[0]).req}`);
  if(S.n7.trim()) line(`- 화면 구성·기능 추가 요청: ${S.n7.trim()}`);
  line("");

  line(`# 기술 조건`);
  const tech = [];
  if(S.appType==="single") tech.push(...PROMPT.tech.single);
  if(S.appType==="static") tech.push(...PROMPT.tech.static);
  if(S.appType==="react") tech.push(...PROMPT.tech.react);
  if(S.appType==="firebase") tech.push(...PROMPT.tech.firebase);
  const gasLater = (S.appType==="gas" || S.storage==="collect") && S.gasMode!=="now";
  if(gasLater) tech.push(...GAS_LATER);
  if(S.appType==="gas" && !gasLater) tech.push(...PROMPT.tech.gasNow);
  if(S.storage==="none") tech.push(...PROMPT.tech.storageNone);
  if(S.storage==="local") tech.push(...PROMPT.tech.storageLocal);
  if(S.storage==="collect" && S.appType!=="gas" && !gasLater) tech.push(...PROMPT.tech.collectOnly);
  if(S.storage==="realtime" && S.appType!=="firebase") tech.push(...PROMPT.tech.realtime);
  if(S.appType==="gas" || S.storage==="collect") tech.push(...PROMPT.tech.gasSafe);
  if(hasServer()) tech.push(...PROMPT.tech.server);
  if(ai){
    if(S.appType==="single" || S.appType==="firebase" || gasLater) tech.push(...ai.single);
    if(S.appType==="react" && ["claude","chatgpt","gemini"].includes(S.ai)) tech.push(PROMPT.tech.reactPreview.replace("{AI}", ai.label));
    tech.push(...ai.common);
  }
  if((S.appType==="gas" || S.storage==="collect") && !gasLater) tech.push(...PROMPT.tech.previewMode);
  PROMPT.techCommon.forEach((t,i) => tech.push(t + (i===0 && S.storage==="realtime" ? " (Firebase 설정값 제외)" : "")));
  bullets(tech);
  line("");

  if(att){
    line(`# 첨부 자료 확인 (코드 작성 전 반드시)`);
    line(PROMPT.attachCheck.replaceAll("{LIST}", att));
    line("");
  }

  if(th){
    line(`# 테마와 꾸미기 (가장 중요하게 반영): ${th.label}`);
    if(th.hasImages) bullets(PROMPT.themeImages);
    if(S.specMode==="file"){
      bullets(PROMPT.themeFile.map(t => t.replace("{PAGE}", th.page)));
    } else if(S.specMode==="link"){
      bullets(PROMPT.theme.map(t => t.replace("{PAGE}", th.page).replace("{SPEC}", th.spec)));
      line(`## 핵심 사양 (링크를 열 수 없을 때도 이 값은 반드시 지킬 것)`);
      bullets(th.summary.filter(x => cm==="theme" || !x.startsWith("캐릭터")));
    } else {
      bullets(PROMPT.themeInline.map(t => t.replace("{PAGE}", th.page)));
    }
    line("");
  }

  line(`# 디자인`);
  bullets([`${th ? "위 테마 레퍼런스의 디자인" : S.theme==="attach" ? "아래 ‘테마 (첨부한 레퍼런스)’의 디자인" : (style?style.req:"밝고 깔끔한 디자인")}${PROMPT.darkRule}`, ...PROMPT.design]);
  if(S.n8.trim()) line(`- 꾸미기 추가 요청: ${S.n8.trim()}`);
  line("");

  line(`# 그림·소품`);
  if(S.art==="min") bullets([PROMPT.illustrateMin]); else bullets(PROMPT.illustrate);
  line("");

  if(cm!=="none"){
    line(`# 캐릭터`);
    if(cm==="theme") bullets([(th.hasImages ? PROMPT.charThemeImg : PROMPT.charTheme).replaceAll("{NAME}", th.character)]);
    if(th && (cm==="attach"||cm==="describe")) bullets([PROMPT.charOverride]);
    if(cm==="attach") bullets(PROMPT.charAttach);
    if(cm==="describe") bullets([PROMPT.charDescribe]);
    if((cm==="attach"||cm==="describe") && S.charNote.trim()) line(`- 캐릭터 설명: ${S.charNote.trim()}`);
    bullets([PROMPT.charCommon]);
    line("");
  }

  if(S.theme==="attach"){
    line(`# 테마 (첨부한 레퍼런스)`);
    bullets(PROMPT.themeAttach);
    if(S.refNote.trim()) line(`- 레퍼런스 설명: ${S.refNote.trim()}`);
    line("");
  } else if(S.refMode==="attach"){
    const what = labelsOf(REFWHAT, S.refWhat);
    line(`# 추가 디자인 레퍼런스 (첨부 이미지)`);
    bullets([PROMPT.reference[0],
             `레퍼런스에서 참고할 점: ${what.length ? what.join(", ") : "전체 분위기"}`,
             ...(th ? [PROMPT.refWithTheme, PROMPT.reference[2]] : PROMPT.reference.slice(1))]);
    if(S.refNote.trim()) line(`- 레퍼런스 설명: ${S.refNote.trim()}`);
    line("");
  }

  line(`# 수식 표기 (필수 · 오류가 잦으므로 반드시 지킬 것)`);
  bullets(PROMPT.math);
  if(S.appType==="react") bullets([PROMPT.mathReact]);
  const mt = document.getElementById("mathTemplate");
  if(mt && S.appType!=="react"){
    line(`## ${PROMPT.mathTemplateTitle}`);
    line("```html"); line(mt.value.trim()); line("```");
  }
  line("");

  line(`# 수학 내용의 정확성`);
  bullets(PROMPT.accuracy.map(fill));
  line("");

  if(S.n6.trim()){ line(`# 추가 요청`); line(S.n6.trim()); line(""); }

  line(`# 결과물 전달 형식 (파일로 줄 것)`);
  bullets([...PROMPT.fileDelivery, ...((ai && ai.file) || [])]);
  line("");

  line(`# 결과물 제출 방식`);
  const ref = !!att;
  if(S.mode==="plan") bullets(PROMPT.deliverPlan.map((t,i)=> i===0 && ref ? t + PROMPT.deliverPlanRef : t));
  else if(S.mode==="design") bullets(PROMPT.deliverDesign.map((t,i)=> i===0 && ref ? t + PROMPT.deliverPlanRef : t));
  else bullets(PROMPT.deliverDirect.map((t,i)=> i===0 && ref ? PROMPT.deliverDirectRef : t));
  line("");
  line(`# 완성 전 스스로 점검할 것`);
  bullets([...PROMPT.check,
    ...((S.appType==="gas" || S.storage==="collect") ? [PROMPT.checkGas] : []),
    ...(hasServer() ? [PROMPT.checkServer] : [])]);

  if(th && S.specMode==="inline" && th.specText){
    line(""); line("---"); line("");
    line(`# ${PROMPT.appendixTitle} (${th.label})`);
    line(th.specText.replace(/^# .*\n/, "").trim());
  }
  return L.join("\n");
}

/* ── 예시·복사·저장 ─────────────────────────────────────── */
function loadSample(){
  if((S.school||S.forms.length||S.n3) && !confirm(TEXT.sampleConfirm)) return;
  S = Object.assign(blank(), JSON.parse(JSON.stringify(SAMPLE)), {maxStep:LAST});
  save(); goStep(LAST);
}
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show"); clearTimeout(toast._t); toast._t=setTimeout(()=>t.classList.remove("show"),1800); }
function copyText(text){
  const fallback = () => {
    const ta=document.createElement("textarea"); ta.value=text; ta.style.position="fixed"; ta.style.opacity="0";
    document.body.appendChild(ta); ta.select();
    try{ document.execCommand("copy"); toast(TEXT.copied); }catch(e){ toast(TEXT.copyFail); }
    ta.remove();
  };
  if(navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(()=>toast(TEXT.copied), fallback);
  else fallback();
}
function saveFile(text, name){
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], {type:"text/plain;charset=utf-8"})); a.download = name.replace(/[\\/:*?"<>|]/g, " ");
  document.body.appendChild(a); a.click(); setTimeout(()=>{ URL.revokeObjectURL(a.href); a.remove(); }, 500);
}
function download(text){
  const name = (TEXT.fileName + " " + [gradeText(), unitList()[0]].filter(Boolean).join(" ")).replace(/[\\/:*?"<>|·]/g," ").replace(/\s+/g," ").trim() + ".txt";
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], {type:"text/plain;charset=utf-8"})); a.download = name;
  document.body.appendChild(a); a.click(); setTimeout(()=>{ URL.revokeObjectURL(a.href); a.remove(); }, 500);
}

/* ── 키보드 단축키 (PC) ─────────────────────────────────── */
document.addEventListener("keydown", e => {
  if($("#panel-make").hidden) return;
  if(e.altKey && !e.ctrlKey && (e.key==="ArrowRight"||e.key==="ArrowLeft")){
    const n = step + (e.key==="ArrowRight"?1:-1);
    if(n>=0 && n<=LAST){ e.preventDefault(); goStep(n); }
  }
  if(step===LAST && (e.ctrlKey||e.metaKey) && e.shiftKey && e.key.toLowerCase()==="c"){
    e.preventDefault(); copyText($("#promptOut").value);
  }
});

/* ── 탭 ─────────────────────────────────────────────────── */
function showTab(name){
  $$("nav.tabs button").forEach(b=>b.setAttribute("aria-selected", b.dataset.tab===name));
  $$(".panel").forEach(p=>p.hidden = p.id !== "panel-"+name);
}
function openGuide(id){
  showTab("deploy");
  const d = document.getElementById(id);
  if(d){ d.open = true; setTimeout(()=>d.scrollIntoView({behavior:"smooth", block:"start"}), 30); }
}

/* ── 시작 ───────────────────────────────────────────────── */
document.title = SITE.title;
$("#siteTitle").textContent = SITE.title;
$("#siteSub").textContent = SITE.subtitle;
$("#siteLogo").innerHTML = /\.(webp|png|jpe?g|svg|gif)$/i.test(SITE.logo) ? `<img src="${esc(SITE.logo)}" alt="">` : esc(SITE.logo);
$("#siteFooter").innerHTML = `<div>${esc(SITE.footer)}</div>${SITE.contact ? `<div class="contact">${esc(SITE.contact).replace(/([\w.+-]+@[\w.-]+)/, '<a href="mailto:$1">$1</a>')}</div>` : ""}`;
$$("nav.tabs button").forEach(b=>{ b.textContent = SITE.tabs[b.dataset.tab]; b.onclick=()=>{ showTab(b.dataset.tab); window.scrollTo({top:0}); }; });
$$(".pick a").forEach(a=>a.onclick=e=>{ e.preventDefault(); openGuide(a.getAttribute("href").slice(1)); });
$$(".sampleBtn").forEach(b=>{ b.textContent = TEXT.sampleBtn; b.onclick = loadSample; });
renderStep();
