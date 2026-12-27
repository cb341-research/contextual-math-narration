/* Codex (OpenAI), AI author */
"use strict";
const {cases, results, samples, summary} = window.NARRATION;
const $ = id => document.getElementById(id);
const modes = ["literal","structural","semantic","contextual"];
const lang = () => $("lang").value;
const translate = value => typeof value === "string" ? value : value?.[lang()] || "";
const selectedCase = () => cases.find(c=>c.id===$("case").value);
function options(node, values, preferred) {
  node.replaceChildren(...values.map(([value,label])=>new Option(label,value)));
  if(values.some(([value])=>value===preferred)) node.value=preferred;
}
function list(id, values, mapper=translate) {
  $(id).replaceChildren(...(values||[]).map(item=>{
    const li=document.createElement("li");li.textContent=mapper(item);return li;
  }));
}
function populateCases() {
  options($("case"),cases.map(c=>[c.id,c.id+" · "+translate(c.title)]),$("case").value);
}
function currentRows() {return results.filter(r=>r.case_id===$("case").value && r.language===lang());}
function populateApproaches() {
  const methods=[...new Set(currentRows().map(r=>r.method))];
  options($("approach"),[...modes.map(m=>["ref:"+m,"Reference · "+m]),...methods.map(m=>[m,"Actual · "+m])],$("approach").value||"ref:contextual");
  populateScopes();
}
function populateScopes(){
  const method=$("approach").value;
  const scopes=method.startsWith("ref:")?["reference"]:[...new Set(currentRows().filter(r=>r.method===method).map(r=>r.scope||"none"))];
  options($("scope"),scopes.map(s=>[s,s]),$("scope").value);$("scope").disabled=scopes.length<=1;render();
}
const synth=window.speechSynthesis;
function localVoices(){return synth?synth.getVoices().filter(v=>v.localService && v.lang.toLowerCase().startsWith(lang())):[];}
function stop(){if(synth)synth.cancel();$("audio").pause();}
function refreshVoices(){
  const voices=localVoices();
  options($("voice"),voices.map(v=>[v.voiceURI,v.name+" ("+v.lang+")"]),$("voice").value);
  $("audio-status").textContent=voices.length?"Browser-native local speech synthesis.":"No browser voice reporting local service for this language.";
  $("play").disabled=!voices.length||$("transcript").textContent==="No transcript produced."||!$("transcript").dataset.playable;
}
function render(){
  stop();const c=selectedCase();if(!c)return;
  const l=lang(),method=$("approach").value,scope=$("scope").value;
  $("source").textContent=[c.input.format,c.source.kind,c.source.locator].filter(Boolean).join(" · ");
  if(c.source.url){const a=document.createElement("a");a.href=c.source.url;a.textContent=" Source link";$("source").append(a);}
  $("math").textContent=l==="de"&&c.input.text_de?c.input.text_de:c.input.text;
  $("prior").textContent=translate(c.context.prior)||"—";$("neighbor").textContent=translate(c.context.neighboring)||"—";
  list("defs",c.definitions,d=>d.symbol+" — "+translate(d.meaning));list("hypotheses",c.hypotheses);list("claims",c.claims);list("alternatives",c.acceptable_alternatives);list("failures",c.failure_modes);
  const ref=c.references[l],isRef=method.startsWith("ref:");
  const row=currentRows().find(r=>r.method===method&&(r.scope||"none")===scope);
  const transcript=isRef?ref[method.slice(4)]:row?.transcript;
  $("origin").textContent=isRef?"🤖 Authored reference candidate":"Recorded benchmark run · "+(row?.status||"unavailable");
  $("transcript").textContent=transcript||"No transcript produced.";
  $("transcript").dataset.playable=(transcript&&(isRef||row?.status==="ok"))?"yes":"";
  $("metrics").textContent=isRef?"":[row?.words==null?"":row.words+" words",row?.elapsed_ms==null?"":Number(row.elapsed_ms).toFixed(3)+" ms",row?.error||""].filter(Boolean).join(" · ");
  $("references").replaceChildren(...modes.map(m=>{
    const section=document.createElement("section"),h=document.createElement("h3"),p=document.createElement("p");h.textContent=m;p.className="transcript";p.textContent=ref[m];section.append(h,p);return section;
  }));
  const sample=samples.find(s=>s.case_id===c.id&&s.language===l&&s.approach===method&&s.scope===scope&&s.transcript===transcript);
  $("recorded").hidden=!sample;if(sample)$("audio").src=sample.path;else $("audio").removeAttribute("src");
  refreshVoices();
  
}
$("play").onclick=()=>{
  const voice=localVoices().find(v=>v.voiceURI===$("voice").value); if(!voice)return;
  stop();const utterance=new SpeechSynthesisUtterance($("transcript").textContent);utterance.voice=voice;utterance.lang=voice.lang;utterance.onerror=e=>{$("audio-status").textContent="Browser speech error: "+e.error;};synth.speak(utterance);
};
$("pause").onclick=()=>{if(synth){if(synth.paused)synth.resume();else synth.pause();}};
$("stop").onclick=stop;$("case").onchange=populateApproaches;$("lang").onchange=()=>{populateCases();populateApproaches();};$("approach").onchange=populateScopes;$("scope").onchange=render;if(synth)synth.onvoiceschanged=refreshVoices;
const max=Math.max(1,...summary.map(g=>g.mean_words||0));
for(const g of summary){
  const tr=document.createElement("tr");for(const value of [g.method,g.scope,g.language,g.outputs+"/"+g.attempts,g.mean_words??"—",g.mean_ms??"—"]){const td=document.createElement("td");td.textContent=value;tr.append(td);}
  if(g.mean_words!==null){const bar=document.createElement("span");bar.className="bar";bar.style.width=(g.mean_words/max*100)+"%";bar.textContent=g.mean_words;tr.children[4].replaceChildren(bar);}
  $("summary").append(tr);
}
populateCases();populateApproaches();
