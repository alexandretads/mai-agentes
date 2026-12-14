"""
Pede ao dono, pelo bot do Telegram, um Aprovar / Negar sobre uma peça FINAL.

Uso:
  python -I pedir_aprovacao.py "Texto do pedido" arte1.png [arte2.png video.mp4 ...]
  python -I pedir_aprovacao.py --teste      (confere o config.json e o bot, sem mandar nada)

Manda cada arquivo final (foto, vídeo ou documento), depois o texto com os botões
✅ Aprovar e ❌ Negar, e espera SEM LIMITE de tempo. No fim imprime uma linha:
  RESULTADO: APROVADO | REPROVADO

Config em ~/.claude/telegram-approval/config.json -> {"token": "...", "chat_id": 123}
(ou na pasta apontada por MAI_TELEGRAM_DIR). O token nunca é impresso.
Só valem toques vindos do chat_id do dono. Vários pedidos podem esperar ao mesmo
tempo: um deles lê o Telegram (trava em state/poll.lock) e grava cada resposta em
state/answers/<id>.txt para o pedido certo. Só usa a biblioteca padrão do Python.
"""
import json
import mimetypes
import os
import secrets
import sys
import time
import urllib.error
import urllib.request

DIR = os.environ.get("MAI_TELEGRAM_DIR") or os.path.join(os.path.expanduser("~"), ".claude", "telegram-approval")
STATE = os.path.join(DIR, "state")
ANSWERS = os.path.join(STATE, "answers")
LOCK = os.path.join(STATE, "poll.lock")
OFFSET = os.path.join(STATE, "offset.txt")
LOCK_STALE_S = 120
FOTO = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO = {".mp4", ".mov", ".m4v"}
TEXTO_MAX = 4000  # o Telegram aceita 4096 caracteres por mensagem


def log(msg):
    os.makedirs(DIR, exist_ok=True)
    with open(os.path.join(DIR, "hook.log"), "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")


def load_config():
    with open(os.path.join(DIR, "config.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    if not cfg.get("token") or not cfg.get("chat_id"):
        raise SystemExit("config.json precisa de token e chat_id")
    return cfg["token"], int(cfg["chat_id"])


class Telegram:
    def __init__(self, token):
        self._base = "https://api.telegram.org/bot" + token + "/"

    def call(self, method, data=None, files=None, timeout=70):
        if files:
            body, ctype = multipart(data or {}, files)
        else:
            body, ctype = json.dumps(data or {}).encode(), "application/json"
        req = urllib.request.Request(self._base + method, body, {"Content-Type": ctype})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                out = json.load(r)
        except urllib.error.HTTPError as e:  # mostra a descrição do Telegram, nunca a URL (tem o token)
            raise RuntimeError(f"{method}: HTTP {e.code} {e.read()[:200]!r}") from None
        except (urllib.error.URLError, OSError) as e:
            raise ConnectionError(f"{method}: {type(e).__name__}: {getattr(e, 'reason', e)}") from None
        if not out.get("ok"):
            raise RuntimeError(f"{method}: {out.get('description')}")
        return out["result"]


def multipart(fields, files):
    boundary = "mai" + secrets.token_hex(12)
    parts = []
    for k, v in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    for k, path in files.items():
        name = os.path.basename(path).replace('"', "")
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        with open(path, "rb") as f:
            content = f.read()
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"; filename="{name}"\r\n'
            f"Content-Type: {ctype}\r\n\r\n".encode() + content + b"\r\n"
        )
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), "multipart/form-data; boundary=" + boundary


def retry(fn):
    """Rede caiu? Tenta de novo para sempre: o pedido nunca expira."""
    espera = 5
    while True:
        try:
            return fn()
        except ConnectionError as e:
            log(f"rede: {e}")
            time.sleep(espera)
            espera = min(espera * 2, 60)


def send_media(tg, chat_id, path):
    ext = os.path.splitext(path)[1].lower()
    if ext in FOTO and os.path.getsize(path) <= 10_000_000:  # foto acima de 10 MB o Telegram recusa
        method, field = "sendPhoto", "photo"
    elif ext in VIDEO:
        method, field = "sendVideo", "video"
    else:
        method, field = "sendDocument", "document"
    retry(lambda: tg.call(method, {"chat_id": chat_id, "caption": os.path.basename(path)[:1000]}, {field: path}, timeout=300))


def try_lock():
    os.makedirs(ANSWERS, exist_ok=True)
    try:
        if time.time() - os.path.getmtime(LOCK) > LOCK_STALE_S:
            os.remove(LOCK)  # quem tinha a trava morreu
    except OSError:
        pass
    try:
        os.close(os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True
    except FileExistsError:
        return False


def poll_once(tg, chat_id):
    """Lê uma rodada de respostas do Telegram e grava cada uma em answers/<id>.txt."""
    try:
        with open(OFFSET) as f:
            offset = int(f.read().strip() or 0)
    except (OSError, ValueError):
        offset = 0
    updates = tg.call("getUpdates", {"offset": offset, "timeout": 50, "allowed_updates": ["callback_query"]})
    for u in updates:
        offset = u["update_id"] + 1
        cb = u.get("callback_query")
        if not cb or cb.get("from", {}).get("id") != chat_id:
            continue  # só o dono decide
        decisao, _, pid = (cb.get("data") or "").partition(":")
        if decisao in ("ok", "no") and pid.isalnum():
            with open(os.path.join(ANSWERS, pid + ".txt"), "w") as f:
                f.write(decisao)
        try:
            tg.call("answerCallbackQuery", {"callback_query_id": cb["id"], "text": "Anotado"})
        except (RuntimeError, ConnectionError):
            pass
    with open(OFFSET, "w") as f:
        f.write(str(offset))


def ask(tg, chat_id, texto):
    pid = secrets.token_hex(6)
    teclado = {"inline_keyboard": [[{"text": "✅ Aprovar", "callback_data": "ok:" + pid},
                                    {"text": "❌ Negar", "callback_data": "no:" + pid}]]}
    if len(texto) > TEXTO_MAX:
        texto = texto[: TEXTO_MAX - 40] + "\n\n(texto cortado; veja o arquivo)"
    msg = retry(lambda: tg.call("sendMessage", {"chat_id": chat_id, "text": texto, "reply_markup": teclado}))
    resposta = os.path.join(ANSWERS, pid + ".txt")
    os.makedirs(ANSWERS, exist_ok=True)
    tenho_trava = False
    while not os.path.exists(resposta):
        tenho_trava = tenho_trava or try_lock()
        if tenho_trava:
            os.utime(LOCK)  # avisa os outros pedidos que quem lê ainda está vivo
            try:
                poll_once(tg, chat_id)
            except (ConnectionError, RuntimeError) as e:
                log(f"poll: {e}")
                time.sleep(5)
        else:
            time.sleep(2)
    if tenho_trava:
        try:
            os.remove(LOCK)
        except OSError:
            pass
    with open(resposta) as f:
        decisao = f.read().strip()
    os.remove(resposta)
    final = "APROVADO" if decisao == "ok" else "REPROVADO"
    try:
        tg.call("editMessageText", {"chat_id": chat_id, "message_id": msg["message_id"],
                                    "text": texto[: TEXTO_MAX - 20] + "\n\n" + ("✅ APROVADO" if final == "APROVADO" else "❌ NEGADO")})
    except (RuntimeError, ConnectionError):
        pass
    return final


def autoteste():
    corpo, tipo = multipart({"chat_id": 1}, {"document": __file__})
    assert tipo.startswith("multipart/form-data; boundary=mai") and b'name="document"' in corpo
    with open(__file__, "rb") as f:
        assert f.read() in corpo


def main():
    autoteste()
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    token, chat_id = load_config()
    tg = Telegram(token)
    if sys.argv[1] == "--teste":
        me = tg.call("getMe")
        print(f"OK: bot @{me.get('username')} pronto para o chat do dono.")
        return
    arquivos = [p for p in sys.argv[2:] if os.path.isfile(p)]
    faltando = [p for p in sys.argv[2:] if not os.path.isfile(p)]
    if not arquivos:
        raise SystemExit("Sem arquivo final não há pedido: o dono só aprova peça pronta.")
    for p in arquivos:
        send_media(tg, chat_id, p)
    texto = sys.argv[1]
    if faltando:
        texto += "\n\n⚠️ Arquivos não encontrados: " + ", ".join(os.path.basename(p) for p in faltando)
    print("RESULTADO: " + ask(tg, chat_id, texto), flush=True)


if __name__ == "__main__":
    main()
