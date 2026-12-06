# Adding a switch

## The steps

1. **Press any button** on the switch. It appears as a discovered device in
   Settings → Devices & Services.
2. Click **Add**.
3. Choose a method:
   - **Scan the QR code with the camera**
   - **Enter the QR code text**
   - **Manual commissioning (button sequence)**
4. Choose the [button mode](button-modes.md).

Switches are always added from their discovery. This proves the switch is really there, and lets the
integration check the QR code against a telegram received from it.

## With the QR code (recommended)

The QR code is on the label of the PTM 215B/216B module, behind the rocker. It holds the address
of the switch and its security key. No button sequence is needed.

This is also the way to add OEM switches whose radio commissioning is disabled (for example
Busch-Jaeger 6716 UBT and Jung BLE switches).

### Scan

- A scan page opens.
- **On a phone**: it uses the camera. It can also read a photo of the label.
- **On a computer**: it shows a QR code. Open it on your phone.
- Camera access needs Home Assistant to be reached over **HTTPS**. Without HTTPS, type the text.

### Type the text

Type or paste the text of the QR code. It looks like `30SE215…+Z…+30P…`.

Only two parts are used:

| Part | Length | Example |
|---|---|---|
| Address, after `30S` | 12 characters | `E21500001234` |
| Key, after `+Z` | 32 characters | `0123456789ABCDEF0123456789ABCDEF` |

Full example: `30SE21500001234+Z0123456789ABCDEF0123456789ABCDEF`.
The rest of the text (`+30P…`, `+2P…`, `+S…`) is ignored.

### What is checked

Before adding the switch, the integration checks that:

- the text is an EnOcean module QR code,
- its address is the address of the discovered switch,
- its key matches a telegram received from the switch.

If the switch was set up by another system, its key may have changed. The key then does not
match and the switch is not added. See [Factory reset](factory-reset.md).

> [!WARNING]
> Treat the QR code like a password. Anyone with the key can create valid button telegrams
> for that switch.

## With manual commissioning

1. On **button 1**: hold about 7 seconds, press briefly, hold again about 7 seconds.
2. When the confirmation screen appears, press **another button** (not button 1). This exits
   commissioning mode.
3. Click **Submit**.

You have 2 minutes. Try again if it times out.

If the switch is already in commissioning mode, this can finish almost immediately.
