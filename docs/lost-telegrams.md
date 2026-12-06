# Lost telegrams

A press does nothing, or a hold never stops? A telegram was probably lost on the way.

## Why it happens

The switch is powered by your press, so its Bluetooth signal is weak and short.

- It sends **one telegram when you press** and **one when you release**.
- It sends **nothing while you hold** the button.
- Every telegram has a number. The integration sees when a number is missing.

When the release is lost, Home Assistant cannot tell it from a button still held.

## What each mode does

| Mode | If the press is lost | If the release is lost |
|---|---|---|
| **Simple** | Recovered from the release | Nothing is lost: it runs on the press |
| **Short + long** | The action is lost | The action is lost |
| **Short + hold** | The action is lost | The hold ends at the next telegram of the switch, or after 8 seconds |

A wrong action never runs: at worst the action is lost.

## How to see it

Enable these sensors on the device page of the switch (they are disabled by default):

- **Lost messages**: how many telegrams no receiver got.
- **Receiver**: which adapter or proxy heard the last telegram first.
- **Signal**: signal strength of that telegram.

A signal below about −80 dBm is weak.

## How to fix it

1. **Let ESPHome proxies listen all the time.** By default they listen about 10 % of the time and
   miss the short burst of the switch. Set the scan window equal to the interval:

   ```yaml
   esp32_ble_tracker:
     scan_parameters:
       interval: 1100ms
       window: 1100ms
   ```

2. **Use Home Assistant 2026.10 or later.** The integration then listens to every Bluetooth
   adapter and proxy, so a telegram is lost only if all of them miss it. Before 2026.10, Home
   Assistant delivers only the telegrams of the one receiver it picked for the switch.

3. **Put a Bluetooth proxy near the switch.** Passive proxies work. The farther a receiver is, the
   more telegrams it misses.

4. **Install several proxies in the house**, so every switch has at least one close to it, with a
   clear line of sight.

5. **Mind your body.** At 2.4 GHz, a body blocks the signal. If you stand between the switch and
   the only receiver, the telegram is lost. A second receiver on another side helps.

## Which receiver is used?

The **Receiver** sensor shows the **first** receiver that delivered the telegram, not the one with
the best signal. A receiver on the Home Assistant server often wins the race, even when a proxy is
closer. The proxy still helps when the server misses a telegram.
