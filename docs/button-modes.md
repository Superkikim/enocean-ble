# Button modes

Each switch has a **button mode**. You choose it when you add the switch. You can change it later
with the **Configure** button of the switch.

## The three modes

| Mode | Actions | When the action runs |
|---|---|---|
| **Simple** | `single_press` | As soon as you press |
| **Short + long** | `short_press`, `long_press` | When you release. Under 1 s is short, 1 s or more is long. |
| **Short + hold** | `short_press`, `hold_press`, `hold_release` | Short: on release, under 1 s. Hold: at 1 s, while held. `hold_release`: when you let go. |

The actions of one mode never add up. A long press or a hold never also triggers `short_press`.

### Which one?

- **Simple**: one reliable action per button. Toggle a light, activate a scene.
- **Short + long**: two actions per button. For example two scenes.
- **Short + hold**: a short press toggles, holding adjusts continuously. Brightness, volume.

### Mode names in each language

This documentation uses the English names. Home Assistant shows them in its language:

| Language | Simple | Short + long | Short + hold | Legacy |
|---|---|---|---|---|
| cs | Jednoduchý | Krátký + dlouhý | Krátký + držení | Starý |
| de | Einfach | Kurz + lang | Kurz + halten | Legacy |
| en | Simple | Short + long | Short + hold | Legacy |
| es | Simple | Corto + largo | Corto + mantener | Antiguo |
| fr | Simple | Court + long | Court + maintien | Ancien |
| it | Semplice | Breve + lunga | Breve + tenuta | Precedente |
| nl | Eenvoudig | Kort + lang | Kort + vasthouden | Oud |
| pl | Prosty | Krótkie + długie | Krótkie + przytrzymanie | Starszy |
| pt | Simples | Curto + longo | Curto + manter | Antigo |
| pt-BR | Simples | Curto + longo | Curto + segurar | Antigo |
| sv | Enkel | Kort + lång | Kort + håll | Äldre |

## Examples

Examples of automations for each mode are on their own page: [Examples](examples.md).

## Entities of a switch

| Entity | What it is | Default |
|---|---|---|
| `A0`, `A1`, `B0`, `B1` | Event entity of each button: the actions of the mode | enabled |
| `A0 raw` … `B1 raw` | Every press and release as received: `raw_press`, `raw_release` | disabled |
| `Signal` | Signal strength of the last telegram (dBm) | disabled |
| `Last seen` | Time of the last telegram | disabled |
| `Receiver` | Bluetooth adapter or proxy that received the last telegram first | disabled |
| `Lost messages` | Telegrams no receiver got | disabled |

Enable the disabled ones on the device page of the switch.

The names of the raw and diagnostic entities follow the language of the Home Assistant **server**.
The button entities are always `A0`, `A1`, `B0`, `B1`, like the buttons of the switch.

## Event data

| Field | Meaning |
|---|---|
| `button` | `A0`, `A1`, `B0` or `B1` |
| `rssi` | Signal strength |
| `receiver` | Adapter or proxy that received the telegram first |
| `sequence_counter` | Counter of the switch |
| `mac_address` | Address of the switch |
| `reason` | Only on `hold_release`: `release`, `timeout` or `next_telegram` |
| `press_lost` | Only on `raw_release`: the matching press was lost |

The same events are also fired on the Home Assistant event bus as `enocean_ble_button_event`
(and `enocean_ble_button_action`, kept for compatibility).
