# Introduction

Welcome to the documentation of our Arduino-Based Automatic Mini CNC Drawing Machine.

This project focuses on designing and developing a compact CNC plotter capable of converting digital artwork into physical drawings on paper. The machine uses a pen mounted on a movable carriage to draw designs accurately along the X and Y axes.

## What This Machine Does

The CNC machine automates the drawing process by following predefined instructions generated from digital designs. It can draw shapes, patterns, text, and line-art designs with minimal manual intervention.

## How It Works

The machine operates through a simple workflow:

1. **Design:** Create or import vector artwork using Inkscape.
2. **G-code Generation:** Convert the design into machine-readable G-code.
3. **Command Transmission:** Send G-code to the Arduino through a G-code sender.
4. **Motion Control:** The Arduino processes commands and controls the stepper motors.
5. **Drawing:** The X and Y axes position the pen, while a servo mechanism controls pen lifting and lowering.

## Specifications

| Item            | Description            |
| --------------- | ---------------------- |
| Machine Type    | Mini CNC Plotter       |
| Axes            | 2 (X and Y)            |
| Controller      | Arduino                |
| Motor Type      | NEMA 17 Stepper Motors |
| Pen Mechanism   | Servo-controlled       |
| Design Software | Inkscape               |
| Communication   | USB Serial             |

## How to Use This Guide

This documentation covers the machine's components, assembly, electronics, firmware configuration, software setup, and operating procedure. Follow the sections in order to understand the complete system, from initial setup to executing your first drawing.
