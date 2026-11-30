#!/usr/bin/env python3
"""Local proof of the contact pipeline. Fake addresses only.

The Excel file is the register. Sending writes a message into mvp/outbox
and updates the row. The booking page records rendez_vous_accepte and
writes that status back. No call leaves this machine, and no address
other than @example.com is accepted.

    .venv/bin/python mvp/pipeline.py demo
    .venv/bin/python mvp/pipeline.py serve
"""

from __future__ import annotations

import json
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parent
WORKBOOK = ROOT / "suivi.xlsx"
OUTBOX = ROOT / "outbox"
EVENTS = ROOT / "events.jsonl"
HOST = "127.0.0.1"
PORT = 8765

COLUMNS = [
    "id",
    "societe",
    "prenom",
    "nom",
    "role",
    "email",
    "linkedin",
    "certificat",
    "activite",
    "persona",
    "etape",
    "statut",
    "date_mail_1",
    "date_mail_2",
    "qualification",
    "dernier_evenement",
]

FAKES = [
    {
        "id": "L01",
        "societe": "Atelier des Cimes",
        "prenom": "Camille",
        "nom": "Bernard",
        "role": "Dirigeant",
        "email": "camille.bernard@example.com",
        "linkedin": "https://www.linkedin.com/in/exemple-camille-bernard",
        "certificat": "VCA",
        "activite": "Travaux en hauteur",
        "persona": "",
        "etape": "mail1",
        "statut": "pret",
    },
    {
        "id": "L02",
        "societe": "Atelier des Mesures",
        "prenom": "Inès",
        "nom": "Laurent",
        "role": "Responsable qualité",
        "email": "ines.laurent@example.com",
        "linkedin": "https://www.linkedin.com/in/exemple-ines-laurent",
        "certificat": "ISO 9001",
        "activite": "Usinage de précision",
        "persona": "",
        "etape": "mail1",
        "statut": "pret",
    },
    {
        "id": "L03",
        "societe": "Menuiserie du Canal",
        "prenom": "Hugo",
        "nom": "Martin",
        "role": "Gérant",
        "email": "hugo.martin@example.com",
        "linkedin": "https://www.linkedin.com/in/exemple-hugo-martin",
        "certificat": "VCA",
        "activite": "Menuiserie de chantier",
        "persona": "",
        "etape": "mail1",
        "statut": "pret",
    },
]

LOCK = threading.Lock()


def blank(row: dict) -> dict:
    full = {column: "" for column in COLUMNS}
    full.update(row)
    return full


def load_rows() -> list[dict]:
    if not WORKBOOK.exists():
        raise SystemExit("Aucun registre. Lancer : .venv/bin/python mvp/pipeline.py init")
    workbook = load_workbook(WORKBOOK)
    sheet = workbook.active
    rows = []
    for values in sheet.iter_rows(min_row=2, values_only=True):
        if not values or not values[0]:
            continue
        row = {}
        for column, value in zip(COLUMNS, values):
            row[column] = "" if value is None else str(value)
        rows.append(row)
    workbook.close()
    return rows


def save_rows(rows: list[dict]) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Suivi"
    sheet.append(COLUMNS)
    for row in rows:
        sheet.append([row.get(column, "") for column in COLUMNS])
    for cell in sheet[1]:
        cell.font = Font(bold=True)
    sheet.auto_filter.ref = f"A1:P{len(rows) + 1}"
    workbook.save(WORKBOOK)


def require_fake(email: str) -> None:
    if not email.endswith("@example.com"):
        raise SystemExit(f"Envoi refusé pour {email}. Cet essai n'accepte que @example.com.")


def tracking_link(row: dict, etape: str) -> str:
    query = urlencode(
        {
            "id": row["id"],
            "certificat": row["certificat"] or "vide",
            "etape": etape,
            "persona": row["persona"] or "vide",
        }
    )
    return f"http://{HOST}:{PORT}/rendez-vous?{query}"


def guess_persona(row: dict) -> str:
    """Stand-in for the model. Uses only the role and the certificate already on the row."""
    role = row["role"].lower()
    if "qualité" in role:
        return "Nadia"
    if row["certificat"] == "VCA" and role in {"dirigeant", "gérant", "gerant", "administrateur"}:
        return "Marc"
    return "Olivier"


def opening(row: dict) -> str:
    certificate = row["certificat"]
    company = row["societe"]
    if row["persona"] == "Marc":
        return (
            f"Lorsqu'un client demande un certificat {certificate}, "
            f"obtenir le document devient une étape du chantier pour {company}."
        )
    if row["persona"] == "Nadia":
        return (
            f"Un certificat {certificate} déjà en place peut se poursuivre "
            f"avec plus de souplesse pour {company}."
        )
    if certificate:
        return (
            f"Certains donneurs d'ordre demandent un certificat {certificate}. "
            f"PME Cert précise à qui cela s'adresse, à partir de l'activité de {company}."
        )
    return f"PME Cert explique à {company} à qui une certification peut servir."


def render(row: dict, etape: str) -> tuple[str, str]:
    link = tracking_link(row, etape)
    company = row["societe"]
    if etape == "mail1":
        subject = f"Un premier échange sur la certification, pour {company}"
        body = (
            f"Bonjour {row['prenom']},\n\n"
            "Une certification aide une entreprise à être crue par ses propres clients.\n\n"
            "PME Cert accompagne cette démarche, sans présumer de votre situation. "
            "Un administrateur prend trente minutes pour une présentation et vos questions. "
            "Ce premier rendez-vous est offert.\n\n"
            f"Prendre rendez-vous : {link}\n\n"
            "PME Cert\n"
        )
        return subject, body
    subject = f"Suite de notre message, pour {company}"
    body = (
        f"Bonjour {row['prenom']},\n\n"
        f"{opening(row)} Le message précédent reste une proposition, pas un constat.\n\n"
        "Le rendez-vous de trente minutes tient toujours. Notre rôle s'arrête à cette prise de rendez-vous.\n\n"
        f"Prendre rendez-vous : {link}\n\n"
        "PME Cert\n"
    )
    return subject, body


def write_message(row: dict, etape: str, subject: str, body: str, draft: bool) -> Path:
    OUTBOX.mkdir(exist_ok=True)
    name = f"{row['id']}-{etape}{'-brouillon' if draft else ''}.eml"
    path = OUTBOX / name
    path.write_text(
        "\n".join(
            [
                "From: PME Cert <contact@example.com>",
                f"To: {row['prenom']} {row['nom']} <{row['email']}>",
                f"Subject: {subject}",
                "X-PME-Fake: true",
                "",
                body,
            ]
        ),
        encoding="utf-8",
    )
    return path


def send_ready() -> list[str]:
    sent = []
    with LOCK:
        rows = load_rows()
        for row in rows:
            if row["statut"] != "pret":
                continue
            require_fake(row["email"])
            etape = row["etape"] or "mail1"
            subject, body = render(row, etape)
            write_message(row, etape, subject, body, draft=False)
            today = date.today().isoformat()
            if etape == "mail1":
                row["statut"] = "mail_1_envoye"
                row["date_mail_1"] = today
            elif etape == "mail2":
                row["statut"] = "mail_2_envoye"
                row["date_mail_2"] = today
            else:
                raise SystemExit(f"Étape d'envoi non prévue : {etape}")
            row["dernier_evenement"] = f"envoi {etape}"
            sent.append(row["id"])
        save_rows(rows)
    return sent


def apply_event(payload: dict) -> dict:
    lead_id = payload.get("id", "")
    kind = payload.get("type", "")
    with LOCK:
        rows = load_rows()
        row = next((item for item in rows if item["id"] == lead_id), None)
        if row is None:
            return {"ok": False, "error": "ligne inconnue"}
        if row["statut"] in {"rdv_accepte", "refus", "arrete"}:
            return {"ok": True, "ignored": True, "statut": row["statut"]}
        if kind == "rendez_vous_accepte":
            row["statut"] = "rdv_accepte"
            row["etape"] = "stop"
            row["qualification"] = "rendez-vous"
            row["dernier_evenement"] = "rendez_vous_accepte"
        elif kind == "clic":
            row["dernier_evenement"] = f"clic {payload.get('etape', '')}".strip()
        else:
            return {"ok": False, "error": "événement inconnu"}
        save_rows(rows)
        with EVENTS.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"lead": lead_id, **payload}, ensure_ascii=False) + "\n")
        return {"ok": True, "statut": row["statut"]}


def qualify(lead_id: str, qualification: str) -> None:
    with LOCK:
        rows = load_rows()
        row = next(item for item in rows if item["id"] == lead_id)
        row["qualification"] = qualification
        if qualification == "refus":
            row["statut"] = "refus"
            row["etape"] = "stop"
        elif qualification == "interet":
            row["statut"] = "reponse_positive"
            row["etape"] = "stop"
        else:
            row["statut"] = "reponse_a_lire"
        row["dernier_evenement"] = f"réponse {qualification}"
        save_rows(rows)


def advance_silent() -> list[str]:
    """Prepare mail 2 for rows still silent after mail 1. Does not send."""
    prepared = []
    with LOCK:
        rows = load_rows()
        for row in rows:
            if row["statut"] != "mail_1_envoye":
                continue
            row["persona"] = guess_persona(row)
            row["etape"] = "mail2"
            row["statut"] = "brouillon_mail_2"
            subject, body = render(row, "mail2")
            write_message(row, "mail2", subject, body, draft=True)
            row["dernier_evenement"] = "brouillon mail 2"
            prepared.append(row["id"])
        save_rows(rows)
    return prepared


def approve(lead_id: str) -> None:
    with LOCK:
        rows = load_rows()
        row = next(item for item in rows if item["id"] == lead_id)
        if row["statut"] != "brouillon_mail_2":
            raise SystemExit(f"{lead_id} n'a pas de brouillon à relire.")
        row["statut"] = "pret"
        row["dernier_evenement"] = "relu"
        save_rows(rows)


def init() -> None:
    OUTBOX.mkdir(exist_ok=True)
    for old in OUTBOX.glob("*.eml"):
        old.unlink()
    if EVENTS.exists():
        EVENTS.unlink()
    save_rows([blank(row) for row in FAKES])


def show() -> None:
    print(f"{'id':4} {'societe':24} {'certificat':10} {'persona':8} {'etape':6} {'statut':18} événement")
    for row in load_rows():
        print(
            f"{row['id']:4} {row['societe'][:24]:24} {row['certificat'][:10]:10} "
            f"{(row['persona'] or '-'):8} {row['etape']:6} {row['statut']:18} {row['dernier_evenement']}"
        )


PAGE = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Rendez-vous fictif</title>
  <style>
    body { font-family: Georgia, serif; margin: 3rem auto; max-width: 36rem; color: #232323; }
    p.meta { color: #1F4E79; font-family: sans-serif; font-size: 0.9rem; }
    button { background: #106024; color: white; border: 0; padding: 0.7rem 1rem; font-size: 1rem; }
  </style>
</head>
<body>
  <p class="meta">Exemple fictif. Aucun client, aucun envoi réel.</p>
  <h1>Premier rendez-vous</h1>
  <p id="detail">Ligne {id} · {certificat} · {etape} · persona {persona}</p>
  <button id="book" type="button">Confirmer le rendez-vous</button>
  <p id="done"></p>
  <script>
    const payload = {id: "{id}", certificat: "{certificat}", etape: "{etape}", persona: "{persona}"};
    document.getElementById("book").onclick = async () => {
      const response = await fetch("/evenement", {method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({...payload, type: "rendez_vous_accepte"})});
      const body = await response.json();
      document.getElementById("done").textContent = body.ok
        ? "Rendez-vous noté. La séquence de cette ligne s'arrête."
        : "Échec de l'enregistrement.";
    };
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        return

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/rendez-vous":
            self._send(404, b"not found", "text/plain; charset=utf-8")
            return
        query = parse_qs(parsed.query)
        if query.get("id"):
            apply_event(
                {
                    "id": query["id"][0],
                    "type": "clic",
                    "certificat": query.get("certificat", ["vide"])[0],
                    "etape": query.get("etape", [""])[0],
                    "persona": query.get("persona", ["vide"])[0],
                }
            )
        values = {
            "{id}": query.get("id", [""])[0],
            "{certificat}": query.get("certificat", ["vide"])[0],
            "{etape}": query.get("etape", [""])[0],
            "{persona}": query.get("persona", ["vide"])[0],
        }
        page = PAGE
        for token, value in values.items():
            page = page.replace(token, value)
        self._send(200, page.encode(), "text/html; charset=utf-8")

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/evenement":
            self._send(404, b"not found", "text/plain; charset=utf-8")
            return
        length = int(self.headers.get("Content-Length", "0"))
        payload = json.loads(self.rfile.read(length) or b"{}")
        result = apply_event(payload)
        raw = json.dumps(result).encode()
        self._send(200 if result.get("ok") else 400, raw, "application/json")


def serve() -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def demo() -> None:
    import urllib.request

    init()
    server = serve()
    try:
        sent = send_ready()
        if sent != ["L01", "L02", "L03"]:
            raise SystemExit(f"Envois inattendus : {sent}")

        row = next(item for item in load_rows() if item["id"] == "L01")
        link = tracking_link(row, "mail1")
        with urllib.request.urlopen(link) as response:
            page = response.read().decode()
        if "Exemple fictif" not in page or "L01" not in page:
            raise SystemExit("La page de rendez-vous ne s'est pas affichée.")
        booking = json.dumps(
            {"id": "L01", "type": "rendez_vous_accepte", "certificat": "VCA", "etape": "mail1", "persona": "vide"}
        ).encode()
        request = urllib.request.Request(
            f"http://{HOST}:{PORT}/evenement",
            data=booking,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request) as response:
            recorded = json.loads(response.read().decode())
        if recorded.get("statut") != "rdv_accepte":
            raise SystemExit(f"Événement non enregistré : {recorded}")

        qualify("L02", "refus")
        prepared = advance_silent()
        if prepared != ["L03"]:
            raise SystemExit(f"Le brouillon devait concerner seulement L03, pas {prepared}.")
        approve("L03")
        second = send_ready()
        if second != ["L03"]:
            raise SystemExit(f"Second envoi inattendu : {second}")
    finally:
        server.shutdown()

    print("Exemple fictif terminé. Trois lignes, aucun client.\n")
    show()
    print("\nMessages dans", OUTBOX)


def main() -> None:
    import sys

    command = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if command == "init":
        init()
        show()
    elif command == "demo":
        demo()
    elif command == "serve":
        init()
        send_ready()
        print(f"Page fictive. Les liens sont dans {OUTBOX}")
        print(f"Exemple : http://{HOST}:{PORT}/rendez-vous?id=L01&certificat=VCA&etape=mail1&persona=vide")
        ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
    elif command == "show":
        show()
    else:
        raise SystemExit("Commandes : init, demo, show, serve")


if __name__ == "__main__":
    main()
