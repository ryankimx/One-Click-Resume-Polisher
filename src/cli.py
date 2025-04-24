import argparse
from pathlib import Path
from .pipeline import polish_text
from .profiles import load_profile


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="polish-resume", description="Polish a resume for a target role")
    p.add_argument("input", help="Path to resume (md or txt)")
    p.add_argument("--role", default="backend", help="Target role profile")
    p.add_argument("--format", dest="fmt", default="md", choices=["md", "txt"], help="Output format")
    p.add_argument("--out", default=None, help="Output path (defaults to <input>.polished.<ext>)")
    args = p.parse_args(argv)

    raw = Path(args.input).read_text(encoding="utf-8")
    profile = load_profile(args.role)
    result = polish_text(raw, profile, fmt=args.fmt)

    out_path = args.out
    if not out_path:
        ext = "md" if args.fmt == "md" else "txt"
        out_path = str(Path(args.input).with_suffix(f".polished.{ext}"))
    Path(out_path).write_text(result, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

