# RIA Educação

A RIA Educação é a inteligência artificial para educadores de Riacho de Santana, criada por **Marcos Adriano Marques Silva**. Projeto particular de Marcos Adriano Marques Silva, desenvolvido para o Núcleo de Avaliação Educacional (NAFE) de Riacho de Santana–BA. Gratuita e sem cobrança própria, para uso no ChatGPT, Gemini e Claude. Não exige API, cadastro adicional ou servidor da RIA. Os limites e condições de cada serviço de IA continuam aplicáveis.

**Versão pública 1.0.2 · dezembro de 2026**

> Olá! Eu sou a RIA Educação, a inteligência artificial para educadores de Riacho de Santana, criada por Marcos Adriano Marques Silva.

**Página oficial de acesso:** [riaeducacao.pages.dev](https://riaeducacao.pages.dev/)

## Comece aqui

1. Abra a página oficial e descreva o pedido pedagógico.
2. Selecione a etapa ou ano escolar e, se quiser, o componente ou campo de experiência. Clique em **Copiar prompt**.
3. Clique em **Abrir ChatGPT**, **Abrir Gemini** ou **Abrir Claude**, cole o prompt e envie.

A página prepara um comando autocontido: inclui as instruções oficiais da RIA, o pedido do professor e até 12 trechos de referência recuperados da base curricular. O índice por etapa e ano é gerado a partir das fontes deste repositório e publicado junto à página na Cloudflare. A consulta ao recorte público ocorre no navegador, sem API, login adicional, anexos ou instalações. A IA não precisa acessar o GitHub para interpretar o comando.

A busca local é lexical, com expansão de termos e filtros. Os trechos são candidatos, não confirmação automática de alinhamento. Se não forem suficientes, não invente códigos. A BNCC é somente complemento. A ativação ocorre nesta conversa, não é instalação permanente; para novo assunto que exija outras habilidades, volte à página e prepare outro pedido.

[Como ativar a RIA](ATIVAR-RIA.md)

## O que a RIA faz

- Planos de aula, sequências didáticas e atividades contextualizadas.
- Avaliação formativa, recomposição de aprendizagens, rubricas orientadoras e intervenções.
- Alinhamento curricular ao RCM (Educação Infantil e Ensino Fundamental), DRCM Computação e BNCC complementar, com verificação de códigos e redações.
- Educação especial inclusiva, acessibilidade, AEE, estudo de caso, minutas de PAEE/PEI e alternativas sem internet.
- Orientações para uso crítico, responsável e transparente de IA.

## Distribuição técnica

A página é a forma recomendada para educadores. Os manifestos e pacotes mantidos no repositório destinam-se à compatibilidade técnica e não são necessários para utilizar a RIA pela página.

## Base pedagógica e fontes

- [Skill principal](skills/ria-educacao/SKILL.md) e [referências curriculares](skills/ria-educacao/references).
- A base municipal contém os recortes RCM e DRCM fornecidos na RIA original; os códigos e as redações foram preservados. A BNCC é fonte nacional complementar, não currículo municipal.
- Os arquivos técnicos de EEI e do Guia de IA da edição pública contêm índices e orientações, e apontam para documentos originais. Não foram redistribuídos os apêndices integrais dos cadernos nem o guia integral, cuja autorização precisa ser confirmada. A consulta aos originais é necessária para páginas, citações literais e regras atualizadas.
- A curadoria normativa original é de setembro de 2026: confira alterações posteriores em fontes oficiais.
- A RIA é apoio pedagógico; não representa a Secretaria, o professor ou qualquer autoridade. Em outros municípios, não trate o RCM de Riacho de Santana como regra local.

[Proveniência, limites e direitos dos documentos](FONTES.md) · [Política de privacidade](PRIVACIDADE.md).

## Privacidade e responsabilidade

Não envie dados pessoais identificáveis de estudantes, responsáveis ou profissionais, laudos, fotos ou listas nominais. Use exemplos fictícios ou anonimizados. A RIA não toma decisões automatizadas, atribui notas ou diagnósticos.

A RIA é uma inteligência artificial e pode cometer erros. A conferência e o uso das informações fornecidas são de responsabilidade do professor.

## Atualização e contribuição

O repositório é a fonte de instruções e referências. A página de acesso é publicada no Cloudflare Pages; novas conversas consultam a versão pública disponível, conforme os recursos da plataforma.

Para mantenedores, os comandos de geração dos artefatos técnicos e validação são:
```bash
python scripts/build.py
python scripts/build_page.py
python scripts/validate.py
```

Não envie informações pessoais nos issues. Reporte problemas com exemplos fictícios, versão, plataforma e arquivo de referência.

**Criação, idealização e manutenção:** Marcos Adriano Marques Silva. **Destinação:** NAFE de Riacho de Santana–BA.
