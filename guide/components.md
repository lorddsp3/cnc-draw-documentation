# Components

Everything needed to build the machine, grouped by purpose. Each part is shown with a photo.

<!-- TODO: add a photo of all the parts laid out together -->

## Electronics

| Image                                                                                | Component                            | Qty | Notes                                                |
| ------------------------------------------------------------------------------------ | ------------------------------------ | --- | ---------------------------------------------------- |
| ![Arduino R3](/images/components/arduino-uno-r3.webp)                                | Arduino R3                           | 1   | Main controller                                      |
| ![CNC Shield V4](/images/components/cnc-shield-v3.webp)                              | CNC Shield V4                        | 1   | Plugs onto the Arduino and hosts the stepper drivers |
| ![NEMA 17 stepper motor](/images/components/nema-17-stepper-motor.webp)              | NEMA 17 stepper motor                | 2   | One for each axis                                    |
| ![A4988 stepper driver](/images/components/a4988.webp)                               | A4988 stepper driver                 | 2   | Sits on the CNC shield                               |
| ![TMC2208 stepper driver module](/images/components/tmc2208.webp)                    | TMC2208 stepper driver module        | 2   | Quieter alternative to the A4988                     |
| ![Power adapter 12 V 2 A](/images/components/12v-2a-dc-power2.webp)                  | Power adapter 12 V 2 A               | 1   | Powers the motors                                    |
| ![Female barrel jack](/images/components/dc-jack-female-barrel.webp)                 | Female barrel jack                   | 1   | Power input socket                                   |
| ![Capacitor 100 µF 35 V](/images/components/100uf-25v.webp)                          | Capacitor 100 µF 35 V                | 5   | Power smoothing                                      |
| ![Capacitor 220 µF 35 V](/images/components/220uf.webp)                              | Capacitor 220 µF 35 V                | 5   | Power smoothing                                      |
| ![5 V cooling fan](/images/components/cooling-fan.webp)                              | 5 V cooling fan                      | 1   | Keeps the electronics cool                           |
| ![Tactile push button and slide switch](/images/components/tactile-push-button.webp) | Tactile push button and slide switch | 4   | Reset and power controls                             |
| ![Roller switch](/images/components/rollerswitch.webp)                               | Roller switch                        | 2   | Limit switches for homing                            |
| ![Jumper wire](/images/components/jumper.webp)                                       | Jumper wire                          | 40  | female-to-female, female-to-male, male-to-male       |
| ![Extension wire](/images/components/wire.webp)                                      | Extension wire                       | 2m  | Wiring                                               |
| ![USB cable, A to B (30 cm)](/images/components/usb-cable-for-arduino.webp)          | USB cable, A to B (30 cm)            | 1   | Connects the Arduino to the computer                 |

::: tip Choosing a driver
The list includes both A4988 and TMC2208 drivers. Use one type for both axes: the A4988 is the standard choice, while the TMC2208 runs more quietly.
:::

## Mechanical

| Image                                                                             | Component                                    | Qty | Notes                           |
| --------------------------------------------------------------------------------- | -------------------------------------------- | --- | ------------------------------- |
| ![GT2 belt, 5 mm](/images/components/belt.webp)                                   | GT2 belt, 5 mm                               | 3 m | Drives each axis                |
| ![Motor pulley, 5 mm bore](/images/components/motorpulley.webp)                   | Motor pulley, 5 mm bore                      | 2   | Fits the NEMA 17 shaft          |
| ![GT2 pulley, 3 mm bore, without teeth](/images/components/smooth3mm.webp)        | GT2 pulley, 3 mm bore, without teeth         | 1   |                                 |
| ![GT2 timing idler pulley, 20 tooth, 3 mm bore](/images/components/idler3mm.webp) | GT2 timing idler pulley, 20 tooth, 3 mm bore | 1   |                                 |
| ![GT2 timing idler pulley, 20 tooth, 5 mm bore](/images/components/idler5mm.webp) | GT2 timing idler pulley, 20 tooth, 5 mm bore | 2   |                                 |
| ![LM8UU linear bearing, 8 mm](/images/components/lm8uu.webp)                      | LM8UU linear bearing, 8 mm                   | 1   |                                 |
| ![LM8LUU long linear bearing, 8 mm](/images/components/lm8luu.webp)               | LM8LUU long linear bearing, 8 mm             | 2   |                                 |
| ![8 mm smooth rod, 1000 mm](/images/components/rod.webp)                          | 8 mm smooth rod, 1000 mm                     | 1   | Cut to length for the guides    |
| ![MGN12H linear rail, 40 cm](/images/components/rail.webp)                        | MGN12H linear rail, 40 cm                    | 1   |                                 |
| ![MGN12H linear rail block](/images/components/railblock.webp)                    | MGN12H linear rail block                     | 1   | Carriage that rides on the rail |

## Fasteners

| Fastener         | Qty |
| ---------------- | --- |
| M5 × 25 mm screw | 2   |
| M3 × 18 mm screw | 3   |
| M3 × 12 mm screw | 2   |
| M3 × 10 mm screw | 3   |
| M3 × 6 mm screw  | 14  |
| M3 nut           | 9   |
| M5 nut           | 1   |
| Short wood screw | 8   |

## 3D printed parts

Eight parts are printed in total. Download the STL files and print them before starting assembly.

| Image                                                                 | Part                  | File                                                                                                                                                                                                                 |
| --------------------------------------------------------------------- | --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ![Raft mount](/images/components/raftmount_preview.webp)              | Raft mount            | [RaftMount.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/RaftMount.stl)                                                                                                               |
| ![Y servo housing](/images/components/y-servo-housing_preview.webp)   | Y servo housing       | [Y-Servo-Housing.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/Y-Servo-Housing.stl)                                                                                                   |
| ![Finger dial](/images/components/fingerdial_preview.webp)            | Finger dial (x2)      | [FingerDial.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/FingerDial.stl)                                                                                                             |
| ![Base end, idle](/images/components/baseend-idle_preview.webp)       | Base end, idle        | [BaseEnd-Idle.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/BaseEnd-Idle.stl)                                                                                                         |
| ![Base end, powered](/images/components/baseend-powered_preview.webp) | Base end, powered     | [BaseEnd-Powered.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/BaseEnd-Powered.stl)                                                                                                   |
| ![Servo arm](/images/components/servoarm_preview.webp)                | Servo arm             | [ServoArm.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/ServoArm.stl)                                                                                                                 |
| ![Y pen end](/images/components/y-pen-end_preview.webp)               | Y pen end             | [Y-Pen-End.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/Y-Pen-End.stl)                                                                                                               |
| ![Pen slider](/images/components/penslider_preview.webp)              | Pen slider            | [PenSlider.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/PenSlider.stl)                                                                                                               |
| ![Push Button Case](/images/components/buttoncase.webp)               | Push Button Case (x3) | [ButtonBase.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/ButtonBase.stl) <br> [ButtonTop.stl](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl/ButtonTop.stl) |

[Folder](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/public/stl)

## Tools and consumables

| Item              | Qty |
| ----------------- | --- |
| Allen screwdriver | 1   |
| Mini screwdriver  | 1   |
| Soldering wire    | 2   |
| Hot glue stick    | 2   |
| Tape              | 1   |

<!-- TODO: add print settings (material, layer height, infill) -->
