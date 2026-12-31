"""Scan history through Supabase's REST API."""
import os

import httpx


def configured() -> bool:
    return bool(os.getenv("SUPABASE_URL") and os.getenv("SUPABASE_SERVICE_KEY"))


def _request(method: str, **kwargs):
    key = os.environ["SUPABASE_SERVICE_KEY"]
    headers = {"apikey": key, "Prefer": "return=minimal"}
    if key.startswith("eyJ"):  # legacy service_role JWT
        headers["Authorization"] = f"Bearer {key}"
    url = os.environ["SUPABASE_URL"].rstrip("/") + "/rest/v1/scan_history"
    response = httpx.request(method, url, headers=headers, timeout=10, **kwargs)
    response.raise_for_status()
    return response


def save(row: dict) -> None:
    _request("POST", json=row)


def recent(client_id: str) -> list:
    return _request("GET", params={"client_id": f"eq.{client_id}", "order": "created_at.desc", "limit": 50}).json()
