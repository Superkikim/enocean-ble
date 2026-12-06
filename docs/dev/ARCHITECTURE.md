# Architecture

## Runtime Components

- `config_flow.py`
  - Bluetooth discovery entrypoint. Add a switch by QR code (scan or text) or by manual
    commissioning (`len=26` telegram), then choose the button mode. Also the options flow.
- `qr_onboarding.py`, `qr_scan.py`, `qr_scan_static/`
  - QR code parsing and the camera scan page.
- `__init__.py`
  - Passive BLE callback registration (every adapter and proxy), telegram parsing, sequence
    counter checks, lost-message counting, the button modes (Simple, Short + long, Short + hold,
    Legacy), event bus emission, dispatcher signal fan-out.
- `parser.py`
  - Commissioning and runtime telegram parsing.
- `crypto.py`
  - MIC/integrity validation utilities.
- `event.py`
  - Button event entities (`A0`, `A1`, `B0`, `B1`): the actions of the switch's button mode.
  - Raw event entities (`A0 raw` … `B1 raw`, disabled by default): `raw_press` and `raw_release`.
- `sensor.py`
  - Diagnostic sensors (disabled by default): signal, last seen, receiver, lost messages.
  - Legacy mode only: four enum sensors with the latest per-button event.
- `repairs.py`
  - Repair for switches still in Legacy mode (choose a mode). `usage.py` lists the automations
    and scripts that use the switch, shown in the repair.
- `mode_selector.py`, `entity.py`
  - Shared mode selector and device info.
- `const.py`
  - Domain constants, event names, button modes, thresholds.
- `translations/`
  - 11 languages, with the same keys in each (checked by the tests).

## Data Path

1. BLE advertisement is received by Home Assistant Bluetooth (every adapter and proxy that hears
   it delivers it; the first copy of a telegram is used).
2. Integration filters by configured MAC and EnOcean manufacturer data.
3. Payload is parsed and its MIC and sequence counter are checked. Gaps in the counter are
   counted as lost messages.
4. Raw events are emitted (all modes except Legacy), and the button mode turns the telegrams into
   actions (`single_press`, `short_press`, `long_press`, `hold_press`, `hold_release`), or into
   the old events in Legacy mode.
5. Each action fires on the event bus: `enocean_ble_button_event` (canonical) and
   `enocean_ble_button_action` (legacy compatibility).
6. Integration dispatches internal signals per entry: the event entities, the Legacy sensors
   and the diagnostic sensors update from them.

## Commissioning Path

1. Discovery starts the config flow.
2. The user picks QR scan, QR text or manual commissioning.
3. QR: the address and key are read from the QR code and checked against a telegram received
   from the switch. Manual: the flow waits for the commissioning telegram (`len=26`, timeout
   `120s`), validates it, then waits for an explicit `Submit`.
4. The user chooses the button mode.
5. Entry is created with `mac_address` and `security_key`, and the mode in its options.

## Device Model in HA

Device registry metadata currently uses:

- `manufacturer = "EnOcean"`
- `model = "PTM 215B/PTM 216B"`

## Logging

- Config flow trace marker: `FLOW_TRACE_V3`.
- Flow logger prefix: `[ENOCEAN_FLOW]`.
- Runtime logs include parse/filter decisions and emitted event payload context.
