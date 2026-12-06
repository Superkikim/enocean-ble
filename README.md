# EnOcean BLE for Home Assistant

Use **battery-free EnOcean BLE wall switches** (PTM 215B / PTM 216B) as buttons in Home Assistant.
No wiring, no batteries. The switch talks directly to Home Assistant over Bluetooth.

## What you get

- Four **button entities** per switch: `A0`, `A1`, `B0`, `B1`.
- A **button mode** per switch: one action, short + long press, or short press + hold (for dimming).
- Adding a switch by **QR code**, with your phone camera or by pasting the text.
- Optional **diagnostics**: signal, last seen, receiver, lost messages.

## Install

| Home Assistant | How |
|---|---|
| 2026.11 and later | Settings → `Marketplace` → search `EnOcean BLE Switches` → install → restart |
| Before 2026.11 | HACS → search `EnOcean BLE Switches` → download → restart |
| Manual | Copy [`custom_components/enocean_ble`](custom_components/enocean_ble) to your `custom_components` folder → restart |

## Add a switch

1. **Press any button** on the switch. It appears in Settings → Devices & Services as discovered.
2. Click **Add**.
3. Choose how: **scan the QR code**, **type the QR code text**, or **manual commissioning**.
4. Choose the **button mode**.

The QR code is on the label of the module, behind the rocker.
More details: [Adding a switch](docs/adding-a-switch.md).

## Pick a button mode

| Mode | You get | Good for |
|---|---|---|
| **Simple** | `single_press` | Toggle a light or a scene. Most reliable. |
| **Short + long** | `short_press` (under 1 s), `long_press` (1 s or more) | Two actions per button |
| **Short + hold** | `short_press`, `hold_press`, `hold_release` | Dimming while the button is held |

You can change the mode later with the **Configure** button of the switch.
More details: [Button modes](docs/button-modes.md). Automations: [Examples](docs/examples.md).

## A first automation

Toggle a light with the `A0` button (Simple mode):

```yaml
triggers:
  - trigger: event.received
    target: {entity_id: event.living_room_switch_a0}
    options: {event_type: [single_press]}
actions:
  - action: light.toggle
    target: {entity_id: light.living_room}
```

## Something does not work?

- A press does nothing, or a hold never stops: [Lost telegrams](docs/lost-telegrams.md).
- The switch does not show up, or cannot be added: [Troubleshooting](docs/troubleshooting.md).
- Switch from another system (Casambi, free@home…): [Factory reset](docs/factory-reset.md).

## Which switches work?

Any wall switch built around an EnOcean **PTM 215B** or **PTM 216B** module. Tested on real
devices: Feller EDIZIOdue BLE, JUNG BLE LS 995 SWM and BLELS990WW, Busch-Jaeger 6716 UBT, and a Gira
switch. Full list: [Compatibility](docs/compatibility.md).

## Already using this integration before 2026.12?

Your switches keep their old events in a **Legacy** mode, and a repair helps you choose a new mode.
See [Legacy mode](docs/legacy.md).

## All the docs

- [Adding a switch](docs/adding-a-switch.md)
- [Button modes](docs/button-modes.md)
- [Examples](docs/examples.md)
- [Lost telegrams](docs/lost-telegrams.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Factory reset](docs/factory-reset.md)
- [Compatibility](docs/compatibility.md)
- [Legacy mode](docs/legacy.md)
- [For developers](docs/dev/README.md)

## Credits

- [@DOABrain](https://github.com/DOABrain): onboarding from the module label QR code
  ([#4](https://github.com/Superkikim/enocean-ble/pull/4)), including OEM switches whose radio
  commissioning is disabled (Busch-Jaeger, Jung).
- [@lafriks](https://github.com/lafriks): reliability fixes
  ([#2](https://github.com/Superkikim/enocean-ble/pull/2)) and the idea of the Simple mode. His own
  continuation is [lafriks/enocean_ble](https://github.com/lafriks/enocean_ble).
- [hass-pronote](https://github.com/delphiki/hass-pronote) by [@delphiki](https://github.com/delphiki):
  the QR scan through a page served by the integration
  ([delphiki/hass-pronote#229](https://github.com/delphiki/hass-pronote/pull/229)).

## References

- [PTM 215B user manual](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/ptm-215b/user-manual-pdf/PTM-215B-User-Manual.pdf)
- [PTM 216B user manual](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/ptm-216b/user-manual-pdf/PTM-216B-User-Manual-3.pdf)
