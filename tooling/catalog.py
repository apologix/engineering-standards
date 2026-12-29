from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import re
import yaml

VALID_CATEGORIES = ("universal", "engineering", "architecture")
VALID_STATUSES = ("draft", "proposed", "active", "deprecated", "retired")
VALID_NORMATIVITY = ("required", "recommended", "optional")
REQUIRED_STANDARD_FIELDS = (
    "id",
    "title",
    "category",
    "status",
    "normativity",
    "scope",
    "applies_when",
    "summary",
)
REQUIRED_SECTIONS = ("Rule", "Rationale", "Verification")


@dataclass(frozen=True)
class Standard:
    id: str
    title: str
    category: str
    status: str
    normativity: str
    scope: str
    applies_when: str
    summary: str
    capabilities: tuple[str, ...]
    depends_on: tuple[str, ...]
    conflicts_with: tuple[str, ...]
    body: str
    source_path: Path


@dataclass(frozen=True)
class Profile:
    id: str
    title: str
    description: str
    standards: tuple[str, ...]
    capabilities: tuple[str, ...]
    source_path: Path


@dataclass(frozen=True)
class TechnologyGuide:
    id: str
    title: str
    technology: str
    status: str
    implements: tuple[str, ...]
    summary: str
    body: str
    source_path: Path


@dataclass
class Catalog:
    root: Path
    version: str
    standards: dict[str, Standard] = field(default_factory=dict)
    profiles: dict[str, Profile] = field(default_factory=dict)
    technologies: dict[str, TechnologyGuide] = field(default_factory=dict)


def parse_frontmatter(text: str, path: Path) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter starting with '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    raw_meta = parts[0][4:]
    body = parts[1].lstrip("\n")
    meta = yaml.safe_load(raw_meta)
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: frontmatter must be a YAML mapping")
    return meta, body


def _as_str_tuple(value: Any, field_name: str, path: Path) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or not all(isinstance(x, str) and x.strip() for x in value):
        raise ValueError(f"{path}: '{field_name}' must be a list of non-empty strings")
    return tuple(x.strip() for x in value)


def _extract_h2_headings(body: str) -> set[str]:
    return {m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", body, re.MULTILINE)}


def load_catalog(root: Path) -> tuple[Catalog, list[str]]:
    errors: list[str] = []
    version_file = root / "VERSION"
    version = version_file.read_text(encoding="utf-8").strip() if version_file.exists() else "0.0.0"
    catalog = Catalog(root=root, version=version)

    # 1. Load standards
    standards_dir = root / "standards"
    if not standards_dir.exists():
        errors.append(f"Missing standards directory: {standards_dir}")
    else:
        for md_path in sorted(standards_dir.rglob("*.md")):
            if md_path.name.lower() == "readme.md":
                continue
            try:
                meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"), md_path)
            except Exception as exc:
                errors.append(str(exc))
                continue

            missing = [f for f in REQUIRED_STANDARD_FIELDS if not isinstance(meta.get(f), str) or not meta[f].strip()]
            if missing:
                errors.append(f"{md_path}: missing or empty required fields: {', '.join(missing)}")
                continue

            category = meta["category"].strip()
            status = meta["status"].strip()
            normativity = meta["normativity"].strip()
            std_id = meta["id"].strip()

            if category not in VALID_CATEGORIES:
                errors.append(f"{md_path}: invalid category '{category}'")
            if status not in VALID_STATUSES:
                errors.append(f"{md_path}: invalid status '{status}'")
            if normativity not in VALID_NORMATIVITY:
                errors.append(f"{md_path}: invalid normativity '{normativity}'")

            parent_dir = md_path.parent.name
            if parent_dir in VALID_CATEGORIES and parent_dir != category:
                errors.append(f"{md_path}: category '{category}' does not match directory '{parent_dir}'")

            headings = _extract_h2_headings(body)
            missing_sections = [s for s in REQUIRED_SECTIONS if s not in headings]
            if missing_sections:
                errors.append(f"{md_path}: missing required Markdown sections: {', '.join(missing_sections)}")

            try:
                capabilities = _as_str_tuple(meta.get("capabilities"), "capabilities", md_path)
                depends_on = _as_str_tuple(meta.get("depends_on"), "depends_on", md_path)
                conflicts_with = _as_str_tuple(meta.get("conflicts_with"), "conflicts_with", md_path)
            except ValueError as exc:
                errors.append(str(exc))
                continue

            if std_id in catalog.standards:
                errors.append(f"{md_path}: duplicate standard id '{std_id}'")
                continue

            catalog.standards[std_id] = Standard(
                id=std_id,
                title=meta["title"].strip(),
                category=category,
                status=status,
                normativity=normativity,
                scope=meta["scope"].strip(),
                applies_when=meta["applies_when"].strip(),
                summary=meta["summary"].strip(),
                capabilities=capabilities,
                depends_on=depends_on,
                conflicts_with=conflicts_with,
                body=body,
                source_path=md_path,
            )

    # 2. Load optional profiles
    profiles_dir = root / "profiles"
    if profiles_dir.exists():
        for yaml_path in sorted(profiles_dir.rglob("*.yaml")):
            try:
                data = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
                if not isinstance(data, dict):
                    raise ValueError(f"{yaml_path}: profile must be a YAML mapping")
                prof_id = str(data.get("id", "")).strip()
                title = str(data.get("title", "")).strip()
                description = str(data.get("description", "")).strip()
                if not prof_id or not title:
                    raise ValueError(f"{yaml_path}: profile requires 'id' and 'title'")
                stds = _as_str_tuple(data.get("standards"), "standards", yaml_path)
                caps = _as_str_tuple(data.get("capabilities"), "capabilities", yaml_path)
            except Exception as exc:
                errors.append(str(exc))
                continue

            if prof_id in catalog.profiles:
                errors.append(f"{yaml_path}: duplicate profile id '{prof_id}'")
                continue

            catalog.profiles[prof_id] = Profile(
                id=prof_id,
                title=title,
                description=description,
                standards=stds,
                capabilities=caps,
                source_path=yaml_path,
            )

    # 3. Load optional technology guides
    tech_dir = root / "technologies"
    if tech_dir.exists():
        for md_path in sorted(tech_dir.rglob("*.md")):
            if md_path.name.lower() == "readme.md":
                continue
            try:
                meta, body = parse_frontmatter(md_path.read_text(encoding="utf-8"), md_path)
                guide_id = str(meta.get("id", "")).strip()
                title = str(meta.get("title", "")).strip()
                technology = str(meta.get("technology", "")).strip()
                status = str(meta.get("status", "")).strip()
                summary = str(meta.get("summary", "")).strip()
                if not all((guide_id, title, technology, status, summary)):
                    raise ValueError(f"{md_path}: missing required technology guide fields")
                if status not in VALID_STATUSES:
                    raise ValueError(f"{md_path}: invalid status '{status}'")
                implements = _as_str_tuple(meta.get("implements"), "implements", md_path)
            except Exception as exc:
                errors.append(str(exc))
                continue

            if guide_id in catalog.technologies:
                errors.append(f"{md_path}: duplicate technology guide id '{guide_id}'")
                continue

            catalog.technologies[guide_id] = TechnologyGuide(
                id=guide_id,
                title=title,
                technology=technology,
                status=status,
                implements=implements,
                summary=summary,
                body=body,
                source_path=md_path,
            )

    # 4. Cross-reference validation
    for std in catalog.standards.values():
        for dep in std.depends_on:
            if dep not in catalog.standards:
                errors.append(f"{std.source_path}: unknown depends_on '{dep}'")
        for conflict in std.conflicts_with:
            if conflict not in catalog.standards:
                errors.append(f"{std.source_path}: unknown conflicts_with '{conflict}'")

    for prof in catalog.profiles.values():
        for std_id in prof.standards:
            if std_id not in catalog.standards:
                errors.append(f"{prof.source_path}: profile references unknown standard '{std_id}'")

    for guide in catalog.technologies.values():
        for std_id in guide.implements:
            if std_id not in catalog.standards:
                errors.append(f"{guide.source_path}: technology guide references unknown standard '{std_id}'")

    # 5. Cycle detection in depends_on
    visiting: set[str] = set()
    visited: set[str] = set()

    def _dfs(node_id: str) -> None:
        if node_id in visited or node_id not in catalog.standards:
            return
        if node_id in visiting:
            errors.append(f"Dependency cycle detected involving standard '{node_id}'")
            return
        visiting.add(node_id)
        for dep in catalog.standards[node_id].depends_on:
            _dfs(dep)
        visiting.remove(node_id)
        visited.add(node_id)

    for sid in sorted(catalog.standards):
        _dfs(sid)

    return catalog, errors
