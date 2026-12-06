"""Every translation file has the same keys, and every key the code uses exists."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from custom_components.enocean_ble.event import (
    BUTTONS,
    EnOceanBleButtonEventEntity,
    EnOceanBleRawEventEntity,
)
from custom_components.enocean_ble.sensor import (
    EnOceanBleButtonEventSensor,
    EnOceanBleLastSeenSensor,
    EnOceanBleLostMessagesSensor,
    EnOceanBleReceiverSensor,
    EnOceanBleSignalSensor,
)

TRANSLATIONS = Path(__file__).resolve().parents[1] / "custom_components/enocean_ble/translations"
FILES = sorted(TRANSLATIONS.glob("*.json"))


def _keys(data: dict[str, Any], prefix: str = "") -> set[str]:
    keys: set[str] = set()
    for key, value in data.items():
        keys.add(prefix + key)
        if isinstance(value, dict):
            keys |= _keys(value, f"{prefix}{key}.")
    return keys


def test_all_languages_are_present() -> None:
    assert [f.stem for f in FILES] == ["cs", "de", "en", "es", "fr", "it", "nl", "pl", "pt-BR", "pt", "sv"]


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_same_keys_as_english(path: Path) -> None:
    english = _keys(json.loads((TRANSLATIONS / "en.json").read_text(encoding="utf-8")))
    assert _keys(json.loads(path.read_text(encoding="utf-8"))) == english


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_entity_names_and_placeholders_are_translated(path: Path) -> None:
    entry = SimpleNamespace(unique_id="E2:15:00:00:19:B8")
    entities: list[Any] = [
        EnOceanBleRawEventEntity(entry, BUTTONS[0]),  # type: ignore[arg-type]
        EnOceanBleButtonEventSensor(entry, BUTTONS[0]),  # type: ignore[arg-type]
        EnOceanBleSignalSensor(entry),  # type: ignore[arg-type]
        EnOceanBleLastSeenSensor(entry),  # type: ignore[arg-type]
        EnOceanBleReceiverSensor(entry),  # type: ignore[arg-type]
        EnOceanBleLostMessagesSensor(entry),  # type: ignore[arg-type]
    ]
    translations = json.loads(path.read_text(encoding="utf-8"))["entity"]
    for entity in entities:
        domain = "event" if isinstance(entity, EnOceanBleButtonEventEntity) else "sensor"
        name = translations[domain][entity.translation_key]["name"]
        for placeholder in getattr(entity, "translation_placeholders", {}):
            assert "{" + placeholder + "}" in name


# --- Links to the examples page ---------------------------------------------------------

_EXAMPLES_URL = "https://github.com/Superkikim/enocean-ble/blob/main/docs/examples.md"
_DIALOGS = (
    ("config", "step", "button_mode"),
    ("options", "step", "init"),
    ("issues", "legacy_button_mode", "fix_flow", "step", "confirm"),
    ("issues", "legacy_button_mode", "fix_flow", "step", "confirm_unused"),
)


def _anchors(markdown: str) -> set[str]:
    """GitHub anchors of the headings: lowercase, no punctuation, spaces become hyphens."""
    anchors: set[str] = set()
    for line in markdown.splitlines():
        if line.startswith("#"):
            title = line.lstrip("#").strip().lower()
            anchors.add("".join(c for c in title if c.isalnum() or c in " -").replace(" ", "-"))
    return anchors


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_dialogs_link_to_existing_examples(path: Path) -> None:
    import re

    anchors = _anchors((TRANSLATIONS.parent.parent.parent / "docs" / "examples.md").read_text(encoding="utf-8"))
    data = json.loads(path.read_text(encoding="utf-8"))
    for dialog in _DIALOGS:
        node = data
        for key in dialog:
            node = node[key]
        links = re.findall(re.escape(_EXAMPLES_URL) + r"#([a-z-]+)", node["description"])
        assert len(links) == 3, (path.stem, dialog)
        assert set(links) <= anchors, (path.stem, dialog, set(links) - anchors)
