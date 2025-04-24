from typing import Dict, List


WEAK_VERBS = {
    "helped": "contributed to",
    "worked on": "delivered",
    "participated in": "supported",
    "responsible for": "owned",
    "did": "implemented",
    "made": "built",
}


def normalize_bullets(lines: List[str]) -> List[str]:
    out: List[str] = []
    for ln in lines:
        s = ln.strip()
        if not s:
            out.append("")
            continue
        if s.startswith("- ") or s.startswith("* "):
            out.append("- " + s[2:].strip())
        else:
            out.append("- " + s)
    return out


def upgrade_verbs(text: str) -> str:
    t = text
    for weak, strong in WEAK_VERBS.items():
        t = t.replace(weak, strong)
        t = t.replace(weak.capitalize(), strong.capitalize())
    return t


def nudge_quantification(line: str) -> str:
    # If a bullet lacks numbers, hint at impact placeholders
    if "- " in line and not any(ch.isdigit() for ch in line):
        if line.endswith("."):
            return line + " (quantified impact where possible)"
        return line + " (quantified impact where possible)"
    return line


def apply_role_keywords(text: str, profile: Dict[str, List[str]]) -> str:
    # Append a subtle keyword footer for ATS matching in plaintext
    extra = profile.get("keywords", [])
    if not extra:
        return text
    footer = "\n\nKeywords: " + ", ".join(sorted(set(extra))) + "\n"
    return text.rstrip() + footer


def polish_text(raw: str, profile: Dict[str, List[str]], fmt: str = "md") -> str:
    lines = raw.splitlines()
    # Pass 1: normalize bullets
    norm = normalize_bullets(lines)
    # Pass 2: upgrade weak verbs
    upgraded = upgrade_verbs("\n".join(norm))
    # Pass 3: add quantification hints where missing
    final_lines = [nudge_quantification(ln) for ln in upgraded.splitlines()]
    out = "\n".join(final_lines)
    # Pass 4: apply role keywords
    out = apply_role_keywords(out, profile)
    if fmt == "md":
        return out
    # Plaintext: remove Markdown-only niceties if any (minimal for v0)
    return out.replace("**", "")

