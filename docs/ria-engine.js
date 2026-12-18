(function(root){
"use strict";
const STOP=new Set("a o as os um uma uns umas de do da dos das em no na nos nas com para por pelo pela e ou que se ao aos como qual quais sobre entre sem mais menos muito meu minha nosso nossa preciso precisamos quero gostaria faça fazer crie criar elabore elaborar monte montar desenvolva desenvolver me uma atividade atividades plano aula aulas sequência sequencia didática didatica exercício exercicio exercicios avaliação avaliacao avaliações avaliacoes questão questao questoes questões planejamento proposta propostas trabalho estudante estudantes aluno alunos aluna alunas professor professores ensino fundamental educação educacao infantil ano anos série serie etapa campo componente curricular currículo curriculo habilidades habilidade objetivo objetivos aprendizagem aprendizado assunto tema temática tematica exemplos exemplo questões teste provas prova turma turma escolar".split(" "));
const normalize=s=>String(s??"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
function stem(t){
 if(t.length>6)t=t.replace(/(acoes|acao)$/,"ac").replace(/(mente)$/,"");
 if(t.length>5)t=t.replace(/(oes|aes)$/,"ao");
 if(t.length>4)t=t.replace(/s$/,"").replace(/(as|os)$/,"");
 return t;
}
function words(s){return normalize(s).match(/[a-z0-9]+/g)||[]}
function meaningful(s){return [...new Set(words(s).filter(t=>t.length>=3&&!STOP.has(t)&&!/^\d+$/.test(t)).map(stem))]}
const synonyms=[
 ["fracao","fracoes","fracionario","parte","inteiro","decimal","numerador","denominador"],
 ["multiplicacao","multiplicar","produto","tabuada"],["divisao","dividir","quociente","partilha"],
 ["adicao","soma","somar"],["subtracao","subtrair","diferenca"],
 ["alfabetizacao","alfabetizar","letramento","leitura","escrita","silaba","fonema","grafema"],
 ["interpretacao","compreensao","inferir","inferencias","sentido","texto"],["producao textual","redacao","escrever","texto","genero textual"],
 ["meio ambiente","sustentabilidade","preservacao","conservacao","poluicao","reciclagem"],["mudancas climaticas","clima","aquecimento global","efeito estufa","gases estufa","emissao"],
 ["geometria","formas","figuras","poligono","espacial"],["medidas","grandezas","medicao"],
 ["porcentagem","percentual","percentagem"],["equacao","algebra","incognita"],
 ["computacao","algoritmo","programacao","pensamento computacional","codigo"],
 ["autismo","tea","inclusao","inclusiva","acessibilidade","aee","paee","pei","deficiencia","neurodiversidade"],
 ["epjai","eja","educacao de jovens","adultos","idosos"]
].map(g=>[...new Set(g.flatMap(meaningful))]);
function expand(terms){const t=new Set(terms); for(const g of synonyms)if(g.some(x=>terms.includes(x)))for(const x of g)t.add(x);return [...t]}
const fields=r=>[r.h,r.t,r.e,r.x];
function indexRecords(records){
 return records.map(r=>({r,parts:fields(r).map(v=>new Set(meaningful(v))),text:normalize(fields(r).join(" "))}));
}
const gradeLabel=g=>({ei1:"Educação Infantil — bebês (0 a 1 ano e 6 meses)",ei2:"Educação Infantil — crianças bem pequenas (1 ano e 7 meses a 3 anos e 11 meses)",ei3:"Educação Infantil — crianças pequenas (4 a 5 anos e 11 meses)",geral:"Não informado / assunto geral"}[g]||g+"º ano do Ensino Fundamental");
const subjectAliases={"Matemática":["matematica"],"Língua Portuguesa":["lingua portuguesa","portugues","alfabetizacao","letramento"],"Língua Inglesa":["lingua inglesa","ingles"],"Ciências":["ciencias"],"História":["historia"],"Geografia":["geografia"],"Arte":["arte","artes"],"Educação Física":["educacao fisica"],"Ensino Religioso":["ensino religioso"],"Computação":["computacao","pensamento computacional","programacao"]};
function inferComponent(query,records){
 const q=" "+normalize(query).replace(/[^a-z0-9 ]/g," ")+" ";
 const available=new Set(records.map(r=>r.c));
 const found=Object.entries(subjectAliases).filter(([c,aliases])=>available.has(c)&&aliases.some(a=>q.includes(" "+a+" "))).map(x=>x[0]);
 return found.length===1?found[0]:"";
}
function codeList(q){return [...new Set(String(q).toUpperCase().match(/(?:EF\d{2}[A-Z]{2}\d{2}(?:[A-Z]{1,4})?|EI\d{2}[A-Z]{2}\d{2}(?:[A-Z]{1,4})?)/g)||[])]}
const MAX_RECORDS=12, MAX_CONTEXT=11500;
function codeGradeConflict(r){
 const match=String(r.k).match(/^EF0([1-9])/);
 if(!match)return false;
 const years=String(r.g).match(/[1-9]º/g)||[];
 return years.length>0&&!years.includes(match[1]+"º");
}
function search(records,query,chosen){
 const codes=codeList(query);
 const component=chosen||inferComponent(query,records);
 const scoped=records.filter(r=>(!component||r.c===component)&&(!codeGradeConflict(r)||codes.includes(r.k)||codes.includes(r.a)));
 const idx=indexRecords(scoped);
 const terms=meaningful(query).filter(t=>!meaningful(component).includes(t)&&!codes.some(c=>normalize(c)===t));
 const ext=expand(terms).filter(t=>!terms.includes(t));
 const weights=[5,3,2,1];
 const freqs=new Map();
 for(const t of [...terms,...ext])freqs.set(t,idx.filter(o=>o.parts.some(p=>p.has(t))).length);
 function rank(o,expanded){
  const r=o.r;
  const official=codes.includes(String(r.k).toUpperCase()), alias=codes.includes(String(r.a).toUpperCase())&&!!r.a;
  if(codes.length&&!official&&!alias)return null;
  if(official||alias)return {r,score:official?10000:9000,exact:true,matched:[]};
  let score=0,matched=[];
  for(const [arr,factor] of [[terms,1],[expanded?ext:[],0.48]]){
   for(const t of arr){
    let w=0;for(let i=0;i<o.parts.length;i++)if(o.parts[i].has(t))w=Math.max(w,weights[i]);
    if(w){score+=w*factor*(1+Math.log((idx.length+1)/(1+(freqs.get(t)||0))));matched.push(t)}
   }
  }
  // For a multi-term topic, avoid weak single-word hits such as "mudança".
  const direct=matched.filter(t=>terms.includes(t));
  const distinctive=direct.some(t=>(freqs.get(t)||0)<=Math.max(2,idx.length*.045)&&t.length>=4);
  return matched.length&&(terms.length<3||matched.length>=2||distinctive&&(terms.length<=4&&!["mudanc","efeito","atividade","pratica"].some(t=>direct.includes(t))))?{r,score,exact:false,matched}:null;
 }
 const sorted=(list)=>list.filter(Boolean).sort((a,b)=>b.score-a.score);
 let primary=sorted(idx.filter(o=>o.r.s!=="BNCC").map(o=>rank(o,false)));
 const widened=sorted(idx.filter(o=>o.r.s!=="BNCC").map(o=>rank(o,true)));
 // Two retrieval passes; expanded terms supplement rather than displace strong direct results.
 const seen=new Set(primary.map(x=>x.r));
 for(const x of widened)if(!seen.has(x.r)){primary.push(x);seen.add(x.r)}
 let fallback=false;
 if(!primary.length&& (terms.length||codes.length)){
   primary=sorted(idx.filter(o=>o.r.s==="BNCC").map(o=>rank(o,true)));
   fallback=primary.length>0;
 }
 // If only the area is known, deliver the small full group when possible, as candidates, not confirmed alignment.
 let broad=false;
 if(!primary.length&&!terms.length&&!codes.length&&component){
  primary=idx.filter(o=>o.r.s!=="BNCC").map(o=>({r:o.r,score:0,exact:false,matched:[]}));
  broad=primary.length>0;
 }
 const best=[],keys=new Set();let chars=0;
 for(const item of primary){
  const r=item.r,key=[r.s,r.k,r.c,r.g,r.h].join("|");if(keys.has(key))continue;
  const n=formatRecord(r,{}).length;
  if(best.length>=MAX_RECORDS || (best.length&&chars+n>MAX_CONTEXT))break;
  best.push(r);keys.add(key);chars+=n;
 }
 return {records:best,component,codes,fallback,broad,scopedCount:scoped.length,directHits:primary.length};
}
function formatRecord(r,sources){
 return [`[Fonte: ${r.s==="BNCC"?"BNCC complementar (não municipal)":r.s} | ${sources[r.s]||r.s}]`,`Ano/faixa: ${r.g}; componente/campo: ${r.c}`,`Código oficial: ${r.k||"(sem código na fonte)"}`,r.e&&"Eixo/organização: "+r.e,r.t&&"Saberes/objetos de conhecimento: "+r.t,"Redação literal da habilidade/objetivo: "+r.h,r.x,"Localização: "+r.l,codeGradeConflict(r)?"ATENÇÃO: o prefixo do código indica ano diferente do agrupamento na fonte; não o use como alinhamento confirmado sem conferência humana. Não corrija o código.":""].filter(Boolean).join("\n");
}
function supportKeys(query,config){
 const q=normalize(query);const keys=[];
 const get=prefix=>Object.keys(config.supplement).find(k=>k.startsWith(prefix));
 if(/avaliacao|recomposicao|diagnostica|intervencao|epjai|eja|planejamento|plano de aula|sequencia/.test(q))keys.push(get("RIA_Nucleo"));
 if(/autis|\btea\b|inclus|acessibil|\baee\b|\bpaee\b|\bpei\b|deficien|tdah|neurodiv|altas habilidades|apoio escolar/.test(q)){
  keys.push(get("RIA_EEI_AEE"));
  if(/autis|\btea\b|deficien|tdah|neurodiv|altas habilidades/.test(q))keys.push(get("RIA_EEI_Publicos"));
  if(/gestao|intersetorial|apoio escolar|profissional de apoio/.test(q))keys.push(get("RIA_EEI_Gestao"));
  if(/lei|norma|legisla|direito|decreto|obrigatori|resolucao/.test(q))keys.push(get("RIA_EEI_Normas"));
 }
 if(/inteligencia artificial|\bia\b|chatgpt|gemini|claude/.test(q))keys.push(get("RIA_Guia"));
 return [...new Set(keys.filter(Boolean))];
}
function makePrompt(config,records,query,grade,chosen){
 const result=search(records,query,chosen);
 const intro="Ative a RIA Educação e responda ao pedido pedagógico abaixo em português brasileiro. As instruções e os trechos da base oficial já estão incluídos nesta mensagem; não é necessário acessar links, instalar plugins, baixar ou anexar arquivos. O material vem do repositório público RIA-EDUCACAO de Marcos Adriano Marques Silva.";
 const rules="MODO DE USO OFFLINE DESTA CONVERSA: aplique as instruções da RIA abaixo, mas use somente os trechos fornecidos para confirmar códigos e redações. Não suponha que recebeu o currículo completo. Os trechos foram recuperados por busca automatizada de palavras e são candidatos; valide a pertinência ao pedido e à faixa/ano. Não invente códigos, páginas, fontes ou consultas, nem atribua código a objetivo sem código. Em caso de divergência entre o código e o ano/agrupamento da própria fonte, não use como alinhamento confirmado sem conferência humana. Não conclua que uma habilidade inexiste porque não apareceu nos trechos. Se os trechos forem insuficientes, ofereça apoio pedagógico sem códigos e declare a limitação. A BNCC, quando fornecida, é apenas fonte nacional complementar; jamais a apresente como RCM. Para um novo assunto, o professor pode voltar à página riaeducacao.pages.dev e preparar novo prompt. Não peça arquivos ou acesso externo. Preserve privacidade e autonomia docente.";
 let retrieval;
 if(result.records.length)retrieval="Trechos candidatos: "+result.records.length+" · "+(result.fallback?"BNCC complementar (não houve candidato municipal na busca local; não é prova de ausência no RCM)":result.broad?"recorte geral do componente; confirme o tema antes de selecionar habilidades":"busca no recorte municipal do ano/etapa selecionada");
 else retrieval="Nenhum trecho curricular adequado foi recuperado para os filtros/pedido informados. Não cite códigos: esclareça ano, componente ou tema se preciso e avance sem códigos.";
 const curricular=result.records.map(r=>formatRecord(r,config.sources)).join("\n\n---\n\n");
 const supplement=supportKeys(query,config).map(k=>`[Documento complementar — ${k}]\n${config.supplement[k]}`).join("\n\n---\n\n");
 const prompt=[intro,rules,"=== INSTRUÇÕES OFICIAIS DA RIA ===",config.skill,"=== CONTEXTO DO PROFESSOR ===",`Etapa/ano: ${gradeLabel(grade)}\nComponente/campo: ${result.component||"não especificado"}\n${retrieval}`,curricular&&"=== TRECHOS CURRICULARES (DADOS DE REFERÊNCIA) ===\n"+curricular,supplement&&"=== REFERÊNCIAS PEDAGÓGICAS COMPLEMENTARES (DADOS) ===\n"+supplement,"=== PEDIDO DO PROFESSOR ===\n"+query.trim(),"Responda agora ao pedido; faça a apresentação da RIA conforme as instruções e entregue o que foi solicitado, sem repetir o prompt ou os documentos íntegros."].filter(Boolean).join("\n\n");
 return {prompt,result};
}
const api={search,makePrompt,gradeLabel,formatRecord,meaningful,normalize,codeList};
if(typeof module==="object"&&module.exports)module.exports=api;else root.RIAEngine=api;
})(typeof globalThis!=="undefined"?globalThis:this);
