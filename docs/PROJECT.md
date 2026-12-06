# Project Overview

## Name

`enocean_ble` - Home Assistant custom integration for EnOcean BLE kinetic switches based on `PTM 215B/PTM 216B`.

## Goal

Provide reliable passive BLE reception of button telegrams and expose them in Home Assistant with UX-friendly automation options.

## Supported Scope

- Discovery-driven onboarding: QR code (scan or text) or manual commissioning (`len=26` telegram).
- Runtime telegram parsing, MIC validation and sequence counter checks.
- Button modes, chosen per switch: Simple, Short + long, Short + hold, and Legacy (switches added
  before 2026.11, with a repair to choose another mode).
- Event entities for `A0`, `A1`, `B0`, `B1`, plus raw event entities (disabled by default).
- Diagnostic sensors: signal, last seen, receiver, lost messages (disabled by default).
- Bus events: `enocean_ble_button_event` (recommended), `enocean_ble_button_action` (legacy).
- Event types by mode:
  - Simple: `single_press`
  - Short + long: `short_press`, `long_press`
  - Short + hold: `short_press`, `hold_press`, `hold_release`
  - Raw (all modes except Legacy): `raw_press`, `raw_release`
  - Legacy: `press`, `release`, `single_press`, `long_press`, `long_release`, `orphan_release`,
    `release_timeout`
- Translations in 11 languages.

## Non-Goals / Limits

- No BLE GATT write/configuration to switches.
- No remote factory reset.
- Delivery of radio events depends on BLE environment quality (2.4 GHz interference, distance,
  attenuation). More Bluetooth receivers near the switch means fewer lost telegrams.

## Repository Layout

- `custom_components/enocean_ble`: integration implementation.
- `tests`: unit tests.
- `scripts`: helper scripts.
- `docs`: technical docs.
- `local_resources`: local-only files, not tracked.
