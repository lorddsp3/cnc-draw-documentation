# CNC Drawing Machine

An Arduino-based automatic mini CNC drawing machine that converts digital vector artwork into physical drawings using a two-axis motion system and a servo-operated pen mechanism.

<p align="center">
  <a href="https://lorddsp3.github.io/cnc-draw-documentation/">
    <strong>View Project Documentation →</strong>
  </a>
</p>

## Overview

This project focuses on designing and developing a compact, low-cost CNC drawing machine capable of reproducing digital artwork on paper.

The machine uses stepper motors to control movement along the X and Y axes, while a servo motor controls the pen-lift mechanism. Vector artwork is prepared in Inkscape, converted into G-code using project extensions, and sent to the machine through Universal G-code Sender (UGS).

## Features

- Two-axis CNC motion control using stepper motors.
- Servo-operated pen-up and pen-down mechanism.
- Arduino-based motion controller.
- Limit switches for machine homing.
- Vector-to-G-code drawing workflow.
- Custom Inkscape extensions for toolpath generation, filling, and shading.
- Reusable 3D-printable mechanical components.

## Hardware Components

| Component                  | Purpose                            |
| -------------------------- | ---------------------------------- |
| Arduino Uno R3             | Main machine controller            |
| CNC Shield V4.0            | Stepper motor driver interface     |
| TMC2208 Drivers            | Stepper motor control              |
| NEMA 17 Stepper Motors     | X and Y axis movement              |
| Micro Servo Motor          | Pen-lift mechanism                 |
| Roller Limit Switches      | Axis homing and position reference |
| GT2 Belts and Pulleys      | Motion transmission                |
| Linear Guides and Bearings | Smooth mechanical movement         |
| 12V DC Power Supply        | Machine power                      |

## Software

| Software / Tool             | Purpose                                                 |
| --------------------------- | ------------------------------------------------------- |
| Arduino IDE                 | Firmware upload and controller configuration            |
| Inkscape 1.4.4              | Vector artwork preparation                              |
| DSP G-code Tools V3         | G-code generation                                       |
| Project Inkscape Extensions | Centerline, servo control, hatch fill, and line shading |
| Universal G-code Sender     | Machine communication and G-code execution              |

## Working Pipeline

```text
Digital Artwork
      |
      v
   Inkscape
      |
      v
 Project Extensions
      |
      v
   G-code File
      |
      v
Universal G-code Sender
      |
      v
 Arduino Controller
      |
      v
 X/Y Stepper Motors
 + Servo Pen Mechanism
      |
      v
 Physical Drawing
```

## Repository Structure

```text
cnc-draw-documentation/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── .vitepress/
│   └── config.mts
│
├── guide/
│   ├── introduction.md
│   ├── components.md
│   ├── tools.md
│   ├── assembly.md
│   ├── wiring.md
│   ├── firmware.md
│   ├── software.md
│   ├── calibration.md
│   ├── first-drawing.md
│   ├── troubleshooting.md
│   └── gcode-reference.md
│
├── public/
│   ├── firmware/
│   ├── stl/
│   └── images/
│
├── extensions/
│   ├── centerline_single_line.inx
│   ├── centerline_single_line.py
│   ├── Draw_servo.inx
│   ├── Draw_servo.py
│   ├── hatch_fill.inx
│   ├── hatch_fill.py
│   ├── line_shading.inx
│   ├── line_shading.py
│   ├── servo_gcode.inx
│   ├── servo_gcode.py
│   ├── plot_utils.py
│   └── png.py
│
├── package.json
├── package-lock.json
└── README.md
```

## Documentation

The complete project documentation covers:

- Hardware components and specifications
- Mechanical assembly
- Wiring and electronics
- Firmware and controller configuration
- Inkscape extensions and software setup
- Machine calibration
- Generating and executing the first drawing
- Troubleshooting and G-code reference

**[Open the Complete CNC Drawing Machine Documentation](https://lorddsp3.github.io/cnc-draw-documentation/)**

## Run Documentation Locally

This repository uses [VitePress](https://vitepress.dev/) to build and serve the documentation.

Requirements: Node.js and npm.

```bash
git clone https://github.com/lorddsp3/cnc-draw-documentation.git

cd cnc-draw-documentation

npm install

npm run dev
```

Open the local URL displayed in the terminal to view the documentation.

To build the documentation:

```bash
npm run build
```

The generated website is available in `.vitepress/dist/`.

## Deployment

The documentation website is hosted using GitHub Pages and deployed through GitHub Actions.

Every push to the `main` branch triggers the deployment workflow, which builds the VitePress site and publishes the generated files.

**Website:** https://lorddsp3.github.io/cnc-draw-documentation/

## Project Contributors

- Divyansh Singh Patel
- Ansh Kumrawat
- Ashray Gupta
- Ayush Shivhare

**Project Guide:** Dr. Piyush Choudhary  
**Co-Guide:** Dr. Sadhana Tiwari

## License

Please check the repository for applicable licensing and usage permissions before redistributing project files or hardware designs.
