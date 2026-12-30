"""Package skills/paper47 as a portable ZIP and a self-contained macOS installer."""
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

TOOLS = Path(__file__).resolve().parent
SKILL = TOOLS.parent / "skills" / "paper47"
DIST = TOOLS.parent / "dist"
FILES = ("SKILL.md", "agents/openai.yaml", "references/workflow.md", "scripts/score_topics.py")
TASKS_PER_MODULE = (5, 3, 4, 3, 3, 4, 4, 3, 3, 4, 3, 4, 4)


def sources():
    """Validate the task sequence and package only the intended files."""
    paths = [SKILL / rel for rel in FILES]
    for module, count in enumerate(TASKS_PER_MODULE, 1):
        path, = (SKILL / "references").glob(f"{module:02}-*.md")
        if not re.fullmatch(r"\d{2}-[a-z-]+\.md", path.name):
            raise ValueError(f"Invalid module file name: {path.name}")
        text = path.read_text(encoding="utf-8")
        actual = re.findall(r"^## (P\d{2}-\d{2}) ", text, re.MULTILINE)
        expected = [f"P{module:02}-{i:02}" for i in range(1, count + 1)]
        if actual != expected:
            raise ValueError(f"Check the task numbers in {path.name}")
        paths.append(path)
    for path in paths:
        if path.is_symlink() or SKILL.resolve() not in path.resolve().parents:
            raise ValueError(f"Unexpected source path: {path}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link and (path.parent / link.split("#")[0]).resolve() not in paths:
                    raise ValueError(f"Missing packaged link in {path.name}: {link}")
    return {p.relative_to(SKILL).as_posix(): p.read_bytes() for p in sorted(paths)}


def build():
    files = sources()
    DIST.mkdir(exist_ok=True)
    archive = DIST / "paper47.zip"
    with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as zip_file:
        for name, data in files.items():
            zip_file.writestr("paper47/" + name, data)

    payload, checksums = [], []
    for name, data in files.items():
        text = data.decode("utf-8")
        if not text.endswith("\n") or "PAPER47_END_FILE" in text:
            raise ValueError(f"Cannot embed {name} in a shell heredoc")
        payload.append(f"/bin/cat > '{name}' <<'PAPER47_END_FILE'\n{text}PAPER47_END_FILE\n")
        checksums.append(f"{sha256(data).hexdigest()}  {name}\n")
    payload.append("/usr/bin/shasum -a 256 -c --quiet --strict <<'PAPER47_SHA256'\n")
    installer = DIST / "Install-Paper47.command"
    template = (TOOLS / "installer.sh.in").read_text(encoding="utf-8")
    content = template.replace("@@PAPER47_PAYLOAD@@\n", "".join(payload + checksums))
    installer.write_bytes(content.encode("utf-8"))
    installer.chmod(0o755)

    sums = [f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in (installer, archive)]
    (DIST / "SHA256SUMS").write_bytes("".join(sums).encode("ascii"))
    print(f"Packaged {len(files)} files in {DIST}")


if __name__ == "__main__":
    build()
