"""
LLM client: concrete calls to Anthropic (Claude) for summarization and embeddings,
and to Context7 for library docs.

Requires env:
- CLAUDE_API_KEY
- CONTEXT7_API_KEY (optional, used when retrieving docs)
- SUMMARIZER_MODEL (default claude-2.1)
- EMBEDDING_MODEL (default claude-2-embeddings-2026)
"""

import os
import httpx
import math
from typing import List

CLAUDE_KEY = os.getenv("CLAUDE_API_KEY")
CONTEXT7_KEY = os.getenv("CONTEXT7_API_KEY")
SUMMARIZER_MODEL = os.getenv("SUMMARIZER_MODEL", "claude-2.1")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "claude-2-embeddings-2026")

AN_API_BASE = "https://api.anthropic.com"
CONTEXT7_BASE = "https://context7.com/api/v2"

async def _post_anthropic(path: str, payload: dict, timeout=30):
    if not CLAUDE_KEY:
        raise RuntimeError("CLAUDE_API_KEY not set in env")
    url = AN_API_BASE.rstrip("/") + path
    headers = {
        "Authorization": f"Bearer {CLAUDE_KEY}",
        "Content-Type": "application/json"
    }
    async with httpx.AsyncClient(timeout=timeout) as client:
        r = await client.post(url, headers=headers, json=payload)
        r.raise_for_status()
        return r.json()

async def summarize_text(text: str, style: str = "short") -> str:
    if not text:
        return ""

    target_tokens = {"short": 120, "medium": 350, "long": 800}.get(style, 120)
    system_msg = {
        "role": "system",
        "content": (
            "You are a precise summarizer. Produce a factual, concise summary. "
            f"Target approximately {target_tokens} tokens. Use bullet points if helpful."
        )
    }
    user_msg = {"role": "user", "content": f"Summarize the following text:\n\n{text}"[:12000]}
    payload = {
        "model": SUMMARIZER_MODEL,
        "messages": [system_msg, user_msg],
        "max_tokens": min(1500, math.ceil(target_tokens * 1.3)),
        "temperature": 0.0
    }
    resp = await _post_anthropic("/v1/messages", payload)
    if "choices" in resp and resp["choices"]:
        return resp["choices"][0]["message"]["content"].strip()
    if "completion" in resp:
        return resp["completion"].strip()
    return (text[: max(500, target_tokens * 3)] + ("..." if len(text) > 500 else ""))

async def embed_text(text: str) -> List[float]:
    if not text:
        return []
    payload = {
        "model": EMBEDDING_MODEL,
        "input": text[:3000]
    }
    resp = await _post_anthropic("/v1/embeddings", payload)
    if isinstance(resp, dict) and "data" in resp and len(resp["data"]) > 0:
        return resp["data"][0].get("embedding", [])
    return []

async def get_context7_docs(library_id: str, query: str) -> str:
    if not CONTEXT7_KEY:
        return ""
    url = f"{CONTEXT7_BASE}/context"
    headers = {"Authorization": f"Bearer {CONTEXT7_KEY}"}
    params = {"libraryId": library_id, "query": query}
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(url, headers=headers, params=params)
        r.raise_for_status()
        j = r.json()
        texts = []
        for k in ("snippets", "results", "contexts", "docs"):
            if k in j and isinstance(j[k], list):
                for item in j[k][:6]:
                    if isinstance(item, dict):
                        texts.append(item.get("text") or item.get("snippet") or str(item))
                    else:
                        texts.append(str(item))
        if texts:
            return "\n\n".join(texts)
        return str(j)
