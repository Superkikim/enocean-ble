# Roadmap

## Completed

- HACS validation and hassfest checks.
- Onboarding by QR code (scan or text), besides manual commissioning.
- Button modes per switch (Simple, Short + long, Short + hold), with Legacy kept for switches added
  before 2026.12 and a repair to choose a mode.
- Raw event entities and diagnostic sensors.
- Listening to every Bluetooth adapter and proxy.
- Translations in 11 languages.
- Canonical bus event: `enocean_ble_button_event`; `enocean_ble_button_action` kept for compatibility.
- Local branding assets integrated for HA 2026.3+ behavior.

## Next

- Release `2026.12.0`.
- Rewrite the documentation: shorter, simpler, with an example per button mode.
- Collect user feedback after release.
- Optional: remove the Legacy mode in a later version.
- Optional: expose the signal seen by each receiver for a same telegram.
