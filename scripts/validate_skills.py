import re
from pathlib import Path

import yaml

SKILLS_DIR = Path("skills")
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")

errors = []
registered_names = set()

for skill_dir in sorted(SKILLS_DIR.iterdir()):
    if not skill_dir.is_dir():
        continue

    skill_file = skill_dir / "SKILL.md"

    if not skill_file.is_file():
        errors.append(f"{skill_dir}: missing SKILL.md")
        continue

    content = skill_file.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---", content, re.S)

    if not match:
        errors.append(f"{skill_file}: invalid frontmatter")
        continue

    try:
        metadata = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        errors.append(f"{skill_file}: invalid YAML: {exc}")
        continue

    name = metadata.get("name")
    description = metadata.get("description")
    version = metadata.get("metadata", {}).get("version")

    if name != skill_dir.name:
        errors.append(f"{skill_file}: name does not match directory")

    if not description:
        errors.append(f"{skill_file}: missing description")

    if not isinstance(version, str) or not SEMVER.fullmatch(version):
        errors.append(f"{skill_file}: invalid SemVer version")

    if name in registered_names:
        errors.append(f"Duplicate skill name: {name}")

    registered_names.add(name)

if errors:
    print("Skill validation failed:")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print(f"Successfully validated {len(registered_names)} skills.")