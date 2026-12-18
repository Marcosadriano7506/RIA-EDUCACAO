"""Generate the one-click RIA landing page from the public activation message."""
from pathlib import Path
from urllib.parse import quote
import base64, json, html

ROOT = Path(__file__).resolve().parents[1]
prompt = (ROOT / "ATIVAR-RIA.md").read_text().split("\n---\n", 1)[1].strip()
encoded=quote(prompt,safe="")
gpt="https://chatgpt.com/?q="+encoded
claude="https://claude.ai/new?q="+encoded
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
.actions{display:grid;gap:12px;margin:32px 0 12px}.open{display:flex;align-items:center;justify-content:space-between;min-height:62px;gap:10px;border:1px solid var(--line);border-radius:14px;background:#fff;text-decoration:none;color:var(--ink);padding:12px 17px;font-size:1.07rem;font-weight:730;box-shadow:0 2px 5px #15394b08;text-align:left;transition:background .15s,border-color .15s,transform .15s}.open:hover{border-color:var(--accent);background:#eaf4f1;transform:translateY(-1px)}.open:active{transform:translateY(0)}.platform{display:flex;align-items:center;gap:12px}.symbol{display:grid;place-items:center;min-width:38px;width:38px;height:38px;border-radius:10px;background:#e5f1ed;color:#176b5f;font-size:1.15rem;font-weight:800}.gemini .symbol{background:#e9efff;color:#3255ac}.claude .symbol{background:#faebe2;color:#a54c26}.arrow{color:var(--accent);font-size:1.3rem}.help{font-size:.87rem;color:var(--muted);line-height:1.5;margin-top:12px}.hint{display:block;font-size:.78rem;font-weight:500;color:var(--muted)}.notice{margin-top:18px;font-size:.86rem;color:#34535c}.notice:empty{display:none}.fallback{margin-top:18px;text-align:left;background:#fff;border:1px solid var(--line);padding:16px;border-radius:12px}.fallback textarea{display:block;width:100%;resize:vertical;min-height:100px;padding:10px;font:inherit;border:1px solid var(--line);border-radius:8px;margin:10px 0}.fallback a{color:var(--accent);font-weight:650}.footer{margin-top:30px;padding-top:18px;border-top:1px solid var(--line);font-size:.78rem;color:var(--muted)}:focus-visible{outline:3px solid #197c72;outline-offset:4px}@media(max-width:380px){main{padding:26px 17px}.open{padding:12px;min-height:60px}.author{font-size:.8rem}}
</style>
</head>
<body><main>
<header><img class="mark" src="__ICON__" alt=""><h1>RIA Educação</h1><p class="lead">A inteligência artificial para educadores de Riacho de Santana.</p><p class="author">Criada por Marcos Adriano Marques Silva<br>Projeto particular para o NAFE</p></header>
<nav class="actions" aria-label="Abrir a RIA na inteligência artificial de sua preferência">
<a class="open chatgpt" data-platform="chatgpt" href="__GPT__"><span class="platform"><span class="symbol" aria-hidden="true">✳</span><span>Abrir ChatGPT</span></span><span class="arrow" aria-hidden="true">↗</span></a>
<a class="open gemini" data-platform="gemini" href="https://gemini.google.com/app"><span class="platform"><span class="symbol" aria-hidden="true">✦</span><span>Abrir Gemini<span class="hint">Comando copiado para colar e enviar</span></span></span><span class="arrow" aria-hidden="true">↗</span></a>
<a class="open claude" data-platform="claude" href="__CLAUDE__"><span class="platform"><span class="symbol" aria-hidden="true">✺</span><span>Abrir Claude</span></span><span class="arrow" aria-hidden="true">↗</span></a>
</nav>
<p class="help">Escolha sua IA e envie o comando. Se o texto não aparecer, cole a mensagem copiada. Sem downloads ou instalação.</p>
<p id="notice" class="notice" role="status" aria-live="polite"></p>
<section class="fallback" id="fallback" hidden><p>O navegador não permitiu a cópia automática. Copie a mensagem e abra a plataforma.</p><textarea id="manual" readonly aria-label="Comando de ativação da RIA"></textarea><a id="continue" href="https://gemini.google.com/app">Abrir a plataforma</a></section>
<footer class="footer">A RIA é uma inteligência artificial e pode cometer erros. A conferência e o uso das informações fornecidas são de responsabilidade do professor.</footer>
</main>
<script>
"use strict";
const promptText=__PROMPT__;
const notice=document.getElementById("notice"), fallback=document.getElementById("fallback"), manual=document.getElementById("manual"), proceed=document.getElementById("continue");
let opening=false;
async function copyCommand(){
 if(navigator.clipboard && window.isSecureContext){
  try{await navigator.clipboard.writeText(promptText);return true}catch(_){}
 }
 const field=document.createElement("textarea");field.value=promptText;field.setAttribute("readonly","");field.style.cssText="position:fixed;left:0;top:0;opacity:0;pointer-events:none";
 document.body.appendChild(field);field.focus();field.select();field.setSelectionRange(0,field.value.length);
 let ok=false;try{ok=document.execCommand("copy")}catch(_){}field.remove();return ok;
}
for(const link of document.querySelectorAll("[data-platform]")){
 link.addEventListener("click",async event=>{
  if(event.button!==0||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
  event.preventDefault();if(opening)return;opening=true;fallback.hidden=true;
  notice.textContent="Preparando a RIA…";
  const copied=await copyCommand();
  if(!copied && link.dataset.platform==="gemini"){
   opening=false;notice.textContent="";manual.value=promptText;proceed.href=link.href;fallback.hidden=false;manual.focus();manual.select();return;
  }
  notice.textContent=copied?"Comando pronto. Abrindo a inteligência artificial…":"Abrindo a inteligência artificial…";
  window.location.assign(link.href);
 });
}
</script></body>
</html>'''
# Link destinations and full text are generated from one shared source.
page = page.replace("__ICON__", icon).replace("__GPT__",html.escape(gpt,quote=True)).replace("__CLAUDE__",html.escape(claude,quote=True)).replace("__PROMPT__",json.dumps(prompt,ensure_ascii=False).replace("</","<\\/"))
(ROOT/"docs/index.html").write_text(page,encoding="utf-8")
assert len(gpt)<4000 and len(claude)<4000
print("Página gerada; links:",len(gpt),len(claude),"caracteres")
