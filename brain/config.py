"""Config loader for AI Brain source paths and workspace root."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class MarkdownSourceConfig:
    path: Path
    project: str
    default_status: str = "proven"
    category: str = "findings"
    label: str = ""
    interim: bool = False
    optional: bool = False


@dataclass(frozen=True)
class DesktopProjectConfig:
    name: str
    slug: str
    path: Path
    source_prefix: str


@dataclass(frozen=True)
class BrainConfig:
    root: Path
    timezone: str
    tracker_db: Path | None
    markdown_docs: list[MarkdownSourceConfig] = field(default_factory=list)
    desktop_projects: list[DesktopProjectConfig] = field(default_factory=list)

    @property
    def notes_dir(self) -> Path:
        return self.root / "notes"

    @property
    def inbox_dir(self) -> Path:
        return self.root / "inbox"

    @property
    def index_dir(self) -> Path:
        return self.root / "index"

    @property
    def index_db(self) -> Path:
        return self.index_dir / "brain.sqlite"

    @property
    def map_dir(self) -> Path:
        return self.root / "map"


def default_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_config(config_path: str | Path | None = None, root_override: str | Path | None = None) -> BrainConfig:
    env_cfg = os.environ.get("BRAIN_CONFIG")
    root = Path(root_override).resolve() if root_override else default_repo_root()
    cfg_file = Path(config_path).resolve() if config_path else (Path(env_cfg).resolve() if env_cfg else root / "config.json")

    if not cfg_file.exists():
        return BrainConfig(root=root, timezone="Europe/Berlin", tracker_db=None)

    data = json.loads(cfg_file.read_text(encoding="utf-8"))
    sources = data.get("sources", {})
    raw_db = sources.get("tracker_db")
    tracker_db = Path(raw_db).expanduser() if raw_db else None
    if tracker_db and not tracker_db.is_absolute():
        tracker_db = (cfg_file.parent / tracker_db).resolve()

    md_docs: list[MarkdownSourceConfig] = []
    for entry in sources.get("markdown_docs", []):
        p = Path(entry["path"]).expanduser()
        if not p.is_absolute():
            p = (cfg_file.parent / p).resolve()
        md_docs.append(
            MarkdownSourceConfig(
                path=p,
                project=entry.get("project", "general"),
                default_status=entry.get("default_status", "proven"),
                category=entry.get("category", "findings"),
                label=entry.get("label", p.stem),
                interim=bool(entry.get("interim", False)),
                optional=bool(entry.get("optional", False)),
            )
        )

    desktop_projects: list[DesktopProjectConfig] = []
    for entry in sources.get("desktop_projects", []):
        p = Path(entry["path"]).expanduser()
        if not p.is_absolute():
            p = (cfg_file.parent / p).resolve()
        desktop_projects.append(
            DesktopProjectConfig(
                name=entry["name"],
                slug=entry.get("slug", entry["name"].lower()),
                path=p,
                source_prefix=entry.get("source_prefix", f"desktop/{entry['name']}"),
            )
        )

    return BrainConfig(
        root=root,
        timezone=data.get("timezone", "Europe/Berlin"),
        tracker_db=tracker_db,
        markdown_docs=md_docs,
        desktop_projects=desktop_projects,
    )
