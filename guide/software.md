# Software & extensions

## Required software

| Software                      | Purpose                                                                      | Link                                                                        |
| ----------------------------- | ---------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Arduino IDE                   | Upload the custom motion-control firmware to the Arduino Uno                 | [Arduino IDE](https://www.arduino.cc/en/software)                           |
| Inkscape 1.4.4                | Create and edit vector artwork for drawing                                   | [Inkscape](https://inkscape.org/release/)                                   |
| Universal G-code Sender (UGS) | Connect to the machine, send G-code commands and monitor the drawing process | [UGS Downloads](https://github.com/winder/Universal-G-Code-Sender/releases) |

## Extensions

The Inkscape extensions used in this project convert vector artwork into G-code instructions that can be interpreted by the CNC machine.

| Extension           | Purpose                                                                           |
| ------------------- | --------------------------------------------------------------------------------- |
| DSP G-code Tools V3 | Generate G-code toolpaths from the prepared vector artwork.                       |
| Servo V2            | Add pen-lift commands to control the servo-operated pen mechanism.                |
| Hatch Fill          | Generate filling paths inside closed shapes to produce shaded or filled drawings. |

### Installing the extensions

1. Download the required extension files and extract the downloaded archives.
2. Locate the Inkscape user extensions directory:
   - **Linux:** `~/.config/inkscape/extensions/`
   - **Windows:** `%APPDATA%\inkscape\extensions\`
3. Copy the extension files, including their `.inx` and associated `.py` files, into the extensions directory. Preserve any folder structure required by the extension package.
4. Restart Inkscape so that it can load the newly installed extensions.
5. Open the **Extensions** menu and check that the installed tools are available.

## Workflow

1. **Prepare artwork:** Create or import the required drawing in Inkscape. Set the document dimensions to match the intended drawing area and convert objects into suitable paths.
2. **Generate G-code:** Use DSP G-code Tools V3 to generate the toolpath. Configure the drawing and travel speeds, and use Servo V2 to include pen-up and pen-down commands. Apply Hatch Fill when filled or shaded regions are required.
3. **Load the G-code:** Save the generated G-code file and open it in Universal G-code Sender. Inspect the toolpath in the visualizer before starting.
4. **Home and execute:** Connect UGS to the Arduino controller, home the machine, position the pen and start the job. The controller interprets the G-code and operates the X/Y axes and pen-lift mechanism to reproduce the artwork.
