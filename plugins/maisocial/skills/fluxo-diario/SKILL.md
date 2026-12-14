---
name: fluxo-diario
description: Estrutura da agência MaiSocial — organograma, as duas rotinas do dia, status de cada peça, Fila de peças, pastas e regras de ouro. Use ao coordenar ou executar qualquer etapa da produção de um cliente.
---

# Fluxo diário da MaiSocial

## Organograma

| Área | Quem | Entrega |
|---|---|---|
| Estratégia | **Zeca** (CMO) | estratégia da semana e prioridade do dia |
| Coordenação | **Duda** | Fila de peças do dia; decide o tático |
| Pesquisa | **Nina** | virais do nicho, áudios em alta, 3 ideias por dia |
| Criação | **Lara** (roteiro de vídeo) · **Pedro** (texto) · **Léo** (imagens) · **Theo** (vídeo) | roteiros, legendas, PNG e MP4 finais |
| Qualidade | **Dona Benta** (compliance, veto) · **Vera** (arquivo final) | parecer por peça; arquivo conferido |
| Distribuição | **Bia** (aprovação e publicação) · **Mel** (comunidade) · **Gabi** (growth) | pedido no Telegram, post no ar, respostas, teste da semana |
| Dados | **Rafa** | métricas do dia, peça a peça e relatório da semana |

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
