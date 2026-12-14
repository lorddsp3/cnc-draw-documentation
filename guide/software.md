# Software & Extensions

This project uses Inkscape to prepare vector artwork, custom extensions to generate CNC-compatible G-code, and Universal G-code Sender (UGS) to communicate with the Arduino-based drawing machine.

## Required Software

| Software                      | Purpose                                                                        | Download                                                                    |
| ----------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------- |
| Arduino IDE                   | Upload firmware and configure the Arduino controller.                          | [Arduino IDE](https://www.arduino.cc/en/software)                           |
| Inkscape 1.4.4                | Create and edit vector artwork for drawing.                                    | [Inkscape](https://inkscape.org/release/)                                   |
| Universal G-code Sender (UGS) | Connect to the machine, send G-code commands, and monitor the drawing process. | [UGS Downloads](https://github.com/winder/Universal-G-Code-Sender/releases) |

## Inkscape Extensions

The project uses a collection of custom Inkscape extensions to convert vector artwork into toolpaths and G-code instructions for the CNC drawing machine.

### Available Extensions

| Extension                  | Files                                                     | Purpose                                                                                 |
| -------------------------- | --------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **Centerline Single Line** | `centerline_single_line.inx`, `centerline_single_line.py` | Generates single-line centerline paths from suitable artwork.                           |
| **Draw Servo**             | `Draw_servo.inx`, `Draw_servo.py`                         | Provides servo-related drawing functionality for the pen-lift mechanism.                |
| **Hatch Fill**             | `hatch_fill.inx`, `hatch_fill.py`                         | Generates hatch-based filling paths inside closed shapes for filled or shaded drawings. |
| **Line Shading**           | `line_shading.inx`, `line_shading.py`                     | Provides line-based shading functionality for artwork.                                  |
| **Servo G-code**           | `servo_gcode.inx`, `servo_gcode.py`                       | Generates servo-control commands for pen-up and pen-down operations.                    |

### Supporting Python Modules

The extensions directory also contains shared Python modules:

- `plot_utils.py` — Supporting plotting utilities used by the extensions.
- `png.py` — Supporting PNG-related functionality.

These files should be kept alongside the extension files because other extensions may depend on them.

::: tip Download All Project Extensions

The complete extension source directory is available in the project's GitHub repository.

**[Browse and download all Inkscape extension files on GitHub](https://github.com/lorddsp3/cnc-draw-documentation/tree/main/extensions/)**

The directory includes all `.inx` interface definitions, associated `.py` scripts, and supporting Python modules.

Download the files directly from GitHub or download the repository as a ZIP archive.

:::

## Installing the Extensions

### Linux

1. Open the project extensions directory downloaded from GitHub.
2. Locate the Inkscape user extensions directory:

   ```bash
   ~/.config/inkscape/extensions/
   ```

3. Copy all the `.inx` and `.py` files, including `plot_utils.py` and `png.py`, into this directory.
4. Preserve the original filenames and any required directory structure.
5. Restart Inkscape.

### Windows

1. Download and extract the project extensions.
2. Open the following directory:

   ```text
   %APPDATA%\inkscape\extensions\
   ```

3. Copy the extension files and supporting Python modules into this directory.
4. Restart Inkscape.

### Verify Installation

After restarting Inkscape:

1. Open an SVG document.
2. Navigate to the **Extensions** menu.
3. Locate the installed project extensions.
4. Check that the extension interfaces open correctly.

If an extension does not appear, verify that its `.inx` and corresponding `.py` files are in the correct directory.

## CNC Drawing Workflow

The following workflow describes how artwork is converted into physical drawings using the machine.

### 1. Prepare the Artwork

Create or import the required artwork in Inkscape.

- Set the document dimensions according to the intended drawing area.
- Convert objects into suitable paths.
- Adjust the artwork position and scale.
- Prepare closed shapes when filling or shading is required.

### 2. Generate Toolpaths

Use the available Inkscape extensions according to the drawing requirements.

- **Centerline Single Line:** Prepare single-line centerline paths.
- **Line Shading:** Apply line-based shading.
- **Hatch Fill:** Generate filling paths for closed shapes.
- **Servo-related extensions:** Configure pen-lift operations and generate the corresponding servo-control instructions.

### 3. Generate G-code

Use DSP G-code Tools V3 to generate the machine toolpaths from the prepared vector artwork.

Configure the appropriate drawing speed, travel speed, and other available parameters.

Save the generated G-code file for execution.

### 4. Load G-code into UGS

1. Connect the Arduino controller to the computer through USB.
2. Open Universal G-code Sender.
3. Select the correct serial port and baud rate.
4. Connect to the controller.
5. Load the generated G-code file.
6. Inspect the toolpath in the visualizer before execution.

### 5. Home and Execute

1. Ensure the drawing area is clear.
2. Home the machine using the controller's homing command.
3. Check the pen position and movement direction.
4. Start the drawing job in UGS.

The controller interprets the G-code instructions and operates the X and Y axes along with the servo-operated pen-lift mechanism to reproduce the prepared artwork.

::: warning Before Starting a Drawing

Always verify the machine position, travel limits, pen-lift operation, and generated toolpath before executing a job. Keep the emergency stop or power-disconnection method accessible during testing.

:::

## Complete Software Pipeline

**Inkscape → Project Extensions → G-code → Universal G-code Sender → Arduino Controller → CNC Drawing Machine**

This pipeline connects vector artwork preparation, toolpath generation, machine communication, and physical drawing into a single workflow.
