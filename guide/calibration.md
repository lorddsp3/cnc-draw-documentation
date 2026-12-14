# Calibration

Calibration ensures that the CNC drawing machine moves accurately, returns to a consistent home position and maintains proper pen contact with the drawing surface.

## Homing

Homing establishes a reference position for the machine using the limit switches mounted at the ends of the X and Y axes.

1. Ensure that both limit switches are securely mounted and connected to the CNC shield.
2. Power on the controller and connect it to Universal G-code Sender (UGS).
3. Check that homing is enabled in the firmware using the `$22` setting. The value `$22=1` enables homing.
4. Send the `$H` command through the UGS command console.
5. The X and Y axes move towards their respective limit switches. Once a switch is triggered, the corresponding axis reverses slightly to establish its reference position.
6. Verify that both axes stop correctly and that the machine reaches the expected home position.

The homing direction is controlled by the firmware's direction configuration. If an axis moves away from its limit switch, its direction configuration must be corrected and tested before normal operation.

## Steps per mm

Steps per millimetre determine how many stepper motor steps are required to move an axis by one millimetre. Correct calibration is necessary to ensure that the dimensions of the physical drawing match the dimensions specified in the G-code.

### Initial configuration

| Axis   | Firmware setting | Initial value |
| ------ | ---------------- | ------------: |
| X-axis | `$100`           |   40 steps/mm |
| Y-axis | `$101`           |   40 steps/mm |

### Measurement and adjustment

1. Home the machine before performing the measurement.
2. Place a ruler or measuring scale along the axis being tested.
3. Command the axis to move a known distance, such as 100 mm.
4. Measure the actual distance travelled by the carriage.
5. Compare the measured distance with the commanded distance.
6. Calculate the corrected steps/mm value using the formula below.

**Calibration formula:**

\[
\text{New steps/mm} =
\text{Old steps/mm}\times
\frac{\text{Commanded distance}}{\text{Measured distance}}
\]

**Example:**

If the configured value is 40 steps/mm, the commanded movement is 100 mm, but the actual movement is 95 mm:

\[
40\times\frac{100}{95}=42.11
\]

The corrected value is approximately 42.11 steps/mm.

Update the corresponding firmware setting using `$100` for the X-axis or `$101` for the Y-axis. Repeat the measurement until the actual movement closely matches the commanded distance.

## Pen height

The pen-lift mechanism uses a servo motor to raise and lower the pen during drawing.

1. Position the pen holder so that the pen tip is aligned with the drawing surface.
2. Use the firmware's pen-up command to raise the pen and ensure that it clears the surface during movement.
3. Use the pen-down command to lower the pen until its tip makes light, consistent contact with the surface.
4. Adjust the servo positions and pen-holder mounting position until both movements are reliable.
5. Test the mechanism by moving the carriage with the pen raised and drawing a few lines with the pen lowered.

The pen should not apply excessive pressure, as this can cause uneven lines, damage the paper or interfere with carriage movement.

## Squareness check

Squareness ensures that the X and Y axes are perpendicular to each other. Incorrect alignment can cause rectangular drawings to appear skewed or distorted.

1. Check that the machine frame and the X/Y guide assemblies are properly aligned.
2. Place a sheet of paper on the drawing surface.
3. Use the machine to draw a rectangle with known dimensions, for example, 100 mm × 100 mm.
4. Measure the horizontal and vertical sides to verify the dimensions.
5. Measure both diagonals of the drawn rectangle.
6. Compare the diagonal measurements. For a correctly aligned square, both diagonals should be approximately equal.

If the diagonals differ noticeably, inspect the frame, guide rails, belt alignment and carriage mounting. Correct any mechanical misalignment and repeat the test.

Accurate squareness, consistent pen contact and correctly calibrated steps/mm improve the overall quality and dimensional accuracy of the drawings.
