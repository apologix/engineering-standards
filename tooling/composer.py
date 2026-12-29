from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import yaml

from tooling.catalog import Catalog, Standard, TechnologyGuide, VALID_CATEGORIES

CATEGORY_ORDER = {cat: idx for idx, cat in enumerate(VALID_CATEGORIES)}
SUPPORTED_AGENTS = ("agents", "claude", "gemini")


@dataclass(frozen=True)
class DeclaredTechnology:
    name: str
    framework: str | None = None
    notes: str | None = None


@dataclass(frozen=True)
class Exclusion:
    id: str
    reason: str


@dataclass(frozen=True)
class ProjectManifest:
    name: str
    description: str
    catalog_version: str | None
    include_universal: bool
    profiles: tuple[str, ...]
    capabilities: tuple[str, ...]
    standards: tuple[str, ...]
    technologies: tuple[DeclaredTechnology, ...]
    exclusions: tuple[Exclusion, ...]
    project_rules: str | None
    agents: tuple[str, ...]
    manifest_path: Path


@dataclass(frozen=True)
class ComposedPlan:
    manifest: ProjectManifest
    catalog_version: str
    standards: tuple[Standard, ...]
    technology_guides: tuple[TechnologyGuide, ...]
    exclusions: tuple[Exclusion, ...]
    requested_capabilities: tuple[str, ...]


def load_manifest(path: Path) -> ProjectManifest:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"{path}: project manifest must be a YAML mapping")

    project = raw.get("project")
    if not isinstance(project, dict) or not str(project.get("name", "")).strip():
        raise ValueError(f"{path}: 'project.name' is required")

    def _str_list(key: str, default: tuple[str, ...] = ()) -> tuple[str, ...]:
        val = raw.get(key)
        if val is None:
            return default
        if not isinstance(val, list) or not all(isinstance(x, str) and x.strip() for x in val):
            raise ValueError(f"{path}: '{key}' must be a list of non-empty strings")
        return tuple(x.strip() for x in val)

    techs_raw = raw.get("technologies") or []
    if not isinstance(techs_raw, list):
        raise ValueError(f"{path}: 'technologies' must be a list")
    technologies: list[DeclaredTechnology] = []
    for item in techs_raw:
        if isinstance(item, str) and item.strip():
            technologies.append(DeclaredTechnology(name=item.strip()))
        elif isinstance(item, dict) and str(item.get("name", "")).strip():
            technologies.append(
                DeclaredTechnology(
                    name=str(item["name"]).strip(),
                    framework=str(item["framework"]).strip() if item.get("framework") else None,
                    notes=str(item["notes"]).strip() if item.get("notes") else None,
                )
            )
        else:
            raise ValueError(f"{path}: each technology entry must be a string or mapping with 'name'")

    exclusions_raw = raw.get("exclusions") or []
    if not isinstance(exclusions_raw, list):
        raise ValueError(f"{path}: 'exclusions' must be a list")
    exclusions: list[Exclusion] = []
    for item in exclusions_raw:
        if not isinstance(item, dict):
            raise ValueError(f"{path}: each exclusion must be a mapping with 'id' and 'reason'")
        exc_id = str(item.get("id", "")).strip()
        reason = str(item.get("reason", "")).strip()
        if not exc_id or not reason:
            raise ValueError(f"{path}: exclusion requires non-empty 'id' and 'reason'")
        exclusions.append(Exclusion(id=exc_id, reason=reason))

    agents = _str_list("agents", default=("agents",))
    for agent in agents:
        if agent not in SUPPORTED_AGENTS:
            raise ValueError(f"{path}: unsupported agent '{agent}' (supported: {', '.join(SUPPORTED_AGENTS)})")

    project_rules = raw.get("project_rules")
    if project_rules is not None and (not isinstance(project_rules, str) or not project_rules.strip()):
        raise ValueError(f"{path}: 'project_rules' must be a non-empty string path")

    return ProjectManifest(
        name=str(project["name"]).strip(),
        description=str(project.get("description", "")).strip(),
        catalog_version=str(raw["catalog_version"]).strip() if raw.get("catalog_version") else None,
        include_universal=bool(raw.get("include_universal", True)),
        profiles=_str_list("profiles"),
        capabilities=_str_list("capabilities"),
        standards=_str_list("standards"),
        technologies=tuple(technologies),
        exclusions=tuple(exclusions),
        project_rules=project_rules.strip() if project_rules else None,
        agents=agents,
        manifest_path=path,
    )


def compose(catalog: Catalog, manifest: ProjectManifest) -> ComposedPlan:
    selected_ids: set[str] = set()
    effective_capabilities: set[str] = set(manifest.capabilities)

    # 1. Universal baseline
    if manifest.include_universal:
        for std in catalog.standards.values():
            if std.category == "universal" and std.status == "active":
                selected_ids.add(std.id)

    # 2. Optional profiles
    for prof_id in manifest.profiles:
        if prof_id not in catalog.profiles:
            raise ValueError(f"Unknown profile '{prof_id}' in {manifest.manifest_path}")
        profile = catalog.profiles[prof_id]
        selected_ids.update(profile.standards)
        effective_capabilities.update(profile.capabilities)

    # 3. Capability-matched active standards
    if effective_capabilities:
        for std in catalog.standards.values():
            if std.status == "active" and effective_capabilities.intersection(std.capabilities):
                selected_ids.add(std.id)

    # 4. Explicit standard IDs
    for std_id in manifest.standards:
        if std_id not in catalog.standards:
            raise ValueError(f"Unknown standard '{std_id}' in {manifest.manifest_path}")
        selected_ids.add(std_id)

    # 5. Transitive dependencies
    queue = list(selected_ids)
    while queue:
        current = queue.pop()
        for dep in catalog.standards[current].depends_on:
            if dep not in selected_ids:
                selected_ids.add(dep)
                queue.append(dep)

    # 6. Apply documented exclusions
    excluded_ids: set[str] = set()
    for exc in manifest.exclusions:
        if exc.id not in catalog.standards:
            raise ValueError(f"Exclusion references unknown standard '{exc.id}' in {manifest.manifest_path}")
        excluded_ids.add(exc.id)
    selected_ids -= excluded_ids

    # 7. Conflict detection
    for std_id in sorted(selected_ids):
        std = catalog.standards[std_id]
        for conflict in std.conflicts_with:
            if conflict in selected_ids:
                raise ValueError(f"Standard conflict detected between '{std_id}' and '{conflict}'")

    ordered_standards = tuple(
        sorted(
            (catalog.standards[sid] for sid in selected_ids),
            key=lambda s: (CATEGORY_ORDER.get(s.category, 99), s.id),
        )
    )

    # 8. Optional technology guides (zero coupling: unknown technologies are valid with 0 guides)
    declared_tech_names = {t.name.lower() for t in manifest.technologies}
    declared_tech_names.update(t.framework.lower() for t in manifest.technologies if t.framework)

    matched_guides = tuple(
        sorted(
            (
                guide
                for guide in catalog.technologies.values()
                if guide.status == "active"
                and guide.technology.lower() in declared_tech_names
                and (not guide.implements or selected_ids.intersection(guide.implements))
            ),
            key=lambda g: g.id,
        )
    )

    return ComposedPlan(
        manifest=manifest,
        catalog_version=catalog.version,
        standards=ordered_standards,
        technology_guides=matched_guides,
        exclusions=manifest.exclusions,
        requested_capabilities=tuple(sorted(effective_capabilities)),
    )
