"""
Mem webhook endpoint example: verifies HMAC signature and processes mem.created / mem.updated events.
Requires:
- MEM_WEBHOOK_SECRET in env (shared secret)
- VAULT_PATH env or configured path
"""

import os
import hmac
import hashlib
from fastapi import FastAPI, Request, Header, HTTPException
from pathlib import Path
from llm_client import summarize_text, embed_text
from qdrant_client import upsert_points

app = FastAPI()
VAULT = Path(os.getenv("VAULT_PATH", "/data/obvault"))
VAULT.mkdir(parents=True, exist_ok=True)
MEM_SECRET = os.getenv("MEM_WEBHOOK_SECRET", "")

def verify_hmac(body: bytes, signature_header: str) -> bool:
    if not MEM_SECRET:
        return False
    if not signature_header:
        return False
    computed = hmac.new(MEM_SECRET.encode(), body, digestmod=hashlib.sha256).hexdigest()
    if signature_header.startswith("sha256="):
        signature_header = signature_header.split("=",1)[1]
    return hmac.compare_digest(computed, signature_header)

@app.post("/hooks/mem")
async def mem_hook(request: Request, x_mem_signature: str = Header(None)):
    raw = await request.body()
    if not verify_hmac(raw, x_mem_signature):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")
    payload = await request.json()
    event = payload.get("event")
    mem = payload.get("mem") or payload.get("data") or {}
    mem_id = mem.get("id") or mem.get("mem_id")
    content = mem.get("content") or mem.get("markdown") or mem.get("text") or ""
    if not mem_id:
        raise HTTPException(status_code=400, detail="Missing mem id")

    path = VAULT / "mem-imports" / f"{mem_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    front = f"---\nmem_id: {mem_id}\nsource: mem\ncreated: {mem.get('createdAt','')}\n---\n\n"
    path.write_text(front + content, encoding="utf-8")

    short = await summarize_text(content, style="short")
    emb = await embed_text(short)
    point = {"id": mem_id, "vector": emb, "payload": {"summary": short, "source":"mem", "mem_id": mem_id}}
    upsert_points([point])

    return {"ok": True}
