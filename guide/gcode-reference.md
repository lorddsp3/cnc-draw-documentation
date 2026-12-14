# G-code reference

G-code (Geometric Code) is a programming language used to control CNC machines. It contains instructions for axis movement, positioning, feed rates and other machine operations.

The following commands are relevant to the Arduino-based CNC drawing machine.

## Common G-code commands

| Command | Meaning                                                                                              |
| ------- | ---------------------------------------------------------------------------------------------------- |
| `G0`    | Rapid movement without drawing. Used for positioning and travel.                                     |
| `G1`    | Linear movement at the specified feed rate. Used for drawing.                                        |
| `G21`   | Select millimetres as the measurement unit.                                                          |
| `G90`   | Enable absolute positioning. Coordinates are measured from the current coordinate origin.            |
| `G91`   | Enable relative positioning. Movement is measured from the current position.                         |
| `G28`   | Move to a previously configured reference position, depending on firmware support and configuration. |
| `$H`    | Execute the controller's homing cycle using the limit switches.                                      |
| `F`     | Set the movement feed rate. For example, `F2500` specifies a feed rate of 2500 mm/min.               |

## Pen-up and pen-down commands

The machine uses a servo motor to raise and lower the pen. The Servo V2 extension generates the corresponding commands in the G-code.

| Command | Function                                                    |
| ------- | ----------------------------------------------------------- |
| `M3`    | Pen-up command — raises the pen from the drawing surface.   |
| `M5`    | Pen-down command — lowers the pen onto the drawing surface. |

These commands are interpreted by the servo-enabled firmware to control the pen-lift mechanism. Their actual behaviour depends on the servo configuration in the firmware and extension.

## Example G-code

The following example demonstrates a simple square drawing using absolute positioning.

```gcode
G21
G90

M3
G0 X10 Y10

M5
G1 X110 Y10 F2500
G1 X110 Y110
G1 X10 Y110
G1 X10 Y10

M3
```

### Explanation

1. `G21` selects millimetres.
2. `G90` enables absolute positioning.
3. `M3 s90` raises the pen.
4. `G0 X10 Y10` moves to the starting position without drawing.
5. `M5` lowers the pen.
6. The four `G1` commands draw the four sides of the square.
7. The final `M3` raises the pen after completing the drawing.

**Note:** The example assumes the machine's configured origin and drawing area permit these coordinates. Always verify the generated G-code and servo commands before executing a job.
