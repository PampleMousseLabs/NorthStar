"""Shared location resolver for the XBRL research caches."""

import os
from pathlib import Path


def xbrl_cache_root(local_default: Path) -> Path:
    """Return the configured XBRL cache root, or the original local path."""
    configured = os.environ.get("NORTHSTAR_XBRL_CACHE_ROOT")

    if not configured:
        return local_default

    root = Path(configured).expanduser()

    mounted = any(parent.is_mount() for parent in (root, *root.parents))
    if not root.is_dir() or not mounted:
        raise RuntimeError(
            "NORTHSTAR_XBRL_CACHE_ROOT is configured, but the cache "
            f"directory or its mounted filesystem is unavailable: {root}"
        )

    return root
