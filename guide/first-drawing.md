# Your first drawing

This section explains how to create a simple drawing in Inkscape, convert it into G-code using the installed extensions, and execute it on the CNC drawing machine using Universal G-code Sender (UGS).

The first test uses a simple square. It is easy to create, helps verify the X and Y movements, and makes it possible to identify dimensional or alignment problems.

## 1. Open and prepare Inkscape

1. Launch **Inkscape**.
2. Select **File → New** to create a blank document.
3. Open **File → Document Properties** or press `Shift + Ctrl + D`.
4. In the document properties panel, locate the page size settings.
5. Set the document units to **mm (millimetres)**.
6. Set the page dimensions according to the usable machine drawing area. The saved machine configuration specifies:
   - X-axis travel: 250 mm
   - Y-axis travel: 300 mm
7. Close the Document Properties panel.

For the first test, a 100 × 100 mm square will be used. Keep it comfortably inside the page boundaries rather than placing it directly at the edges.

## 2. Create a simple shape

Inkscape provides several tools for creating vector shapes.

### Common drawing tools

| Tool                 | Location / Shortcut | Purpose                                 |
| -------------------- | ------------------- | --------------------------------------- |
| Select and transform | Left toolbar / `F1` | Select, move, resize and rotate objects |
| Rectangle            | Left toolbar / `R`  | Create rectangles and squares           |
| Ellipse              | Left toolbar / `E`  | Create circles and ellipses             |
| Star and polygon     | Left toolbar        | Create stars and polygon shapes         |
| Bezier tool          | Left toolbar / `B`  | Draw custom paths using nodes           |
| Text tool            | Left toolbar / `T`  | Add text to the artwork                 |

### Draw the test square

1. Select the **Rectangle tool (R)** from the left toolbar.
2. Click and drag on the canvas to create a rectangle.
3. With the rectangle selected, locate the width and height fields in the tool controls bar at the top.
4. Set the width to `100 mm` and height to `100 mm`.
5. If the dimensions are linked, disable the aspect-ratio lock before entering the values if necessary.
6. Select the Selector tool (`F1`) and position the square inside the page.
7. Save the artwork using **File → Save As** and choose the SVG format.

The square is now a vector object. Vector objects can be resized without losing image quality and can be converted into paths for toolpath generation.

## 3. Understand objects and paths

Inkscape uses different object types. Some extensions require paths rather than ordinary shapes or text.

- **Object:** A general drawing element, such as a rectangle, circle or text object.
- **Path:** A vector shape represented by nodes and connecting curves or lines.
- **Object to Path:** Converts supported objects into editable vector paths.

To convert an object:

1. Select the object using the Selector tool (`F1`).
2. Open **Path → Object to Path** or press `Shift + Ctrl + C`.
3. The object is converted into a path.
4. Use the Node tool (`N`) to inspect and edit its nodes if required.

For CNC artwork, convert shapes and text into paths when required by the G-code extension. Text should be converted to paths before exporting so that the output does not depend on fonts installed on another computer.

## 4. Import and trace a bitmap image

A bitmap is an image made of pixels, such as a JPG or PNG. A CNC plotter needs vector paths to follow, so a bitmap image must first be converted into paths.

### Import an image

1. Open **File → Import** or press `Ctrl + I`.
2. Select a PNG or JPG image from the computer.
3. Click **Open**.
4. Choose the required import option and place the image on the canvas.
5. Resize and position it using the Selector tool.

For better tracing results, use a high-contrast image, preferably black artwork on a white background.

### Convert the bitmap into paths

1. Select the imported image.
2. Open **Path → Trace Bitmap** or press `Shift + Alt + B`.
3. The Trace Bitmap panel will appear.
4. For a simple black-and-white drawing, use the **Single scan → Brightness cutoff** option.
5. Adjust the threshold until the preview captures the required outlines.
6. Use the preview/update control if available in your version.
7. Click **Apply** to generate the vector result.

The traced vector is placed directly over the original bitmap.

8. Move the newly created vector slightly to confirm that the tracing worked.
9. Delete the original bitmap if it is no longer required.
10. Inspect the traced paths and remove unwanted marks or background details.

**Important:** Trace Bitmap does not automatically produce a perfect drawing. Low-quality images, shadows, complex backgrounds and excessive detail can create unwanted paths. Clean the vector before generating G-code.

## 5. Prepare artwork for plotting

Before generating G-code, inspect the artwork.

1. Select all the required drawing objects.
2. Convert shapes and text to paths where necessary using **Path → Object to Path**.
3. Remove unwanted objects, duplicate paths and background images.
4. Resize the artwork to fit inside the machine's usable drawing area.
5. Position the artwork within the document page.
6. Save the final SVG file using **File → Save**.

For a basic line drawing, use simple outlines instead of complicated filled regions. If the artwork contains filled areas, use the Hatch Fill extension to generate additional drawing paths.

## 6. Generate G-code using Inkscape extensions

The project uses the following extensions:

- **DSP G-code Tools V3:** Generates G-code from vector paths.
- **Servo V2:** Adds commands for raising and lowering the pen through the servo mechanism.
- **Hatch Fill:** Generates paths to fill enclosed regions.

### Generate the test square

1. Select the square or other artwork that needs to be plotted.
2. Open the **Extensions** menu from the top menu bar.
3. Locate the installed **DSP G-code Tools V3** extension.
4. Open its G-code generation interface.
5. Configure the available options according to the machine setup.

Typical parameters to check include:

| Parameter     |                     Example setting |
| ------------- | ----------------------------------: |
| Drawing speed |                         2500 mm/min |
| Travel speed  |                        10000 mm/min |
| Drawing area  |  Within the machine's usable travel |
| Pen control   | Enabled through the servo extension |

These are the example settings used in the project workflow, not a guarantee that every artwork or mechanical condition is safe at those speeds. Use conservative speeds when testing.

6. Apply the extension and generate the G-code.
7. If the extension provides a preview or output dialog, inspect the generated paths and pen-control commands.
8. Save the generated file with a `.gcode` or `.nc` extension, depending on the extension's output options.

### Add pen-lift commands

The servo-operated pen mechanism must raise the pen while the machine travels between separate drawing paths and lower it when drawing.

1. Select the artwork or generated paths as required by the Servo V2 extension.
2. Open **Extensions → Servo V2**.
3. Configure the pen-up and pen-down positions using the extension's available controls.
4. Apply the extension and generate or update the G-code.
5. Inspect the output to ensure that pen movement commands are included.

The exact menu labels and servo-angle fields depend on the installed extension version. Use the tested servo positions from the machine configuration rather than copying arbitrary values. In the project setup, the servo extension uses the configured pen-control commands (M3/M5); verify the generated file's command sequence before running it.

### Use Hatch Fill when required

For drawings that contain enclosed areas:

1. Select the closed shape.
2. Open **Extensions → Hatch Fill**.
3. Configure the hatch spacing and angle.
4. Generate the hatch paths.
5. Inspect the result to ensure that the lines remain inside the intended shape.
6. Generate G-code from the resulting paths using the project G-code tools.

For the first square test, Hatch Fill is not necessary because only the square outline is being drawn.

## 7. Connect the machine to UGS

Universal G-code Sender communicates with the Arduino controller through a USB serial connection.

### Connect the USB cable

1. Power the CNC machine using its 12V supply.
2. Connect the Arduino Uno to the computer using a USB cable.
3. Launch **Universal G-code Sender (UGS)**.
4. Locate the connection controls near the top of the UGS window.
5. Select the correct serial port.

Common serial port names:

| Operating system | Typical port name                               |
| ---------------- | ----------------------------------------------- |
| Linux            | `/dev/ttyACM0` or `/dev/ttyUSB0`                |
| Windows          | `COM3`, `COM4`, etc.                            |
| macOS            | `/dev/cu.usbmodem...` or `/dev/cu.usbserial...` |

The actual port depends on the computer and USB interface.

6. Select the firmware profile compatible with the installed controller.
7. Set the baud rate to `115200`, as used by the project's controller configuration.
8. Click **Connect**.

After a successful connection, the UGS console should display a controller startup message or status response.

If the connection fails:

- Check that the USB cable supports data transfer.
- Confirm that the correct serial port is selected.
- Close the Arduino IDE Serial Monitor or any other application using the same port.
- Check serial-port permissions on Linux.
- Verify that the baud rate matches the firmware.

## 8. Understand the UGS interface

UGS provides several controls for operating and monitoring the CNC machine.

| Interface area      | Purpose                                           |
| ------------------- | ------------------------------------------------- |
| Connection controls | Select the serial port, firmware and baud rate    |
| Console             | Send commands and view controller responses       |
| Machine Control     | Jog the X and Y axes and control machine movement |
| File Mode           | Load and execute a G-code file                    |
| Visualizer          | Preview the loaded toolpath                       |
| Machine status      | Monitor the controller state and position         |

The exact arrangement of panels may differ between UGS versions. Panels can also be rearranged in the UGS Platform interface.

### Home the machine

1. Open the **Console** panel.
2. Enter the command `$H`.
3. Press Enter.
4. Allow both axes to move towards their respective limit switches.
5. Confirm that both axes stop correctly and the controller returns to an idle state.

Homing establishes the machine reference position. Perform it before starting a normal drawing job.

### Jog the machine manually

Jogging allows the operator to move the carriage manually using UGS.

1. Open the **Machine Control** panel.
2. Locate the X/Y jog controls.
3. Select a small movement distance, such as 1 mm or 10 mm.
4. Select millimetres as the movement unit.
5. Use the directional controls to move the X and Y axes.
6. Observe the actual direction of movement and confirm that it matches the selected direction.

The directional buttons control the corresponding axes:

- X+ and X− move along the horizontal axis.
- Y+ and Y− move along the vertical axis.

Use small jog distances during the first test. Do not command movement beyond the available mechanical travel.

## 9. Load and run the G-code file

Once the machine is connected and homed, the generated G-code can be executed.

1. Open the **File Mode** panel in UGS.
2. Click the file-open or load button.
3. Browse to the G-code file generated by Inkscape.
4. Select the file and open it.
5. Wait for UGS to load and display the toolpath in the Visualizer.
6. Inspect the preview to confirm that the drawing fits within the machine's working area.
7. Ensure that the pen is correctly installed and that the paper is secured to the drawing surface.
8. Confirm that the machine is homed and the pen-up position provides sufficient clearance.
9. Start the job using the **Send/Run** control in File Mode.
10. Observe the machine during the initial movement. Be ready to stop the job if the carriage moves in the wrong direction, the pen applies excessive pressure or the machine reaches a mechanical limit.

Do not leave the machine unattended while a job is running.

## 10. Expected result

After completing the workflow, the machine should draw a square with approximately 100 mm sides on the paper.

Expected observations:

- The X-axis moves horizontally and the Y-axis moves vertically.
- The pen remains raised while the machine travels between drawing paths.
- The pen lowers when the square outline is being drawn.
- The four sides form a closed square.
- The measured dimensions should be close to 100 × 100 mm.
- The square should have approximately equal diagonals if the axes are correctly aligned.

If the square is too large or too small, recalibrate the steps/mm settings. If the diagonals differ, inspect the mechanical squareness of the frame and guide assemblies. If the pen draws during travel, check the servo pen-lift configuration.

The successful completion of this test confirms the basic artwork-to-G-code-to-machine workflow and provides a starting point for plotting more detailed designs.
