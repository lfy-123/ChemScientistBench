"""Local proxy configuration for PubChem network access."""

from __future__ import annotations

import os
from typing import Any


PROXY_URL_VARIABLES = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
)
PUBCHEM_PROXY_URL_VARIABLE = "RESEARCHCHEMBENCH_PUBCHEM_PROXY_URL"
PUBCHEM_NO_PROXY_VARIABLE = "RESEARCHCHEMBENCH_PUBCHEM_NO_PROXY"
PUBCHEM_PROXY_MODE_VARIABLE = "RESEARCHCHEMBENCH_PUBCHEM_PROXY_MODE"
_DISABLED_PROXY_MODES = {"0", "false", "no", "off", "disabled"}


def configure_pubchem_proxy_environment() -> dict[str, Any]:
    """Prefer an existing proxy and never return its URL in diagnostics."""

    active = sorted(
        name for name in PROXY_URL_VARIABLES if os.environ.get(name, "").strip()
    )
    if active:
        return {"enabled": True, "source": "environment", "variables": active}

    mode = os.environ.get(PUBCHEM_PROXY_MODE_VARIABLE, "auto").strip().lower()
    if mode in _DISABLED_PROXY_MODES:
        return {"enabled": False, "source": "disabled", "variables": []}

    configured_url = os.environ.get(PUBCHEM_PROXY_URL_VARIABLE, "").strip()
    if not configured_url:
        return {"enabled": False, "source": "none", "variables": []}
    names = ["ALL_PROXY", "HTTPS_PROXY", "HTTP_PROXY"]
    for name in names:
        os.environ[name] = configured_url
    if no_proxy := os.environ.get(PUBCHEM_NO_PROXY_VARIABLE, "").strip():
        os.environ.setdefault("NO_PROXY", no_proxy)
    return {"enabled": True, "source": "pubchem_environment", "variables": names}
