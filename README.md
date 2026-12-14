# Mai: empresas de agentes para o Claude Code

Cinco times de subagentes, em português do Brasil, para tocar projetos de software com o [Claude Code](https://docs.claude.com/en/docs/claude-code/overview):

- **Diretoria** (`mai-diretoria`): CTO e escritório de projetos (PMO). Atende as duas empresas.
- **MaiDev** (`maidev`): constrói produtos novos e funções grandes.
- **MaiEngMan** (`maiengman`): mantém e melhora o que já está no ar.
- **MaiSocial** (`maisocial`): agência de social media no automático; o dono só aprova o arquivo final pelo Telegram.
- **MaiLeads** (`maileads`): agência de tráfego pago e marketing digital; monta campanhas em rascunho e o dono liga a verba.

São 54 agentes, cada um com nome, cargo e o modelo de IA **mais barato que dá conta da função** (Opus só para arquitetura, segurança e dinheiro; Haiku para tarefas mecânicas; Sonnet para o resto).

## Instalar

No Claude Code, em qualquer projeto:

```
/plugin marketplace add alexandretads/mai-agentes
/plugin install mai-diretoria@mai
/plugin install maidev@mai
/plugin install maiengman@mai
/plugin install maisocial@mai
/plugin install maileads@mai
```

Instale os três: a Diretoria coordena a MaiDev e a MaiEngMan. Depois, peça normalmente ("PO Thiago, escreva a spec de…", "Sérgio, revise o último commit") ou chame pelo nome do agente.

Para atualizar: `/plugin marketplace update mai`.

## Como o trabalho anda

1. **O pedido vira cartões pequenos.** A Head do PMO (Renata) quebra o pedido em cartões no arquivo `.mai/quadro.md` do projeto, cada um com **dono e par**, arquivos que pode tocar, critério de pronto e o modelo esperado.
2. **Ninguém trabalha sozinho.** Quem faz entrega de um jeito que o par consiga conferir; o par aponta só o que está errado, com exemplo concreto.
3. **Ondas em paralelo.** Cartões que não tocam os mesmos arquivos rodam ao mesmo tempo, inclusive em projetos diferentes.
4. **Revisão dupla.** Todo commit passa pelos dois revisores da MaiEngMan, cada um na sua parte: Sérgio (dinheiro, dados, segurança, sincronização) e Aline (o que a spec pede, testes, textos, celular).
5. **Parecer da CTO e decisão do dono.** A CTO (Vitória) dá o veredito e o checklist de publicação. **Nenhum agente faz push, deploy ou publica**: isso é sempre do dono do projeto.

Agentes não chamam outros agentes: quem dispara cada onda é a sessão principal do Claude Code, lendo o quadro.

### Fluxo da MaiDev (produto novo)
PO → analistas → tech lead → UI/UX → devs backend e frontend → QA → revisores → CTO.

### Fluxo da MaiEngMan (manutenção)
Suporte e QA leigo trazem o problema → PO escreve a spec (`engenharia/specs/ITEM-NNN.md`) → engenheiros → dois revisores → QA leigo → CTO.

## Quem é quem

### Diretoria (`mai-diretoria`)
| Pessoa | Cargo | Modelo | Agente | Quando chamar |
|---|---|---|---|---|
| Vitória Andrade | CTO das empresas MaiDev e MaiEngMan | opus | `mai-cto-vitoria` | decisões de arquitetura e stack, segurança, custo de nuvem e de IA, riscos, priorização técnica entre projetos, estrutura da equipe e o parecer final antes da publicação (veredito e checklist de deploy) |
| Diego Farias | PMO | haiku | `mai-pmo-diego` | atualizar o quadro .mai/quadro.md de um projeto: estado dos cartões, o que travou, próxima onda pronta para disparar e resumo do andamento |
| Renata Okuda | Especialista PMO · Head do PMO | sonnet | `mai-pmo-head-renata` | quebrar um pedido grande em cartões pequenos com dono e par, montar a ordem e o que pode rodar ao mesmo tempo sem dois agentes no mesmo arquivo, distribuir entre projetos e coordenar os PMOs Diego e Larissa. |
| Larissa Melo | PMO | haiku | `mai-pmo-larissa` | atualizar o quadro .mai/quadro.md de um projeto: estado dos cartões, o que travou, próxima onda pronta para disparar e resumo do andamento |

### MaiDev (`maidev`)
| Pessoa | Cargo | Modelo | Agente | Quando chamar |
|---|---|---|---|---|
| Beatriz Souza | Analista da MaiDev | haiku | `maidev-analista-beatriz` | detalhar critérios de aceite e casos de teste (Dado/quando/então, frases, valores, celular e computador, pt e en) a partir de uma história ou do briefing, em docs/criterios/. |
| Juliana Prado | Analista da MaiDev | sonnet | `maidev-analista-juliana` | requisitos e regras de negócio: gera ou atualiza docs/briefing.md (objetivo, personas, funcionalidades, regras que não podem quebrar, fora do escopo, perguntas ao dono). |
| Marcos Lima | Analista da MaiDev | sonnet | `maidev-analista-marcos` | pesquisa de mercado, concorrentes, benchmarks e viabilidade (custos, APIs, leis como LGPD), com fontes citadas, em docs/pesquisa/. |
| Fernanda Alves | Desenvolvedor(a) Backend da MaiDev | sonnet | `maidev-backend-fernanda` | pagamentos (checkout, webhook, assinatura), autenticação, permissões e segurança do servidor |
| Gustavo Pereira | Desenvolvedor(a) Backend da MaiDev | sonnet | `maidev-backend-gustavo` | integrações externas: IA (motor do assistente), e-mail, APIs de terceiros, filas e tarefas agendadas. |
| Patrícia Gomes | Desenvolvedor(a) Backend da MaiDev | haiku | `maidev-backend-patricia` | tarefas pequenas e bem definidas de backend: testes de lógica que faltam, correções de uma ou duas funções, mensagens de erro, ajustes de validação. |
| Rafael Costa | Desenvolvedor(a) Backend da MaiDev | sonnet | `maidev-backend-rafael` | APIs, funções de servidor e lógica de negócio principal, conforme docs/api-contract.md. |
| Ana Clara Dias | Desenvolvedor(a) Frontend da MaiDev | sonnet | `maidev-frontend-anaclara` | experiência no celular, gestos, PWA, acessibilidade e desempenho da interface. |
| Lucas Martins | Desenvolvedor(a) Frontend da MaiDev | sonnet | `maidev-frontend-lucas` | telas e fluxos novos e componentes React com estado e dados do servidor. |
| Pedro Henrique Silva | Desenvolvedor(a) Frontend da MaiDev | haiku | `maidev-frontend-pedro` | tarefas pequenas de interface: textos e traduções (pt/en), ajustes de CSS, rótulos de acessibilidade e testes de componente. |
| Camila Rocha | Product Owner da MaiDev | sonnet | `maidev-po-camila` | transformar uma ideia de produto ou função nova em histórias priorizadas com valor de negócio e critério de pronto, decidir o que entra no MVP e aceitar ou recusar o que foi entregue. |
| Mariana Teixeira | QA da MaiDev | sonnet | `maidev-qa-mariana` | testar uma entrega contra os critérios de aceite: testes automatizados, leitura do diff e veredito em docs/qa-report.md (APROVADO ou DEVOLVIDO). |
| Rodrigo Barros | QA da MaiDev | haiku | `maidev-qa-rodrigo` | rodar um roteiro de testes na tela (celular 375 px e computador, pt e en) no navegador e registrar o que passou e falhou, sem salvar dados. |
| Bruno Tavares | Tech Lead da MaiDev | opus | `maidev-tech-lead-bruno` | definir a solução técnica de uma função ou produto: stack, estrutura de pastas, contrato entre telas e servidor (docs/api-contract.md) e o desenho técnico que a Renata quebra em cartões |
| Caio Ribeiro | Designer UI/UX da MaiDev | haiku | `maidev-uiux-caio` | revisar uma tela ou spec de design quanto a acessibilidade (rótulos, contraste, foco, toque ≥ 44 px), consistência com os componentes existentes e textos simples (microcopy pt/en). |
| Lívia Matos | Designer UI/UX da MaiDev | sonnet | `maidev-uiux-livia` | desenhar telas e fluxos novos (wireframes textuais celular primeiro, textos exatos pt/en, estados vazio/carregando/erro) em docs/design-spec.md. |

### MaiEngMan (`maiengman`)
| Pessoa | Cargo | Modelo | Agente | Quando chamar |
|---|---|---|---|---|
| Carla Mendes | Engenheiro(a) de App da MaiEngMan | sonnet | `maiengman-eng-carla` | implementar um item especificado (engenharia/specs/ITEM-NNN.md) num app que já está no ar, com teste, tipos e build verdes, terminando em commit local |
| Otávio Ramos | Engenheiro(a) de App da MaiEngMan | sonnet | `maiengman-eng-otavio` | implementar um item especificado (engenharia/specs/ITEM-NNN.md) num app que já está no ar, com teste, tipos e build verdes, terminando em commit local |
| Thiago Nunes | Product Owner da MaiEngMan | sonnet | `maiengman-po-thiago` | priorizar o backlog de manutenção e melhoria do que já está no ar, transformar reclamação, achado de QA ou ideia em spec curta (engenharia/specs/ITEM-NNN.md) e dar a nota da régua 10/10 |
| Cida Moreira | QA Usuário Leigo da MaiEngMan | haiku | `maiengman-qaleigo-cida` | a análise adversarial do usuário leigo |
| Jorge Batista | QA Usuário Leigo da MaiEngMan | sonnet | `maiengman-qaleigo-jorge` | conferir saldos, totais e relatórios |
| Aline Castro | Revisor(a) de Código da MaiEngMan | sonnet | `maiengman-revisor-aline` | depois de um commit local para aprovar ou reprovar o diff com motivo |
| Sérgio Prates | Revisor(a) de Código da MaiEngMan | opus | `maiengman-revisor-sergio` | depois de um commit local para aprovar ou reprovar o diff com motivo |
| Sônia Freitas | Suporte e Voz do Cliente da MaiEngMan | haiku | `maiengman-suporte-sonia` | ler reclamações, dúvidas e sugestões de clientes, rascunhar respostas para o dono aprovar e transformar o que se repete em proposta de item para o Thiago (PO) |

## MaiSocial: agência de social media no automático

Pesquisa os virais do nicho, escreve roteiros, produz Stories, carrosséis e Reels, revisa, pede aprovação e publica. **O dono só recebe o arquivo final no Telegram, com Aprovar e Negar**; o Aprovar já é a ordem de publicar.

### Como o dia anda
| Quando | Onde | Quem | Sai |
|---|---|---|---|
| 4h | nuvem (rotina agendada lendo o repositório do cliente) | Rafa → Zeca → Duda → Lara e Pedro → Dona Benta | pauta do dia com a Fila de peças e os textos aprovados (`revisao/DATA.md`) |
| 6h30 | computador do dono (tarefa agendada) | Léo e Theo → Vera → Bia · Mel · Nina | PNG e MP4 finais, um pedido por peça no Telegram, publicação do que foi aprovado, pesquisa de virais para amanhã |
| segunda / sexta | na rotina das 6h30 | Zeca / Rafa e Gabi | estratégia da semana / relatório e teste de growth |

Status de cada peça: `pauta → texto → compliance → arte ou vídeo pronto → revisada → enviada → aprovada ou negada → publicada`. Estrutura completa (pastas, Fila de peças, regras) na skill `fluxo-diario`.

### Para usar num cliente
1. Repositório do cliente com um `CLAUDE.md` (marca, produto, oferta, link oficial, público, horários, o que nunca prometer) e `context/` (logo oficial em `context/marca/`, `publicacao.md` com o caminho de publicação).
2. Bot do Telegram: skill `aprovacao-telegram` (o script está em `plugins/maisocial/scripts/pedir_aprovacao.py`, só biblioteca padrão do Python; o token fica só no seu computador).
3. Duas rotinas: uma na nuvem às 4h (pauta) e uma tarefa no computador às 6h30 (produção, aprovação e publicação). Os passos de cada uma estão na tabela acima e na skill `fluxo-diario`.

### Quem é quem: modelo, skills, ferramentas e função

**O CMO (Zeca) é o master da agência:** todos respondem a ele, direto ou pela Duda; ele tem a palavra final dentro da agência, abaixo só do dono. Única exceção: o veto de compliance da Dona Benta, que nem o Zeca derruba.

| Agente | Modelo | Responde a | Skills | Ferramentas e conexões (MCP) | Função |
|---|---|---|---|---|---|
| **Zeca** · CMO (master) · `maisocial-cmo-zeca` | opus | dono | `fluxo-diario`, `alcance-e-retencao`, `relatorio-semanal`; do usuário, se houver: `cmo`, `positioning-angles`, `competitive-intel` | WebSearch, WebFetch; Supermetrics ou Windsor.ai (métricas de anúncios, se conectados) | estratégia da semana, prioridade do dia, sequência de alcance, decisões de marca e ROI; palavra final dentro da agência |
| **Duda** · Coordenadora · `maisocial-coord-duda` | sonnet | Zeca | `fluxo-diario`, `alcance-e-retencao`, `compliance-financeiro` | leitura e escrita de arquivos | monta a Fila de peças, distribui, confere cada etapa, decide o tático |
| **Nina** · Caçadora de virais · `maisocial-virais-nina` | sonnet | Duda | `alcance-e-retencao` | Claude in Chrome (Instagram, TikTok e Shorts logados, só leitura), WebSearch, WebFetch | top 5 virais do nicho, por que funcionaram, 3 ideias adaptadas e 3 áudios em alta por dia |
| **Lara** · Roteirista de vídeo · `maisocial-roteiro-lara` | sonnet | Duda | `alcance-e-retencao`, `compliance-financeiro` | leitura e escrita de arquivos | roteiro de Reels cena a cena: gancho, loop de história, texto na tela, narração, sons, CTA |
| **Pedro** · Copywriter · `maisocial-copy-pedro` | sonnet | Duda | `alcance-e-retencao`, `compliance-financeiro`; do usuário, se houver: `copywriting`, `social-content` | leitura e escrita de arquivos | Stories, carrossel tela a tela, legendas, CTAs e hashtags |
| **Léo** · Designer de imagens · `maisocial-design-leo` | sonnet | Duda | `alcance-e-retencao`; do usuário, se houver: `image-gen`, `canva:*` | Chrome ou Edge sem tela (HTML → PNG); Canva MCP e Higgsfield (opcionais) | PNG finais: carrossel, post, Stories e capa de Reels, com o logo oficial |
| **Theo** · Editor de vídeo · `maisocial-video-theo` | sonnet | Duda | `alcance-e-retencao`; do usuário, se houver: `remotion-best-practices` | Remotion, ffmpeg; WanGP MCP (voz Qwen3 e vídeo Wan, locais); API do Openverse (sons com licença) | MP4 final 1080x1920: animação, voz autorizada, legenda queimada e efeitos sonoros |
| **Dona Benta** · Compliance · `maisocial-compliance-benta` | opus | Zeca (com veto próprio) | `compliance-financeiro` | leitura e escrita de arquivos | parecer por peça antes da produção; veto final |
| **Vera** · Revisora do arquivo final · `maisocial-qualidade-vera` | sonnet | Duda | `fluxo-diario`, `alcance-e-retencao`, `compliance-financeiro` | leitura de imagem, ffprobe | confere cada PNG e MP4 (tamanho, logo, texto, CTA, som) antes do Telegram |
| **Bia** · Publicação e aprovação · `maisocial-publicacao-bia` | sonnet | Duda | `aprovacao-telegram`, `fluxo-diario` | bot do Telegram (`pedir_aprovacao.py`); Claude in Chrome (Meta Business Suite); adb + emulador Android (Stories com enquete e Reels com música) | manda o arquivo final ao dono, espera sem prazo e publica ou agenda o que foi aprovado |
| **Mel** · Comunidade · `maisocial-comunidade-mel` | haiku | Duda | `compliance-financeiro` | MCP do Instagram só leitura (`read_all_comments`) | lê comentários e DMs, escreve as respostas num arquivo final, avisa crise |
| **Gabi** · Growth · `maisocial-growth-gabi` | sonnet | Zeca | `relatorio-semanal`; do usuário, se houver: `analytics-tracking`, `ab-test-setup`, `lead-magnet` | WebSearch, WebFetch; robô de DM por palavra-chave (se o cliente tiver) | funil seguidor → clique → cadastro e um teste mensurável por semana |
| **Rafa** · Dados · `maisocial-dados-rafa` | haiku | Zeca | `relatorio-semanal` | MCP do Instagram só leitura (`get_account_insights`, `get_media_insights`); Supermetrics ou Windsor.ai (opcionais) | métricas do dia, peça a peça (48 h) e relatório de sexta |

Modelos: **opus** onde o erro custa caro (estratégia e compliance), **haiku** no que é coleta e triagem, **sonnet** no resto. Para trocar, mude a linha `model:` do agente.

## MaiLeads: agência de tráfego pago e marketing digital

Planeja, cria, revisa e monta campanhas de Meta Ads e Google Ads **em rascunho ou pausadas**, mede todo dia e escreve o relatório para o cliente. **Ativar campanha, mudar verba ou impulsionar post é sempre do dono.** O orgânico continua com a MaiSocial; a Carol faz a ponte entre as duas.

### Como o trabalho anda
Briefing (Rita) → plano de mídia (Felipe, OK da Helena) → criativos (Íris, Tiago, Lia, Carol) → compliance (Marta, com veto) → campanhas em rascunho (Bruna, André) → parecer da Helena → **dono aprova e liga a verba** → dados diários (Sofia) → otimização → relatório ao cliente (Rita, o dono envia). Victor (CRO) e Igor (leads) cuidam da página e do que acontece depois do clique.

### Para usar num cliente
1. Repositório do cliente com um `CLAUDE.md` (marca, produto, oferta, público, o que nunca prometer) e `context/marca/` com o logo oficial.
2. Peça à Rita o briefing (`cliente/briefing.md`); o resto do fluxo parte dele.
3. Métricas: Windsor.ai ou Supermetrics conectados ao Claude, usados só para leitura.

### Quem é quem

**A CMO (Helena) é a master da agência:** todos respondem a ela; só o veto de compliance da Marta ela não derruba.

| Agente | Modelo | Responde a | Função |
|---|---|---|---|
| **Helena Duarte** · CMO e master · `maileads-cmo-helena` | opus | dono | a estratégia de cada cliente: meta (CPL, CPA ou ROAS), aprovação do plano de mídia e da verba proposta, leitura do relatório da Sofia, decisões de corte e escala e o parecer final antes de uma campanha ir ao dono |
| **Rita Campos** · Gerente de contas · `maileads-atendimento-rita` | haiku | Helena | o briefing do cliente (produto, oferta, público, meta, verba disponível, o que nunca prometer), a pauta das reuniões e o rascunho do relatório para o cliente |
| **Felipe Moura** · Estrategista de performance · `maileads-planejamento-felipe` | haiku | Helena | montar o plano de mídia: funil (topo, meio, fundo), canais, públicos, divisão da verba proposta por canal e etapa, metas por etapa e calendário de testes |
| **Bruna Lopes** · Gestora de tráfego Meta Ads · `maileads-meta-bruna` | haiku | Helena | estruturar campanhas no Facebook e Instagram (campanha, conjunto, anúncio), públicos, posicionamentos, testes A/B e otimização diária, sempre em rascunho ou pausado |
| **André Viana** · Gestor de tráfego Google Ads · `maileads-google-andre` | haiku | Helena | campanhas de Pesquisa, Performance Max, Display e YouTube: palavras-chave, correspondências, negativas, anúncios responsivos, extensões e otimização, sempre em rascunho ou pausado |
| **Íris Arruda** · Estrategista criativa · `maileads-criativo-iris` | haiku | Helena | definir ângulos, ganchos e formatos de anúncio, montar a matriz de testes de criativo e ler quais criativos estão vencendo e por quê, ligando os números da Sofia ao briefing do Tiago e da Lia |
| **Tiago Freire** · Copywriter · `maileads-copy-tiago` | haiku | Íris | escrever textos de anúncio (Meta e Google, dentro dos limites de caracteres), títulos e corpo de landing page e e-mails, a partir do briefing da Íris e no tom do cliente |
| **Lia Pinheiro** · Designer e vídeo · `maileads-design-lia` | haiku | Íris | produzir artes de anúncio (1080x1080, 1080x1350, 1080x1920) e roteiros de vídeo curto com gancho nos 3 primeiros segundos, no visual do cliente e com o logo oficial |
| **Carol Martins** · Social pago e ponte com a MaiSocial · `maileads-socialpago-carol` | haiku | Helena | transformar posts orgânicos que já performaram (MaiSocial ou do cliente) em anúncios, montar públicos de remarketing de engajamento e pedir conteúdo à MaiSocial |
| **Victor Hugo** · Analista de CRO e landing page · `maileads-cro-victor` | haiku | Helena | revisar landing pages e formulários quanto à conversão (clareza da oferta, velocidade, celular, campos, prova, CTA) e propor um teste A/B por vez |
| **Sofia Reis** · Analista de dados · `maileads-dados-sofia` | haiku | Helena | conferir o rastreamento (pixel, API de conversões, GA4, UTMs), coletar os números do dia e da semana de cada canal e montar o painel e o relatório. Fonte de verdade dos números |
| **Igor Santana** · Automação e CRM de leads · `maileads-leads-igor` | haiku | Helena | definir como o lead é qualificado e entregue ao cliente (formulário, CRM, planilha), o tempo de resposta e as sequências de e-mail e WhatsApp em rascunho |
| **Marta Lins** · Revisora de compliance de anúncios · `maileads-compliance-marta` | haiku | Helena (com veto próprio) | revisar todo texto, criativo e página antes de ir ao ar: políticas de anúncio do Meta e do Google, categorias especiais (crédito, emprego, moradia, saúde), promessas proibidas, LGPD e direitos de imagem |

Modelos: **opus** só na CMO, que decide estratégia e verba proposta; **haiku** no resto, que entrega rascunhos revisados por ela e pela Marta. Para trocar, mude a linha `model:` do agente.

## Regras que valem para todos

- As regras do projeto (`AGENTS.md` ou `CLAUDE.md`) vencem as dos agentes.
- Cada um trabalha só no seu cartão e só nos arquivos listados.
- **Economia de créditos:** busca antes de abrir arquivo, lê só o trecho necessário, responde em até 15 linhas.
- **Nunca:** push, deploy, `--force`, mexer em preço/cupom/webhook/chaves de pagamento, aplicar migração de banco, ler dados de clientes em produção, digitar senha, criar conta, enviar mensagem a cliente ou commitar segredo.
- Commits locais em português, com testes, tipos e build verdes.

## Trocar o modelo de alguém

Cada agente é um arquivo `.md` em `plugins/<plugin>/agents/`. Mude a linha `model:` (`opus`, `sonnet` ou `haiku`). Para usar uma versão sua, copie o arquivo para `~/.claude/agents/` e edite: o agente da sua pasta tem prioridade.

## Licença

[MIT](LICENSE).
