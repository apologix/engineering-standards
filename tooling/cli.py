from __future__ import annotations

import argparse
from pathlib import Path
import sys

from tooling.catalog import load_catalog
from tooling.composer import compose, load_manifest
from tooling.renderer import render_plan


def _default_catalog_root() -> Path:
    return Path(__file__).resolve().parent.parent


def cmd_validate(args: argparse.Namespace) -> int:
    root = Path(args.catalog).resolve()
    catalog, errors = load_catalog(root)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Catalog v{catalog.version} is valid: "
        f"{len(catalog.standards)} standards, "
        f"{len(catalog.profiles)} profiles, "
        f"{len(catalog.technologies)} technology guides."
    )
    return 0


def cmd_render(args: argparse.Namespace) -> int:
    root = Path(args.catalog).resolve()
    catalog, errors = load_catalog(root)
    if errors:
        print("Cannot render: catalog validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    manifest_path = Path(args.manifest).resolve()
    output_dir = Path(args.output).resolve()

    try:
        manifest = load_manifest(manifest_path)
        plan = compose(catalog, manifest)
        written = render_plan(plan, output_dir)
    except Exception as exc:
        print(f"Render failed: {exc}", file=sys.stderr)
        return 1

    print(
        f"Rendered {len(plan.standards)} standard(s) and {len(plan.technology_guides)} technology guide(s) "
        f"into {output_dir} ({len(written)} file(s) written)."
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="eng-standards",
        description="Validate engineering standards and render deterministic AI agent instructions.",
    )
    parser.add_argument(
        "--catalog",
        default=str(_default_catalog_root()),
        help="Path to the engineering-standards catalog root.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_validate = subparsers.add_parser("validate", help="Validate catalog metadata and cross-references.")
    p_validate.set_defaults(func=cmd_validate)

    p_render = subparsers.add_parser("render", help="Compose and render instructions for a project manifest.")
    p_render.add_argument("manifest", help="Path to the project standards.yaml manifest.")
    p_render.add_argument("--output", "-o", required=True, help="Target directory to write rendered files.")
    p_render.set_defaults(func=cmd_render)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
