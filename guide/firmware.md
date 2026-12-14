# Firmware

## Choosing the Firmware

The CNC drawing machine uses custom servo-enabled, GRBL-compatible motion-control firmware installed on the Arduino Uno R3.

The firmware interprets G-code commands received from a computer and converts them into step and direction signals for controlling the X-axis and Y-axis stepper motors. It also supports homing operations through limit switches and servo-based pen lifting.

::: tip Firmware Source Code

The complete Arduino firmware used in this CNC drawing machine is available below.

**[Download CNC Firmware](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/firmware)**

You can open the file using the Arduino IDE, review the source code, or upload it to a compatible Arduino board.

:::

## Flashing

The firmware is uploaded to the Arduino Uno using the Arduino IDE.

**Requirements:**

- Arduino Uno R3
- USB Type-A to USB Type-B cable
- Arduino IDE
- Custom CNC firmware files

**Uploading procedure:**

1. Connect the Arduino Uno to the computer using the USB cable.
2. Open the Arduino IDE.
3. Open the custom firmware project and locate its upload sketch.
4. Select **Arduino Uno** under Tools → Board.
5. Select the appropriate serial port under Tools → Port.
6. Compile the firmware to check for errors.
7. Click the Upload button to flash the firmware onto the Arduino.
8. Wait until the IDE reports that uploading is complete.
9. Disconnect and reconnect the Arduino if required.

Once uploaded, the Arduino stores the firmware and can execute incoming G-code commands without requiring the firmware to be uploaded again during normal operation.

## Configuration

After flashing, the firmware parameters are configured to match the mechanical dimensions, motor characteristics, and movement requirements of the CNC plotter.

The configuration is accessed through a serial connection using Universal G-code Sender (UGS).

::: warning Firmware Configuration

The recommended machine configuration settings are provided in the file below.

**[Download GRBL Configuration File](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/firmware/GRBL-Config.txt)**

Open the Arduino IDE and connect your Arduino board. Open the **Serial Monitor**, set the baud rate to **115200**, and enter the configuration commands from the downloaded file one at a time.

Restart the controller after applying the settings.

:::

**Important configuration parameters:**

| Parameter | Description              | Configured value |
| --------- | ------------------------ | ---------------- |
| `$100`    | X-axis steps per mm      | 40               |
| `$101`    | Y-axis steps per mm      | 40               |
| `$110`    | X-axis maximum rate      | 10000 mm/min     |
| `$111`    | Y-axis maximum rate      | 10000 mm/min     |
| `$120`    | X-axis acceleration      | 100 mm/s²        |
| `$121`    | Y-axis acceleration      | 100 mm/s²        |
| `$22`     | Homing cycle enable      | 1 (Enabled)      |
| `$24`     | Homing feed rate         | 200 mm/min       |
| `$25`     | Homing seek rate         | 1500 mm/min      |
| `$26`     | Homing debounce          | 250 ms           |
| `$27`     | Homing pull-off distance | 5 mm             |

**Steps per millimetre:**

The steps-per-mm parameter determines how many motor steps are required to move an axis by one millimetre. Both X and Y axes are configured to 40 steps/mm.

**Maximum rate:**

The maximum rate defines the configured upper movement speed for each axis. It is set to 10000 mm/min for both axes.

**Acceleration:**

Acceleration determines how quickly the motors increase their movement speed. Both axes use 100 mm/s².

**Homing configuration:**

Homing is enabled using `$22=1`. The controller uses the limit switches to establish the machine's reference position. The homing direction is adjusted according to the physical switch positions and motor directions.

The homing direction configuration is controlled by `$23`. Its value must correspond to the final tested switch and axis arrangement.

## Verify

After uploading and configuring the firmware, the Arduino is connected to Universal G-code Sender (UGS) to verify communication and controller operation.

**Verification procedure:**

1. Connect the Arduino Uno to the computer using the USB cable.
2. Open Universal G-code Sender.
3. Select the Arduino's serial port.
4. Set the baud rate to **115200**.
5. Establish the serial connection.
6. Check that the controller responds to commands.
7. Send `$$` to display the stored configuration parameters.
8. Send `$I` to request firmware information.
9. Test X-axis and Y-axis movement using small incremental jog commands.
10. Test the limit switches and perform the homing operation.

Successful communication confirms that the firmware is running and the controller can receive and process commands from the computer.

Once verified, the machine is ready to receive drawing instructions generated through the Inkscape-to-G-code workflow.
