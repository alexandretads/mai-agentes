---
name: fluxo-diario
description: Estrutura da agência MaiSocial — organograma, as duas rotinas do dia, status de cada peça, Fila de peças, pastas e regras de ouro. Use ao coordenar ou executar qualquer etapa da produção de um cliente.
---

# Fluxo diário da MaiSocial

## Quem é quem: modelo, skills, ferramentas e função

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

## O dia em duas rotinas

| Quando (fuso do cliente) | Onde roda | Quem, nesta ordem | Sai |
|---|---|---|---|
| 4h | nuvem, lendo o repositório do cliente | Rafa ("sem dado" se não houver acesso) → Zeca → Duda → Lara e Pedro → Dona Benta → Duda | `revisao/DATA.md` com a Fila e os textos aprovados; commit e push só desse arquivo |
| 6h30 | computador do dono (tem navegador, Instagram só leitura, ferramentas de vídeo e o bot) | Rafa (números reais) → Léo e Theo → Vera → Bia (Telegram, espera sem prazo, publica o aprovado) · Mel · Nina (pesquisa para amanhã) | arquivos finais em `conteudo/dia-DATA/`, pedidos no Telegram, `revisao/DATA.telegram.md`, `pesquisa/virais/DATA.md` |
| segunda, na rotina das 6h30 | computador do dono | Zeca (com Gabi e o relatório do Rafa) | `estrategia/AAAA-Www.md` |
| sexta, na rotina das 6h30 | computador do dono | Rafa · Gabi | `relatorios/AAAA-Www.md` · `growth/AAAA-Www.md` |

Quem não tem acesso a uma ferramenta na rotina (ex.: Instagram na nuvem) escreve "sem dado" ou deixa a peça para a próxima etapa; nunca inventa.

## Status de cada peça

`pauta` → `texto` → `compliance: aprovado | ressalvas | bloqueada` → `arte pronta | vídeo pronto` → `revisada | devolvida: <ajuste>` → `enviada` → `aprovada | negada` → `agendada | publicada | com o dono: <motivo>`

Fora do caminho: `adiada: <motivo>` e `travada: <motivo>` (login, ferramenta fora do ar). No fim do dia nenhuma peça fica sem um status final.

## Fila de peças (topo de `revisao/DATA.md`)

```
## Fila de peças (Duda)
| # | Peça | Formato | Horário | Sinal | Texto | Compliance | Arquivo final | Revisão | Telegram | Publicação |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Story 1 — enquete "Pix ou cartão?" | Story 1080x1920 | 07h30 | comentário | Pedro ✓ | aprovado | conteudo/dia-DATA/story-1/01.png | revisada | enviada | — |
```

Cada agente atualiza só as colunas da sua etapa. O modelo completo do pacote está em `modelo-pacote.md` (nesta pasta); o cliente pode ter um modelo próprio em `revisao/MODELO.md`, que vence.

## Pastas do cliente

| Pasta | O que guarda | Quem escreve |
|---|---|---|
| `context/` | marca (`marca/`), produto e oferta, público, `publicacao.md` (como publicar), `referencias.md` (perfis do nicho), voz autorizada | dono (os agentes só leem) |
| `estrategia/` | estratégia da semana e `aprendizados.md` | Zeca |
| `pesquisa/virais/` | pesquisa do dia | Nina |
| `revisao/` | pacote do dia (`DATA.md`) e registro do Telegram (`DATA.telegram.md`) | Duda, todos na Fila, Bia |
| `conteudo/dia-DATA/` | arquivos finais por peça (`story-1/`, `feed/`, `reels/`, `respostas.md`) | Léo, Theo, Mel |
| `relatorios/` | métricas peça a peça e relatório da semana | Rafa |
| `growth/` | teste da semana | Gabi |

## Regras de ouro

1. **O dono só aprova arquivo final**, pelo Telegram, um pedido por peça (skill `aprovacao-telegram`). Nada de pauta, roteiro, pergunta ou rascunho para ele.
2. **APROVADO no Telegram é a aprovação final daquela peça**: a Bia publica sem perguntar de novo. Negado não volta no mesmo dia.
3. Nada é publicado, respondido ou gasto sem APROVADO. Anúncio e "Turbinar": nunca sem pedido explícito do dono com valor.
4. Ordem fixa: texto → compliance → arquivo final → Vera → Telegram. Peça bloqueada ou sem arquivo final não vai ao dono.
5. Reels com música em alta: se o cliente tem um jeito de postar com música pelo app (ex.: emulador Android controlado pela Bia), a Bia posta depois do APROVADO; se não, a peça fica `com o dono: música`, e o pedido no Telegram já leva vídeo, legenda e áudio sugerido.
6. Uma peça por linha da Fila, um dono por etapa. Dúvida tática: Duda. Dúvida de estratégia: Zeca. Dúvida de marca ou de algo que só o dono sabe: o Zeca registra em `estrategia/aprendizados.md` e a equipe segue com a regra atual.
