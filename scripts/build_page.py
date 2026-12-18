"""Generate the RIA copy-and-open landing page from the public activation message."""
from pathlib import Path
import base64, json

ROOT = Path(__file__).resolve().parents[1]
prompt = (ROOT / "ATIVAR-RIA.md").read_text().split("\n---\n", 1)[1].strip()
icon="data:image/svg+xml;base64,"+base64.b64encode((ROOT/"assets/icon.svg").read_bytes()).decode()
page = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="RIA Educação: inteligência artificial para educadores de Riacho de Santana. Escolha sua plataforma e comece.">
<meta name="theme-color" content="#f4f8f6">
<title>RIA Educação — Inteligência artificial para educadores</title>
<style>
:root{color-scheme:light;--ink:#15394b;--muted:#526973;--line:#d9e6e2;--accent:#197c72;--paper:#f4f8f6}
*{box-sizing:border-box}body{min-height:100vh;margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;display:grid;place-items:center}
main{width:min(100%,550px);padding:36px 24px 32px;text-align:center}.mark{display:block;width:76px;height:76px;margin:0 auto 20px;border-radius:18px;box-shadow:0 10px 26px #164a661b}
h1{font-size:clamp(2.1rem,8vw,3rem);letter-spacing:-.055em;line-height:1.08;margin:0 0 12px}p{margin:0}.lead{font-size:clamp(1rem,4vw,1.2rem);color:var(--muted);max-width:420px;margin:auto}.author{font-size:.89rem;font-weight:650;margin:12px auto 0;line-height:1.45}
.actions{display:grid;gap:12px;margin:12px 0 12px}.copy{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:64px;margin:26px 0 0;border:0;border-radius:14px;background:var(--accent);color:#fff;font:inherit;font-size:1.12rem;font-weight:750;cursor:pointer;box-shadow:0 4px 12px #197c7230;transition:background .15s,transform .15s}.copy:hover{background:#14665d}.copy:active{transform:scale(.99)}.copy:disabled{opacity:.75;cursor:wait}.copy-icon{font-size:1.25rem}.open{display:flex;align-items:center;justify-content:space-between;min-height:62px;gap:10px;border:1px solid var(--line);border-radius:14px;background:#fff;text-decoration:none;color:var(--ink);padding:12px 17px;font-size:1.07rem;font-weight:730;box-shadow:0 2px 5px #15394b08;text-align:left;transition:background .15s,border-color .15s,transform .15s}.open:hover{border-color:var(--accent);background:#eaf4f1;transform:translateY(-1px)}.open:active{transform:translateY(0)}.platform{display:flex;align-items:center;gap:12px}.symbol{display:grid;place-items:center;min-width:38px;width:38px;height:38px;border-radius:10px;background:#e5f1ed;color:#176b5f;font-size:1.15rem;font-weight:800}.gemini .symbol{background:#e9efff;color:#3255ac}.claude .symbol{background:#faebe2;color:#a54c26}.arrow{color:var(--accent);font-size:1.3rem}.help{font-size:.87rem;color:var(--muted);line-height:1.5;margin-top:12px}.notice{margin:10px 0;font-size:.87rem;color:#34535c;min-height:1.4em}.notice.error{color:#a33424}.footer{margin-top:30px;padding-top:18px;border-top:1px solid var(--line);font-size:.78rem;color:var(--muted)}:focus-visible{outline:3px solid #197c72;outline-offset:4px}@media(max-width:380px){main{padding:26px 17px}.open{padding:12px;min-height:60px}.author{font-size:.8rem}}
</style>
</head>
<body><main>
<header><img class="mark" src="__ICON__" alt=""><h1>RIA Educação</h1><p class="lead">A inteligência artificial para educadores de Riacho de Santana.</p><p class="author">Criada por Marcos Adriano Marques Silva<br>Projeto particular para o NAFE</p></header>
<button id="copy" class="copy" type="button"><span class="copy-icon" aria-hidden="true">▣</span><span id="copy-label">Copiar prompt</span></button>
<p id="notice" class="notice" role="status" aria-live="polite">Copie o prompt, abra sua IA, cole e envie.</p>
<nav class="actions" aria-label="Abrir a RIA na inteligência artificial de sua preferência">
<a class="open chatgpt" data-platform="chatgpt" href="https://chatgpt.com/" target="_blank" rel="noopener noreferrer"><span class="platform"><span class="symbol" aria-hidden="true">✳</span><span>Abrir ChatGPT</span></span><span class="arrow" aria-hidden="true">↗</span></a>
<a class="open gemini" data-platform="gemini" href="https://gemini.google.com/app" target="_blank" rel="noopener noreferrer"><span class="platform"><span class="symbol" aria-hidden="true">✦</span><span>Abrir Gemini</span></span><span class="arrow" aria-hidden="true">↗</span></a>
<a class="open claude" data-platform="claude" href="https://claude.ai/new" target="_blank" rel="noopener noreferrer"><span class="platform"><span class="symbol" aria-hidden="true">✺</span><span>Abrir Claude</span></span><span class="arrow" aria-hidden="true">↗</span></a>
</nav>
<p class="help">Sem downloads ou instalação.</p>
<footer class="footer">A RIA é uma inteligência artificial e pode cometer erros. A conferência e o uso das informações fornecidas são de responsabilidade do professor.</footer>
</main>
<script>
"use strict";
const promptText=__PROMPT__;
const notice=document.getElementById("notice"), button=document.getElementById("copy"), label=document.getElementById("copy-label");
async function copyCommand(){
 if(navigator.clipboard && window.isSecureContext){
  try{await navigator.clipboard.writeText(promptText);return true}catch(_){}
 }
 const field=document.createElement("textarea");field.value=promptText;field.setAttribute("readonly","");field.style.cssText="position:fixed;left:0;top:0;opacity:0;pointer-events:none";
 document.body.appendChild(field);field.focus();field.select();field.setSelectionRange(0,field.value.length);
 let ok=false;try{ok=document.execCommand("copy")}catch(_){}field.remove();return ok;
}
button.addEventListener("click",async ()=>{
 if(button.disabled)return;
 button.disabled=true;notice.classList.remove("error");
 try{
  const copied=await copyCommand();
  if(copied){
   label.textContent="Prompt copiado!";
   notice.textContent="Agora abra sua IA, cole o prompt e envie.";
  }else{
   label.textContent="Copiar prompt";
   notice.classList.add("error");
   notice.textContent="Não foi possível copiar. Tente novamente ou permita a cópia no navegador.";
  }
 }catch(_){
  label.textContent="Copiar prompt";notice.classList.add("error");
  notice.textContent="Não foi possível copiar. Tente novamente.";
 }finally{button.disabled=false}
});
</script></body>
</html>'''
# Link destinations and full text are generated from one shared source.
page = page.replace("__ICON__", icon).replace("__PROMPT__",json.dumps(prompt,ensure_ascii=False).replace("</","<\\/"))
(ROOT/"docs/index.html").write_text(page,encoding="utf-8")
print("Página gerada: cópia do prompt e três links diretos.")
