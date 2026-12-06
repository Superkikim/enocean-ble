# For developers

Technical notes about `enocean_ble`. User documentation is in [`docs/`](../README.md).

## Pages

- [`PROJECT.md`](PROJECT.md): scope and limits.
- [`ARCHITECTURE.md`](ARCHITECTURE.md): components and data path.
- [`CONFIG_FLOW.md`](CONFIG_FLOW.md): config flow, options flow, repair.
- [`FLOW_TRACE_V3.md`](FLOW_TRACE_V3.md): debug trace of the commissioning flow.
- [`ROADMAP.md`](ROADMAP.md): what is done and what is next.

## Security

- Device security keys are stored in config entries.
- Keys must never be logged in clear text.
- Telegram authentication uses AES-128 CCM MIC verification.

## Set up

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements_dev.txt
```

## Checks

The CI runs these. Run exactly these before pushing:

```bash
ruff check .
mypy custom_components tests
pytest -q
python scripts/check_manifest.py
```

## Translations

The 11 languages in `custom_components/enocean_ble/translations/` must have the same keys. The
tests check it. Entity names, the repair and the mode names are translated.
