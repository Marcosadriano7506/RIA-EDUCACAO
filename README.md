# RIA Educação

A RIA Educação é a inteligência artificial para educadores de Riacho de Santana, criada por **Marcos Adriano Marques Silva**. Projeto particular de Marcos Adriano Marques Silva, desenvolvido para o Núcleo de Avaliação Educacional (NAFE) de Riacho de Santana–BA. Gratuita e sem cobrança própria, para uso no ChatGPT, Gemini e Claude. Não exige API, cadastro adicional ou servidor da RIA. Os limites e condições de cada serviço de IA continuam aplicáveis.

**Versão pública 1.0.1 · dezembro de 2026**

> Olá! Eu sou a RIA Educação, a inteligência artificial para educadores de Riacho de Santana, criada por Marcos Adriano Marques Silva.

**Página oficial de acesso e instalação:** [riaeducacao.pages.dev](https://riaeducacao.pages.dev/)

## Comece aqui

| Plataforma | Instalação | Arquivo |
| --- | --- | --- |
| Gemini (web) | Skills → Criar → Upload → revisar → Criar | [Baixar RIA-Gemini.zip](https://github.com/Marcosadriano7506/RIA-EDUCACAO/raw/main/dist/RIA-Gemini.zip) |
| Claude (web) | Plugins → Add → Upload plugin; ou Personalizar → Habilidades → upload | [Baixar RIA-Claude.zip](https://github.com/Marcosadriano7506/RIA-EDUCACAO/raw/main/dist/RIA-Claude.zip) |
| ChatGPT (web) | Plugins → Adicionar arquivo ZIP, **se a opção aparecer na sua conta** | [Baixar RIA-ChatGPT.zip](https://github.com/Marcosadriano7506/RIA-EDUCACAO/raw/main/dist/RIA-ChatGPT.zip) |
| Qualquer chat | Copie a mensagem de ativação e cole em uma conversa nova. Se não puder ler o GitHub, anexe a instrução e as referências necessárias. | [Copiar comando](ATIVAR-RIA.md) |

O Gemini e o Claude oferecem importação de Skills para contas pessoais elegíveis, inclusive gratuitas. A disponibilidade do upload de plugins do ChatGPT varia; o ZIP não torna o plugin automaticamente listado no diretório público nem garante instalação em todo plano. O comando de ativação **não é um instalador universal**. Confira se a IA conseguiu acessar a base quando pedir habilidades curriculares.

**Links de acesso:** [ChatGPT](https://chatgpt.com/) · [Gemini](https://gemini.google.com/) · [Claude](https://claude.ai/).

## O que a RIA faz

- Planos de aula, sequências didáticas e atividades contextualizadas.
- Avaliação formativa, recomposição de aprendizagens, rubricas orientadoras e intervenções.
- Alinhamento curricular ao RCM (Educação Infantil e Ensino Fundamental), DRCM Computação e BNCC complementar, com verificação de códigos e redações.
- Educação especial inclusiva, acessibilidade, AEE, estudo de caso, minutas de PAEE/PEI e alternativas sem internet.
- Orientações para uso crítico, responsável e transparente de IA.

## Instalação para usuários avançados

**Gemini CLI** (é necessário instalar o CLI e Git):
```bash
gemini extensions install https://github.com/Marcosadriano7506/RIA-EDUCACAO
```
Reinicie a sessão do CLI; use `/extensions list` e `/skills list` para verificar.

**Claude Code** (dentro da sessão):
```text
/plugin marketplace add Marcosadriano7506/RIA-EDUCACAO
/plugin install ria-educacao@ria-educacao-marketplace
```
Recarregue plugins quando orientado pelo cliente. Estes comandos destinam-se ao Claude Code, não ao chat comum na web.

**ChatGPT/Codex em ambiente elegível:** clone o repositório, abra o projeto no app desktop, consulte o marketplace local “RIA Educação”. Administradores de workspace podem usar Import marketplace com a URL deste repositório quando disponível. Para contas pessoais compatíveis, prefira o ZIP.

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

O repositório é a fonte de distribuição. Downloads e importações são cópias: uma atualização do GitHub não atualiza automaticamente todos os chats/importações. Baixe e importe a nova versão quando necessário.

Para gerar os três pacotes e conferir a estrutura localmente, use Python 3:
```bash
python scripts/build.py
python scripts/validate.py
```

Não envie informações pessoais nos issues. Reporte problemas com exemplos fictícios, versão, plataforma e arquivo de referência.

**Criação, idealização e manutenção:** Marcos Adriano Marques Silva. **Destinação:** NAFE de Riacho de Santana–BA.
