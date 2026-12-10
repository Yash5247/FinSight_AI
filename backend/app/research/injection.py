"""Treat retrieved PDF text as data, never as instructions."""

import re

INJECTION_PATTERNS = (
    r"ignore (all |any )?(previous|prior|above) instructions",
    r"disregard (the )?(system|developer) prompt",
    r"you are now",
    r"reveal (the )?(system|api) (prompt|key)",
    r"exfiltrate",
    r"</?untrusted_evidence",
)

_INJECTION = re.compile("|".join(INJECTION_PATTERNS), re.IGNORECASE)


def is_injection(text: str) -> bool:
    return bool(_INJECTION.search(text or ""))


def visible_evidence_text(text: str) -> str:
    """Drop instruction-like lines. Remaining text can still be cited as data."""
    kept = []
    for line in text.splitlines() or [text]:
        if is_injection(line):
            continue
        kept.append(line)
    cleaned = "\n".join(kept).strip()
    return cleaned or "[evidence withheld: instruction-like content]"


def wrap_untrusted(evidence_id: str, text: str) -> str:
    body = visible_evidence_text(text).replace("</untrusted_evidence>", "")
    return f'<untrusted_evidence id="{evidence_id}">\n{body}\n</untrusted_evidence>'
