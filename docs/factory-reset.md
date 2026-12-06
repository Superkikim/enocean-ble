# Factory reset

## When you need it

- The switch was used in **another ecosystem** (Casambi, free@home…) and its key no longer
  matches.
- Auto-commissioning never starts, or never yields a commissioning telegram.

If the switch has a QR code and the key is still the original one, you do not need a reset.
Use the QR code instead: [Adding a switch](adding-a-switch.md).

> [!WARNING]
> Some manufacturers customize commissioning and radio behavior over NFC (commissioning mode,
> addressing, security parameters…). A factory reset restores the EnOcean **default** settings.
> Afterwards, joining the original system again may need re-provisioning, and in some setups it
> may no longer be possible without the manufacturer's tools.

## How to reset

1. Remove the rocker and the housing to reach the contacts of the module.
2. Press the four contacts `A0 + A1 + B0 + B1` together.
3. While holding them, press the energy bow.
4. Keep the energy bow pressed for **at least 10 seconds**.
5. Release, then add the switch again.

![PTM 21xB contact map and energy bow](../assets/docs/ptm21xb_contacts_readme.png)

Tip: it is tricky. Hold the four contacts with one hand (or a small non-conductive tool) and press
the energy bow with the other hand.

## Casambi

With Casambi, the switch may not show up in Home Assistant. Reset it. You can then remove it from
the Casambi app (swipe it to the left, then Delete). You can add it back to the Casambi network
later. This was tested during development.
