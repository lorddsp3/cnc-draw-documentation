# Wiring & Electronics

## Overview

![Baisc stepper motor wiring](/images/wiring/stepper.jpg)

The electronics system controls the movement of the CNC drawing machine and coordinates the operation of its stepper motors, limit switches, and pen-lift servo.

The main controller is an Arduino Uno R3 fitted with a CNC Shield V4.0. The shield provides connections for the stepper motor drivers, motor power supply, and limit switches.

Two TMC2208 stepper drivers control the NEMA 17 motors responsible for X-axis and Y-axis movement. The limit switches provide reference signals for the homing operation, while a servo motor controls the vertical movement of the pen.

The system receives drawing instructions through a USB connection to a computer, where the machine controller processes the commands and generates the required movements.

**Main electronic components:**

- Arduino Uno R3
- CNC Shield V4.0
- 2 × TMC2208 stepper motor drivers
- 2 × NEMA 17 stepper motors
- Micro servo motor for pen lifting
- 2 × Roller limit switches
- 12V DC power supply
- Connecting wires and jumper cables

## Pin Map

![Complete wiring diagram](/images/wiring/complete.jpg)

The Arduino communicates with the stepper drivers and other peripherals through the CNC Shield.

The following table shows the standard Arduino Uno GRBL signal assignments. The physical routing on the CNC Shield V4.0 must be checked against the board's pinout before wiring.

| Function              | Arduino pin                |
| --------------------- | -------------------------- |
| X step                | D2                         |
| X direction           | D5                         |
| Y step                | D3                         |
| Y direction           | D6                         |
| Stepper driver enable | D8                         |
| X limit switch        | D9                         |
| Y limit switch        | D10                        |
| Pen-lift servo signal | Verify firmware connection |

The servo signal is connected to the output assigned by the pen-lift firmware. It should not be assumed to use a standard GRBL spindle or limit-switch pin.

## Stepper Drivers

The TMC2208 stepper motor drivers regulate the current supplied to the NEMA 17 motors and control their movement through step and direction signals.

Two drivers are installed on the CNC Shield, one for each axis.

**Driver installation:**

1. Identify the X-axis and Y-axis driver sockets on the CNC Shield.
2. Insert the TMC2208 drivers in the correct orientation, matching their pin labels with the shield markings.
3. Install the required microstepping jumper configuration beneath each driver.
4. Connect the corresponding stepper motors to the X and Y motor connectors.
5. Adjust the driver current limit according to the motor's rated current and the driver's specifications.
6. Ensure adequate cooling and ventilation around the drivers.

**Microstepping:**

Microstepping divides each full step of a stepper motor into smaller increments, providing smoother movement and improved positioning resolution.

The microstepping configuration depends on the jumper arrangement and the operating mode of the TMC2208 driver.

**Current limit:**

The driver current limit must be adjusted according to the motor specifications and the TMC2208 module's sense-resistor configuration. Incorrect adjustment can cause excessive heating, insufficient motor torque, or driver damage.

## Limit Switches

Limit switches detect the reference positions of the X and Y axes and allow the controller to establish a consistent machine origin.

Roller-type mechanical limit switches are installed at the corresponding axis travel limits.

**Connections:**

- X-axis limit switch connects to the X-limit input.
- Y-axis limit switch connects to the Y-limit input.
- The switch signal and ground connections are routed through the CNC Shield.

The switches are activated when the moving carriage reaches the designated reference position.

During homing, the controller moves each axis towards its limit switch. Once a switch is activated, the controller stops the corresponding movement and establishes the machine reference position.

The switch wiring and active logic must match the controller configuration. The configured limit-switch polarity should be tested before operating the homing cycle.

## Power

The CNC machine uses a 12V DC power supply to provide power to the motor-driver section of the CNC Shield.

The Arduino Uno receives power through its USB connection during programming and communication with the computer. The CNC Shield distributes the motor supply to the stepper drivers.

**Power connections:**

1. Connect the positive and negative terminals of the 12V DC supply to the corresponding power-input terminals on the CNC Shield.
2. Ensure correct polarity before applying power.
3. The stepper drivers receive motor power through the shield.
4. The Arduino communicates with the computer through a USB cable.
5. The servo receives its required regulated supply and control signal, with a common ground between the servo supply and controller.

The power supply must have sufficient current capacity for both stepper motors and the associated electronics. The servo should have a suitable supply based on its voltage and current requirements.

**Power distribution:**

| Component       | Power source            |
| --------------- | ----------------------- |
| Arduino Uno     | USB connection          |
| CNC Shield      | 12V DC supply           |
| TMC2208 drivers | CNC Shield motor supply |
| NEMA 17 motors  | Through stepper drivers |
| Pen-lift servo  | Regulated servo supply  |

::: danger
Never connect or disconnect a stepper motor while the driver is powered. Doing so can generate voltage spikes and permanently damage the stepper driver.

Always switch off the power supply before installing or removing drivers, changing jumper configurations, or modifying motor connections. Verify supply polarity before powering the circuit.
:::
