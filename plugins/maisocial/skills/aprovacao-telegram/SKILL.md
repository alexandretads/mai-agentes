---
name: aprovacao-telegram
description: Como a MaiSocial pede aprovação ao dono — só o arquivo final, pelo bot do Telegram, com botões Aprovar e Negar, espera sem prazo e o que fazer com cada resposta. Use antes de mandar qualquer peça ao dono.
---

# Aprovação pelo Telegram (só arquivo final)

## Regra
O dono aprova **arquivos finais** (PNG, MP4, ou o `respostas.md` da Mel), nunca pauta ou roteiro. Um pedido por peça. Só a Bia manda, e só peça com status `revisada`.

## Comando
```
python -I ~/.claude/telegram-approval/pedir_aprovacao.py "texto do pedido" arquivo1.png arquivo2.png video.mp4
```
- Rode em segundo plano (um processo por peça). Ele manda os arquivos, depois o texto com ✅ Aprovar e ❌ Negar, e **espera sem prazo**. No fim imprime `RESULTADO: APROVADO` ou `RESULTADO: REPROVADO`.
- Sem arquivo, o script recusa: o dono só aprova peça pronta.
- Vários pedidos podem esperar ao mesmo tempo; cada toque vai para o pedido certo.
- Rede caiu? O script tenta de novo sozinho. Não reenvie.

## Texto do pedido (modelo)
```
[Story 1 · 07h30] Enquete "Pix ou cartão?"
Legenda/CTA: ...
Sinal: comentário
Compliance: aprovado (Dona Benta)
```
Reels: some "Áudio em alta sugerido: nome — artista — link — por que combina".

## Depois da resposta
- **APROVADO** = aprovação final daquela peça. Execute sem perguntar de novo (agendar ou publicar pelo caminho de `context/publicacao.md`).
- **REPROVADO** = não execute. Marque `negada` na Fila; a peça não volta no mesmo dia.
- Registre em `revisao/DATA.telegram.md`: peça, arquivos, hora do envio, resultado, link publicado.

## Instalar o bot (uma vez, feito pelo dono)
1. No Telegram, fale com o @BotFather, crie um bot e guarde o token.
2. Mande qualquer mensagem para o seu bot.
3. Crie `~/.claude/telegram-approval/config.json` com `{"token": "SEU_TOKEN", "chat_id": SEU_CHAT_ID}`. O chat_id aparece em `https://api.telegram.org/botSEU_TOKEN/getUpdates`, campo `chat.id` (abra você mesmo; o token nunca vai para o chat do Claude nem para o Git).
4. Copie `scripts/pedir_aprovacao.py` deste plugin para `~/.claude/telegram-approval/` e teste: `python -I ~/.claude/telegram-approval/pedir_aprovacao.py --teste`.

**Um bot por leitor:** se o mesmo bot já atende outro programa que lê as respostas do Telegram (ex.: um hook que aprova permissões do Claude Code), crie outro bot para a agência ou faça os dois usarem o mesmo leitor; dois leitores no mesmo bot roubam os toques um do outro e o pedido fica esperando para sempre.

Só toques do `chat_id` do dono contam. Nenhum agente lê, mostra ou copia o token.
