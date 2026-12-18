(function(){
"use strict";
const cfg=globalThis.RIA_CONFIG, engine=globalThis.RIAEngine;
const form=document.getElementById("prepare"),request=document.getElementById("request"),grade=document.getElementById("grade"),component=document.getElementById("component"),button=document.getElementById("copy"),label=document.getElementById("copy-label"),notice=document.getElementById("notice");
const cache=new Map();let data=[],loadId=0,readyGrade="",loading=false,failed=false,copying=false;
function status(t,error=false){notice.textContent=t;notice.classList.toggle("error",error)}
function buttonState(){button.disabled=loading||copying}
function reset(){label.textContent="Copiar prompt";if(!loading&&!failed)status("Prepare o pedido e copie o prompt.")}
async function loadGrade(){
 const g=grade.value,id=++loadId;data=[];readyGrade="";failed=false;loading=false;reset();
 component.replaceChildren(new Option("Qualquer / não sei",""));component.disabled=true;
 if(!g){buttonState();return}
 if(g==="geral"){readyGrade=g;buttonState();status("Assunto geral: serão incluídas orientações sem códigos curriculares.");return}
 const entry=cfg.index[g];if(!entry){status("Selecione uma etapa válida.",true);failed=true;buttonState();return}
 for(const c of entry.components)component.add(new Option(c,c));component.disabled=false;
 loading=true;buttonState();status("Consultando a base curricular…");
 label.textContent="Preparando…";
 try{
  let rows=cache.get(g);
  if(!rows){
   const version=new URL(document.currentScript?.src||location.href).searchParams.get("v")||"";
   // Each data file is copied from the verified repository edition at build/deployment.
   const chunks=await Promise.all(entry.files.map(async f=>{
    const res=await fetch("data/"+f+"?v="+encodeURIComponent(version||cfg.index[g].records),{cache:"no-cache"});
    if(!res.ok)throw Error("Fonte indisponível");
    const x=await res.json();if(!Array.isArray(x))throw Error("Base inválida");return x;
   }));
   rows=chunks.flat();if(rows.length!==entry.records)throw Error("Base incompleta");cache.set(g,rows);
  }
  if(id!==loadId)return;
  data=rows;readyGrade=g;status("Base curricular pronta. Copie o prompt.");
 }catch(_){if(id!==loadId)return;failed=true;status("Não foi possível consultar a base. Clique em Copiar prompt para tentar novamente.",true)}
 finally{if(id===loadId){loading=false;label.textContent="Copiar prompt";buttonState()}}
}
grade.addEventListener("change",loadGrade);request.addEventListener("input",reset);component.addEventListener("change",reset);
async function copyText(text){
 if(navigator.clipboard&&window.isSecureContext)try{await navigator.clipboard.writeText(text);return true}catch(_){}
 const field=document.createElement("textarea");field.value=text;field.setAttribute("readonly","");field.style.cssText="position:fixed;left:0;top:0;opacity:0;pointer-events:none";
 document.body.appendChild(field);field.focus();field.select();field.setSelectionRange(0,text.length);
 let ok=false;try{ok=document.execCommand("copy")}catch(_){}field.remove();button.focus();return ok;
}
form.addEventListener("submit",async event=>{
 event.preventDefault();if(copying||loading)return;
 if(!request.value.trim()){request.setCustomValidity("Informe o que você precisa.");request.reportValidity();request.setCustomValidity("");return}
 if(!grade.value){grade.reportValidity();return}
 if(readyGrade!==grade.value){await loadGrade();if(!failed)status("Base pronta. Clique novamente em Copiar prompt.");return}
 copying=true;buttonState();const q=request.value.trim(),g=grade.value,c=component.value,snapshot=data;
 try{
  const {prompt,result}=engine.makePrompt(cfg,snapshot,q,g,c);
  if(!await copyText(prompt))throw Error("Clipboard");
  if(request.value.trim()!==q||grade.value!==g||component.value!==c){reset();return}
  label.textContent="Prompt copiado!";
  status(result.records.length?`${result.records.length} trechos de referência incluídos. Abra sua IA, cole e envie.`:"Prompt copiado. Nenhum trecho curricular confirmado; abra sua IA, cole e envie.");
 }catch(_){label.textContent="Copiar prompt";status("Não foi possível copiar. Tente novamente ou permita a cópia no navegador.",true)}
 finally{copying=false;buttonState()}
});
if(grade.value)loadGrade();
})();
