const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const base=path.join(__dirname,"..","docs");
require(path.join(base,"ria-config.js"));
const E=require(path.join(base,"ria-engine.js")),cfg=global.RIA_CONFIG;
const get=g=>g==="geral"?[]:cfg.index[g].files.flatMap(f=>JSON.parse(fs.readFileSync(path.join(base,"data",f))));
function run(grade,comp,query){return E.makePrompt(cfg,get(grade),query,grade,comp)}
let n=0;
function test(name,fn){fn();n++;console.log("OK",name)}
test("5º ano — frações e redação literal",{run:0}.run===0?()=>{
 const x=run("5","Matemática","Crie um plano de aula sobre frações com atividades práticas");
 assert(x.result.records.length>0);assert(x.result.records.some(r=>r.k==="EF05MA03"));assert(x.result.records.every(r=>r.c==="Matemática"&&!/^EF06/.test(r.k)));assert(x.prompt.includes("Identificar e representar frações (menores e maiores que a unidade)"));assert(x.prompt.includes("Marcos Adriano Marques Silva"));assert(x.prompt.includes("Não suponha que recebeu o currículo completo"));
}:()=>{});
test("busca por código exato",()=>{const x=run("5","Matemática","EF05MA03");assert.deepEqual(x.result.records.map(r=>r.k),["EF05MA03"])});
test("código de outro ano não inventado",()=>{const x=run("5","Matemática","EF09MA01");assert.equal(x.result.records.length,0);assert(x.prompt.includes("Não cite códigos"))});
test("divergência de ano na fonte explicitada",()=>{const x=run("5","Matemática","EF06MA07");assert(x.result.records.some(r=>r.k==="EF06MA07"));assert(x.prompt.includes("prefixo do código indica ano diferente"))});
test("Educação Infantil: numeração e faixa",()=>{const x=run("ei3","","Atividade de contagem e números");assert(x.result.records.some(r=>r.k==="EI03ET07"));assert(x.result.records.every(r=>r.s!=="RCM-EI"||r.g==="4 anos a 5 anos e 11 meses"))});
test("DRCM Computação separado",()=>{const x=run("6","Computação","atividade sobre algoritmos");assert(x.result.records.length);assert(x.result.records.every(r=>r.s==="DRCM"));assert(x.prompt.includes("RIA_DRCM_Computacao_v2.md"))});
test("objetivos DRCM EI sem atribuir código",()=>{const x=run("ei2","Computação","atividade sobre algoritmos");assert(x.result.records.every(r=>r.k===""));});
test("inferência de componente e seleção literal",()=>{const x=run("3","","Atividade de leitura para alfabetização");assert.equal(x.result.component,"Língua Portuguesa");assert(x.result.records.length);assert(x.result.records.every(r=>r.c==="Língua Portuguesa"))});
test("educação inclusiva com referências pertinentes",()=>{const x=run("3","Língua Portuguesa","Adaptação de atividade de leitura para aluno com autismo");assert(x.prompt.includes("RIA_EEI_AEE_Planejamento_e_Acessibilidade_v1.md"));assert(x.prompt.includes("RIA_EEI_Publicos_Etapas_e_Apoios_v1.md"));assert(x.prompt.includes("privacidade"))});
test("consulta geral sem códigos",()=>{const x=run("geral","","Como elaborar um PAEE?");assert.equal(x.result.records.length,0);assert(x.prompt.includes("RIA_EEI_AEE_Planejamento_e_Acessibilidade_v1.md"));assert(x.prompt.includes("Nenhum trecho curricular adequado"))});
test("termo inexistente não retorna habilidade arbitrária",()=>{const x=run("5","Matemática","zzzz kkkk");assert.equal(x.result.records.length,0);assert(!x.result.fallback)});
test("BNCC fallback rotulada, sem municipalização",()=>{const rows=get("8");const bn=rows.find(r=>r.s==="BNCC"&&!rows.some(a=>a.s!=="BNCC"&&(a.k===r.k||a.a===r.k)));assert(bn);const x=run("8",bn.c,bn.k);assert(x.result.fallback);assert(x.prompt.includes("BNCC complementar (não municipal)"))});
test("cada uma das 12 etapas carregável",()=>{for(const g of Object.keys(cfg.index)){const rows=get(g);assert.equal(rows.length,cfg.index[g].records);assert(rows.every(r=>r.h&&r.l&&r.s))}});
test("limite de trechos e independência de navegação",()=>{for(const g of Object.keys(cfg.index)){const c=cfg.index[g].components[0];const x=run(g,c,"Plano de aula");assert(x.result.records.length<=12);assert(x.prompt.includes("não é necessário acessar links"));assert(x.prompt.includes("=== PEDIDO DO PROFESSOR ==="))}});
console.log(n+" testes concluídos");
