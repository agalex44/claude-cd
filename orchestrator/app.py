"""
Orchestrator: receives hooks from Claude and Mem, writes markdown to Obsidian vault,
creates embeddings, and upserts to Qdrant.
Keep secrets in ENV. This is a minimal example — extend logging, error handling, and auth.
"""

import os
from uuid import uuid4
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from llm_client import summarize_text, embed_text
from qdrant_client import upsert_points

app = FastAPI()
VAULT = Path(os.getenv("VAULT_PATH", "/data/obvault"))
VAULT.mkdir(parents=True, exist_ok=True)

class ClaudeStopPayload(BaseModel):
    session: dict
    transcript: str = ""
    metadata: dict = {}

@app.post("/hooks/claude/stop")
async def claude_stop(payload: ClaudeStopPayload):
    session_id = payload.session.get("id") or str(uuid4())
    project = payload.metadata.get("project", "global")
    timestamp = datetime.utcnow().isoformat() + "Z"
    note_path = VAULT / "projects" / project / f"session-{session_id}.md"
    note_path.parent.mkdir(parents=True, exist_ok=True)

    header = (
        f"---\n"
        f"title: Session {session_id}\n"
        f"session_id: {session_id}\n"
        f"project: {project}\n"
        f"created: {timestamp}\n"
        f"tags: [session, auto]\n"
        f"---\n\n"
    )
    await note_path.write_text(header + "# Transcript\n\n" + (payload.transcript or ""), encoding="utf-8")

    text = payload.transcript or ""
    chunk_size = 1200
    chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)] if text else []
    points = []
    for i, c in enumerate(chunks):
        short = await summarize_text(c, style="short")
        emb = await embed_text(short)
        pid = f"{session_id}-{i}"
        points.append({
            "id": pid,
            "vector": emb,
            "payload": {"session_id": session_id, "project": project, "summary": short, "chunk_idx": i, "timestamp": timestamp}
        })
    if points:
        upsert_points(points)

    medium = await summarize_text(text, style="medium") if text else "No transcript"
    current = note_path.read_text(encoding="utf-8")
    await note_path.write_text(current + "\n\n## Auto Summary\n\n" + medium, encoding="utf-8")

    return {"ok": True, "session_id": session_id}
