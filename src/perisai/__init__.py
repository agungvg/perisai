"""Perisai — open-source scam guardian + agent permission checker."""
from .core import analyze, check_permission, PermissionRequest, ReceiptChain, Verdict

__all__ = ["analyze", "check_permission", "PermissionRequest", "ReceiptChain", "Verdict"]
__version__ = "0.1.0"
