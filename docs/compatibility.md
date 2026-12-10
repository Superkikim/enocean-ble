# Compatibility

## In short

- Any wall switch built around an EnOcean **PTM 215B** or **PTM 216B** module should work.
- Tested by users on real devices:
  - **Feller EDIZIOdue BLE**
  - **JUNG BLE LS 995 SWM** ([#1](https://github.com/Superkikim/enocean-ble/issues/1))
  - **JUNG BLELS990WW**, added with its QR code ([#4](https://github.com/Superkikim/enocean-ble/pull/4))
  - **Busch-Jaeger 6716 UBT**, added with its QR code (#4)
  - **[Gira 246103](https://katalog.gira.de/nl-NL/datenblatt/246103)**, added with the button sequence (#4)
- Not every product labeled "EnOcean" is Bluetooth. This integration needs **BLE at 2.4 GHz**.
  Sub-GHz EnOcean products (868/902 MHz) and Zigbee Green Power (PTM 215Z/216Z) are out of scope.
- Compatibility is not guaranteed if the NFC/BLE settings of the product were customized.

## PTM 215B and PTM 216B

| | PTM 215B | PTM 216B |
|---|---|---|
| Radio | Bluetooth Low Energy, 2.4 GHz | Bluetooth Low Energy, 2.4 GHz, more than double the transmit power, Long Range |
| Status | Launched about 2018, "not recommended for new designs" | Announced January 2024, replaces the 215B |
| Size | 40×40×11.2 mm | Same: drop-in replacement |

Datasheets: [PTM 215B](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/ptm-215b/data-sheet-pdf/PTM_215B_Datasheet.pdf),
[PTM 216B](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/ptm-216b/data-sheet-pdf/PTM-216B-Datasheet-1.pdf).

## Products with the module named by the manufacturer

Twelve switch models from eight manufacturers name the PTM 215B or PTM 216B in their official
documentation or on an EnOcean partner page.

| Manufacturer | Model | Module(s) | Datasheet / User Guide |
|---|---|---|---|
| EnOcean (Germany) | EWSSB — Easyfit Single Rocker Wall Switch, EU 55 mm | PTM 215B (older rev) / PTM 216B (rev DD) | [EWSxB Datasheet (PDF)](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/easyfit-single-double-rocker-wall-switch-for-ble-ewssb-ewsdb/data-sheet-pdf/EWSxB_Datasheet.pdf) · [User Manual rev DD (PDF)](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules_24ghz_ble/easyfit-single-double-rocker-wall-switch-for-ble-ewssb-ewsdb/user-manual-pdf/EWSxB_DD_User_Manual.pdf) |
| EnOcean (Germany) | EWSDB — Easyfit Double Rocker Wall Switch, EU 55 mm | PTM 215B (older rev) / PTM 216B (rev DD) | Same as EWSSB above |
| EnOcean (Germany) | ESRPB — Easyfit Single Rocker Pad, US Decora style | PTM 216B | [Product page](https://www.enocean.com/en/product/easyfit-single-double-rocker-pad-for-ble-esrpb-edrpb/) |
| EnOcean (Germany) | EDRPB — Easyfit Double Rocker Pad, US Decora style | PTM 216B | Same as ESRPB above |
| Feller (Switzerland) | 4122.1.S.F — EDIZIOdue BLE Funktaster, single rocker, 2-channel | PTM 215B | [Online catalog](https://online-katalog.feller.ch/kat_details.php?fnr=4122.1.S.F.67) |
| Feller (Switzerland) | 4122.2.S.F — EDIZIOdue BLE Funktaster, double rocker, 4-channel | PTM 215B | [Online catalog](https://online-katalog.feller.ch/kat_details.php?fnr=4122.2.S.FMI.67) |
| Eltako (Germany) | FTE215BLE — Wireless pushbutton insert, BLE | PTM 215B | [Datasheet (PDF)](https://www.eltako.com/fileadmin/downloads/en/_datasheets/Datasheet_FTE.pdf) · [Product page](https://www.eltako.com/en/product/professional-standard-en/accessories-professional-standard/fte215ble/) |
| Vimar (Italy) | 03925 — Bluetooth Low Energy RF 4-button device | PTM 215B | [Installer manual (PDF)](https://www.vimar.com/irj/go/km/docs/z_catalogo/DOCUMENT/03925IEN.80268.pdf) · [Product page](https://www.vimar.com/en/int/catalog/product/index/code/03925) |
| Hytronik (China) | HBES01 — Wireless BLE kinetic wall switch, EU 55 mm | PTM 215B | [Datasheet (PDF)](https://hytronik.com/system-level-components/switch-enocean-hbes01-b/switch-enocean-hbes01-b.pdf) · [Product page](https://hytronik.com/product/switch-enocean-hbes01-b) |
| AIMOTION (Germany) | Switch 55 (1051xx / 1052xx) — Casambi BLE wall switch | PTM 216B | [Datasheet (PDF)](https://casambi-aimotion.de/wp-content/uploads/2025/03/AIMOTION_1051_1052_Casambi_EnOcean_Switch_55_v.3.7.pdf) · [Product page](https://casambi-aimotion.de/en/produkt/switch-55-white/) |
| Niko (Belgium) | Dimmer switch, Bluetooth® — wireless dimmer rocker | PTM 216B | [Niko product page](https://www.niko.eu/en/products/wireless-controls/niko-dimmer-switch-enocean-productmodel-niko-785fb59a-c90e-5349-a30b-35fc36009b20) · [EnOcean partner page](https://www.enocean.com/en/batteryfree/niko-dimmer-switch-bluetooth/) |
| Kopp (Germany) | Blue-control Wandschaltermodul (867001011) — BT Mesh wall switch | PTM 215B | [Product page](https://produkte.kopp.eu/de/produkt/blue-control-energieautarkes-bluetooth-wandschaltermodul-mit-montagerahmen-2/) |

## Products very likely to use it

These switches use BLE 2.4 GHz energy harvesting with NFC and AES-128, which only the PTM 215B/216B
offers. Their manufacturers do not publicly name the module.

| Manufacturer | Model | Likely Module | Datasheet / User Guide |
|---|---|---|---|
| Busch-Jaeger / ABB (Germany) | 6716 UBT — BLE Smart Switch insert | PTM 215B (all specs match; released 2022, before PTM 216B existed) | [Product page](https://www.busch-jaeger.de/en/online-catalogue/detail/2CKA006710A0015) · [Product manual (PDF)](https://www.busch-jaeger.de/files/files_ONLINE/BLE_Smart%20Switch_BJE_DE_18.08.2022.pdf) |
| Häfele (Germany) | 850.00.025 — BLE Single Rocker Wall Switch, US Decora | PTM 215B (FCC filing references PTM 215B user manual) | [Product page](https://www.hafele.com/us/en/product/wall-switch-ble-single-rocker-white-usa/85000025/) |
| Häfele (Germany) | 850.00.940 / 850.00.944 — Battery-Free Wireless Wall Switch, US Decora (replaces 850.00.025/026) | PTM 215B or PTM 216B | [Product page (double)](https://www.hafele.com/us/en/product/double-rocker-kinetic-wall-switch-bluetooth-battery-free-wireless-connect-mesh/P-01956566/) |
| Retrotouch (UK) | Crystal EnOcean Smart Switch (02623 BLE variant) — glass rocker, 86 mm | PTM 215B or PTM 216B (EnOcean-certified partner) | [Manufacturer page](https://www.retrotouch.co.uk/enocean-wireless-kinetic-switches.html) · [EnOcean partner page](https://www.enocean.com/en/battery-free-products/retrotouch/) |
| Tunto (Finland) | Wireless Tunto Switch — designer BLE rocker | PTM 215B (transmit power 0.4 dBm matches PTM 215B spec exactly) | [Product page](https://www.tunto.com/product-page/enocean-switch) · [Casambi listing](https://casambi.com/ecosystem/tunto-enocean-switch/) |

## Why the list is short

- The **PTM 215B/216B** are the **Bluetooth** modules. Most EnOcean wall switches (Theben, NodOn,
  Peha, Thermokon…) use the older **sub-1 GHz PTM 210/215** instead, or the **PTM 215Z/216Z**
  (Zigbee Green Power). Same shape, different radio.
- Several "Friends of Hue" switches (Senic, Gira, Jung, Berker) use PTM 215Z/215ZE (Zigbee Green
  Power), not BLE.
- Berker/Hager and Merten/Schneider Electric do not make their own PTM 215B/216B switch
  inserts. Their 55 mm frames fit EnOcean's own Easyfit switches. Gira (246103) and Jung (BLE LS
  995 SWM) do have Bluetooth switches that work with this integration.
- No confirmed PTM 215B/216B product was found from Siemens, Legrand, Eaton or WAGO, nor from
  Japanese, Korean or Taiwanese manufacturers.
- The market is moving to the PTM 216B (EnOcean's Easyfit revision DD, AIMOTION Switch 55 v3.7,
  Niko). More products are expected through 2026.
