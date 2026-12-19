"""Install a plugin's skills for Codex.

Usage: python scripts/codex_install.py <plugin> [--dest DIR]

Copies plugins/<plugin>/skills/<skill>/ to DIR/<plugin>-<skill>/ (default DIR:
~/.agents/skills, where Codex looks for user skills) and adapts SKILL.md for Codex:
the name becomes <plugin>-<skill>, /<plugin>:<skill> becomes $<plugin>-<skill>, and
${CLAUDE_PLUGIN_ROOT}/skills/<skill> becomes the installed folder. Run it again to update.
"""

import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def adapt(text: str, plugin: str, skill: str, dest: Path) -> str:
    text = re.sub(r"(?m)^name: .*$", f"name: {plugin}-{skill}", text, count=1)
    text = re.sub(rf"/{plugin}:([a-z0-9-]+)", rf"${plugin}-\1", text)
    return re.sub(
        r"\$\{CLAUDE_PLUGIN_ROOT\}/skills/([a-z0-9-]+)",
        lambda m: f"{dest.as_posix()}/{plugin}-{m[1]}",
        text,
    )


def main() -> None:
    args = sys.argv[1:]
    dest = Path.home() / ".agents" / "skills"
    if "--dest" in args:
        i = args.index("--dest")
        if i + 1 >= len(args):
            sys.exit("error: --dest needs a folder")
        dest = Path(args[i + 1]).expanduser()
        del args[i : i + 2]
    if len(args) != 1:
        sys.exit("usage: python scripts/codex_install.py <plugin> [--dest DIR]")
    plugin = args[0]
    skills = REPO / "plugins" / plugin / "skills"
    if not skills.is_dir():
        sys.exit(f"error: no plugin named {plugin!r} in {REPO / 'plugins'}")

    for src in sorted(p for p in skills.iterdir() if (p / "SKILL.md").is_file()):
        out = dest / f"{plugin}-{src.name}"
        if out.exists():
            shutil.rmtree(out)
        shutil.copytree(
            src, out, ignore=shutil.ignore_patterns("__pycache__", "users.json")
        )
        md = out / "SKILL.md"
        text = md.read_text(encoding="utf-8")
        md.write_text(adapt(text, plugin, src.name, dest), encoding="utf-8")
        print(f"installed ${plugin}-{src.name} -> {out}")


if __name__ == "__main__":
    main()
