# Troubleshooting

## The switch does not appear

Press any button on the switch. It then shows up as a discovered device in
Settings → Devices & Services. Check that a Bluetooth adapter or proxy is in range.

## The switch is discovered but cannot be added

- **Manual commissioning**: keep the switch close to the Bluetooth receiver. Follow the exact
  button sequence. When the confirmation screen appears, press **another** button (not
  button 1), then click Submit. If it times out, try again.
- **QR code**: read the message shown. The most common one is a key that no longer matches: the
  switch was set up by another system. See [Factory reset](factory-reset.md).
- Commissioning never starts: the radio commissioning may be disabled by an OEM setting. Use the
  QR code, or do a [factory reset](factory-reset.md).

## The switch comes back right after I delete it

It is probably still in commissioning mode and keeps sending commissioning telegrams. Press
another button of the switch to leave commissioning mode, then delete and add it again.

## My automation does not run

- In Simple, Short + long and Short + hold modes, use the **Event received** trigger on the button
  entities (`A0`, `A1`, `B0`, `B1`).
- The `sensor.<device>_<button>_event` sensors exist only in [Legacy mode](legacy.md).
- Look at the real events in Developer Tools → Events, with `enocean_ble_button_event`.

## A press is missed, or a hold never stops

See [Lost telegrams](lost-telegrams.md).

## I see names in French, but my user is in English

The names of the raw and diagnostic entities follow the language of the Home Assistant **server**
(Settings → System → General), not the language of your user profile. Dialogs follow your user
profile.

## Debug logs

Enable debug for `custom_components.enocean_ble` and look for `FLOW_TRACE_V3` and the runtime
parser lines.
