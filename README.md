# RIA Educação

A RIA Educação é a inteligência artificial para educadores de Riacho de Santana, criada por **Marcos Adriano Marques Silva**. Projeto particular de Marcos Adriano Marques Silva, desenvolvido para o Núcleo de Avaliação Educacional (NAFE) de Riacho de Santana–BA. Gratuita e sem cobrança própria, para uso no ChatGPT, Gemini e Claude. Não exige API, cadastro adicional ou servidor da RIA. Os limites e condições de cada serviço de IA continuam aplicáveis.

**Versão pública 1.0.2 · dezembro de 2026**

> Olá! Eu sou a RIA Educação, a inteligência artificial para educadores de Riacho de Santana, criada por Marcos Adriano Marques Silva.

**Página oficial de acesso:** [riaeducacao.pages.dev](https://riaeducacao.pages.dev/)

## Comece aqui

1. Abra a página oficial e clique em **Copiar prompt**.
2. Clique no botão da inteligência artificial de sua preferência: **ChatGPT, Gemini ou Claude**.
3. Cole o prompt na conversa e envie.

O mesmo procedimento funciona nas três plataformas. Não é necessário baixar arquivos da RIA, anexar documentos nem instalar plugins.

O prompt de ativação contém apenas a solicitação de leitura do arquivo oficial; a identidade, a apresentação e as regras pedagógicas estão centralizadas no [SKILL.md](skills/ria-educacao/SKILL.md) no GitHub. A ativação ocorre nesta conversa; não é uma instalação permanente. A IA consulta o repositório público quando consegue acessá-lo. Se não puder ler a base curricular, deve informar a limitação e oferecer apoio sem códigos, sem pedir downloads.

[Mensagem de ativação](ATIVAR-RIA.md)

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
