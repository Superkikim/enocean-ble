# Legacy mode

## Who is concerned

Switches added **before version 2026.12**. They keep the events of earlier versions, so your
automations keep working. This is the **Legacy** mode.

Legacy has:

- the old events: `press`, `release`, `single_press`, `long_press`, `long_release`,
  `orphan_release`, `release_timeout`,
- four sensors per switch: `A0 event`, `A1 event`, `B0 event`, `B1 event`.

Legacy will be removed in a future version.

## The repair

In Settings → Repairs, each Legacy switch has a repair. It asks you to choose a [button
mode](button-modes.md).

- **Legacy is preselected** and marked as default. Leave it selected, or ignore the repair, to
  keep Legacy for now. The repair does not come back.
- The repair **lists the automations and scripts that use the switch**, to help you decide.
  It finds them from their triggers, conditions, actions and targets, and from the text of their
  configuration (an entity written inside a template).
- It **cannot** find entity names built dynamically in a template, or targets chosen by area or
  label. Check those yourself.
- Even when nothing is found, Legacy stays the default. You choose.

You can change the mode of any switch later with its **Configure** button.

## What each Legacy event becomes

| Legacy | Simple | Short + long | Short + hold |
|---|---|---|---|
| `single_press` | `single_press` | `short_press` | `short_press` |
| `long_press` | — | `long_press` | `hold_press` |
| `long_release` | — | — | `hold_release` |
| `release_timeout` | — | — | `hold_release` |
| `press` | `raw_press` | `raw_press` | `raw_press` |
| `release`, `orphan_release` | `raw_release` | `raw_release` | `raw_release` |

## What changes in an automation

- Trigger on the **event entities** (`A0`, `A1`, `B0`, `B1`) with **Event received**. The
  `A0 event` sensors are removed in the new modes.
- `long_press` now runs **on release** in Short + long. To start dimming while the button is held,
  use **Short + hold**.
- `raw_press` and `raw_release` are on the `A0 raw` entities, disabled by default.

Automations for each mode: [Examples](examples.md).
