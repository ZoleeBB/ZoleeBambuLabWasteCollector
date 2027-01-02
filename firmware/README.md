# Zolee Waste Collector firmware – 0.1.0
Seeed XIAO ESP32-S3 / E0.2 / GA25-370 / DRV8871. **Development prototype. The motor is disabled by default; no physical validation yet.** See [Hungarian manual](../docs/firmware-spec.md) and [electronic wiring](../docs/electronics.md), [step-by-step wiring guide (Hungarian)](../docs/bekotes-kezdoknek.md).

## Build / install
Install Python and [PlatformIO Core](https://platformio.org/install/cli). From the repository root:

```sh
pio run -d firmware
pio run -d firmware -t upload
pio device monitor -d firmware
```

Connect USB with the 12 V DC adapter disconnected. The first programming uses the included partition table (dedicated 64 KiB application NVS, standard Arduino boot offsets and two OTA slots). A factory layout change requires USB programming, not an OTA app-only update. Build output: `firmware/.pio/build/xiao_esp32s3/firmware.bin`. The CI bundle also contains a merged `factory.bin` for first USB programming at address 0x0 (erases settings in the written area; use only for installation/recovery). OTA thereafter uses **only** the application firmware.bin / versioned -ota.bin, via System → firmware update, with motor disabled in saved settings and DC unplugged. Use trusted firmware; no signed OTA validation is provided.

Download the versioned OTA application and complete USB image from [GitHub Releases](https://github.com/ZoleeBB/ZoleeBambuLabWasteCollector/releases) after a release is published. See [release automation](../docs/releases.md). CI artifacts on the development PR are not released builds.

## Initial setup
Connect to `Zolee-WasteCollector-XXXX` (open; physically supervise setup), browse to http://192.168.4.1/ if the captive portal does not open. Set Wi-Fi, save, wait for the displayed IP and restart. AP is closed after restart; to reopen it, hold the physical button for 8 seconds. Default mDNS name `zolee-wastecollector.local` (DHCP address from setup is authoritative). Network failure alone will not open an AP. The first setup keeps the motor disabled. Calibrate optical threshold with the assembled, guarded unit while the motor is disconnected; check unloaded motor direction, encoder count and current-limited driver before enabling motor. After commissioning, normal reboot automatically arms after boot delay and valid sensor data. A persisted fault or interrupted run stays latched.

## Operating modes
- **Standalone**: optical gate, encoder, button; Wi-Fi and optional external telemetry broker for monitoring.
- **Direct**: printer LAN MQTT TLS, port 8883, `bblp` and LAN Access Code; serial required. Select accept unverified certificate for self-signed Bambu certificates, or provide a trusted CA. Optional separate telemetry broker supports Loxone.
- **Bridge**: external broker (port 1883 default, credentials/TLS configurable) with raw JSON report and command topics. Device topics share this broker.

Direct printer connection may need LAN-only Developer Mode for control depending on firmware. Third-party command capability must be tested with actual printer. Pause and resume are **off by default**. Resume depends on pause, only the physical fault acknowledgement can trigger it, and only if a matching successful pause response plus PAUSE state and a fresh identical non-empty print job ID are available. If these conditions cannot be verified, resume manually. Never send retained command messages; external broker/bridge must not queue commands for an offline printer. Commands are QoS 0 and not replayed by this firmware.

## MQTT (configurable prefix; default `zolee/wastecollector`)
| suffix | format | direction |
| --- | --- | --- |
| `/availability` | online/offline (retained; last will) | output |
| `/state` | JSON snapshot | output |
| `/fault`, `/fault_code` | NONE, STALL, CONGESTION, SENSOR, INTERRUPTED, STORAGE / 0–5 | output |
| `/motor`, `/blocked`, `/connected`, `/pending` | 0/1 | output |
| `/printer` | UNKNOWN/IDLE/RUNNING/PAUSE/FINISH/FAILED | output |
| `/optical`, `/filament_changes` | count | output |
| `/command` | start, stop, reset | input (not retained) |
| `/command/start`, `/command/stop`, `/command/reset` | 1 or true | input (not retained) |

No direct Loxone-specific HTTP API. The internal webui routes are not a supported integration interface. Configure a broker ACL to permit only authorized command publishers. Set a unique topic prefix per device. Loxone can read numeric topics and publish momentary 1, non-retained. Remote reset never resumes a print.

For an existing Mosquitto bridge with topic remapping, add the outgoing request mapping, replacing SERIAL with the printer serial (and adjusting local prefix if needed):

```conf
topic report in 0 bambu/p1s/ device/SERIAL/
topic request out 0 bambu/p1s/ device/SERIAL/
```

Verify the bridge physically; use no retained command or offline command queues. The firmware does not change the broker or printer settings.

## Tests
Host logic tests: `g++ -std=c++17 -Wall -Wextra -Werror -pedantic -I firmware/include firmware/test/test_logic.cpp -o /tmp/wc_logic && /tmp/wc_logic`. GitHub Actions also builds ESP32-S3 firmware and uploads the build artifacts. Real encoder calibration, beam discrimination, driver current, motor coast distance, actual pause/result format, Wi-Fi recovery and repeated power-cycle tests remain necessary before normal operation. Disconnect DC and USB before opening the container. No sensor is a safety-rated device.
