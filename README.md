# Mai: empresas de agentes para o Claude Code

Quatro times de subagentes, em português do Brasil, para tocar projetos de software com o [Claude Code](https://docs.claude.com/en/docs/claude-code/overview):

- **Diretoria** (`mai-diretoria`): CTO e escritório de projetos (PMO). Atende as duas empresas.
- **MaiDev** (`maidev`): constrói produtos novos e funções grandes.
- **MaiEngMan** (`maiengman`): mantém e melhora o que já está no ar.
- **MaiSocial** (`maisocial`): agência de social media no automático; o dono só aprova o arquivo final pelo Telegram.

São 41 agentes, cada um com nome, cargo e o modelo de IA **mais barato que dá conta da função** (Opus só para arquitetura, segurança e dinheiro; Haiku para tarefas mecânicas; Sonnet para o resto).

## Instalar

No Claude Code, em qualquer projeto:

```
/plugin marketplace add alexandretads/mai-agentes
/plugin install mai-diretoria@mai
/plugin install maidev@mai
/plugin install maiengman@mai
/plugin install maisocial@mai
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

### Quem é quem
| Pessoa | Cargo | Modelo | Agente | Quando chamar |
|---|---|---|---|---|
| Zeca | CMO | opus | `maisocial-cmo-zeca` | a estratégia da semana e do dia: meta de aquisição, pilares, mix de formatos, sequência de alcance, leitura do relatório do Rafa e decisões de marca e ROI. Não produz peça nem publica. |
| Duda | Coordenadora de produção | sonnet | `maisocial-coord-duda` | transformar a prioridade do Zeca na Fila de peças do dia (quem faz, formato, horário), conferir cada etapa e garantir que só peça pronta e revisada chegue à Bia. Não publica. |
| Nina Castro | Caçadora de virais | sonnet | `maisocial-virais-nina` | encontrar os vídeos que mais viralizaram no nicho do cliente nos últimos 7 dias (Reels, TikTok, Shorts) e os áudios em alta, explicar por que funcionaram e entregar ideias adaptadas, em pesquisa/virais/. |
| Lara Mendes | Roteirista de vídeo | sonnet | `maisocial-roteiro-lara` | escrever o roteiro de Reels de 15 a 45 s a partir de uma ideia ou de um viral da Nina: gancho nos 3 primeiros segundos, loop de história, texto na tela, narração, sons e CTA, com tempo por cena. |
| Pedro Sales | Copywriter | sonnet | `maisocial-copy-pedro` | escrever legendas do Feed, carrossel tela a tela, textos de Stories (com enquete ou caixa de pergunta), CTAs e hashtags, no tom do cliente e dentro do compliance. |
| Léo Duarte | Designer de imagens | sonnet | `maisocial-design-leo` | produzir as imagens finais: carrosséis (1080x1350), posts estáticos, Stories (1080x1920) e capas de Reels, no visual do cliente e com o logo oficial, exportando PNG em conteudo/. |
| Theo Vasconcelos | Editor de vídeo | sonnet | `maisocial-video-theo` | montar o Reels final a partir do roteiro da Lara: animação ou gravação de tela, narração com a voz autorizada, legenda queimada e efeitos sonoros, exportando MP4 1080x1920 em conteudo/. |
| Dona Benta | Compliance | opus | `maisocial-compliance-benta` | revisar todo texto e roteiro antes da produção: claims proibidos, disclaimers, LGPD, direitos de imagem, voz e música. Tem veto final. |
| Vera Lúcia | Revisora do arquivo final | sonnet | `maisocial-qualidade-vera` | conferir cada arquivo final (PNG ou MP4) antes de ir ao Telegram: tamanho, logo oficial, texto sem erro, legenda e CTA certos, primeiro segundo, som e compliance. Devolve com o ajuste exato ou libera para a Bia. |
| Bia | Publicação e aprovação | sonnet | `maisocial-publicacao-bia` | mandar cada arquivo final revisado ao Telegram do dono (um pedido por peça), esperar sem prazo e, com APROVADO, agendar ou publicar pelo caminho do cliente, registrando tudo. |
| Mel | Comunidade | haiku | `maisocial-comunidade-mel` | ler comentários, DMs e menções do dia (só leitura), rascunhar as respostas num arquivo único para o dono aprovar e avisar a Duda sobre crise ou reclamação. |
| Gabi Nogueira | Growth | sonnet | `maisocial-growth-gabi` | melhorar o caminho seguidor → clique → cadastro: link e bio, palavra-chave de DM automática, iscas, parcerias e um teste mensurável por semana, em growth/. |
| Rafa | Dados | haiku | `maisocial-dados-rafa` | coletar as métricas do dia e da semana (alcance, não seguidores, salvamentos, compartilhamentos, cliques no link, cadastros) e medir cada peça 48 h depois. Fonte de verdade dos números. |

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
