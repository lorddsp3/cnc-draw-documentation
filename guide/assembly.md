# Mechanical Assembly

The mechanical assembly of the CNC drawing machine consists of a two-axis motion system built using 3D-printed components, linear guides, smooth steel rods, stepper motors, timing belts, and a servo-operated pen-lift mechanism.

The complete assembly is mounted on a flat wooden base, which provides structural support and maintains the alignment of the moving components.

## 1. Frame

The frame forms the foundation of the CNC plotter. It supports the linear motion system, stepper motor mounts, idler mounts, and the complete moving assembly.

**Components used:**

- Wooden base board
- Base end – Powered
- Base end – Idle
- Raft mount
- Screws, nuts, and washers

**Assembly procedure:**

1. Place the wooden board on a flat and stable surface.
2. Position the powered and idle base-end components at opposite ends of the board.
3. Align both supports parallel to each other to ensure proper positioning of the X-axis mechanism.
4. Secure the printed supports to the wooden board using suitable screws.
5. Install the X-axis linear guide between the two supports.
6. Attach the raft mount to the sliding block of the linear guide.

The powered end accommodates the X-axis stepper motor and drive pulley, while the idle end supports the idler pulley. Together, these components form the primary X-axis drive assembly.

## 2. Guide Rails and Linear Bearings

The linear motion system enables controlled movement along the X and Y axes. It consists of a linear guide for the X-axis and smooth steel rods with linear bearings for the Y-axis.

**Components used:**

- Linear guide rail and sliding block
- Smooth steel rods
- Linear bearings
- Raft assembly
- Y servo housing
- Y pen end

**Assembly procedure:**

1. Mount the linear guide securely between the two frame supports.
2. Check that the sliding block moves freely along the entire length of the guide.
3. Install the Y-axis stepper motor onto the raft assembly.
4. Fit the linear bearings into their respective 3D-printed housings.
5. Secure the bearings properly using the designated mounting arrangements.
6. Insert the smooth steel rods through the linear bearings.
7. Connect the rod assembly to the Y servo housing and Y pen end to form the Y-axis carriage.
8. Align both rods parallel to each other and ensure that the carriage moves smoothly along their length.

The X-axis linear guide controls the side-to-side movement of the raft assembly, while the Y-axis smooth rods and linear bearings guide the pen carriage in the perpendicular direction.

## 3. Belts and Pulleys

The timing belt and pulley mechanism transfers rotational motion from the stepper motors into linear movement. This arrangement enables precise positioning of the moving assemblies along both axes.

**Components used:**

- GT2 timing belts
- GT2 drive pulleys
- Idler pulleys
- Stepper motors
- Belt mounting points

**Assembly procedure:**

1. Attach the GT2 drive pulley to the X-axis stepper motor shaft.
2. Mount the motor onto the powered base end.
3. Install the idler pulley at the opposite end of the frame.
4. Route the X-axis timing belt around the drive pulley and idler pulley.
5. Secure the belt to the raft mount using the designated belt mounting arrangement.
6. Install the Y-axis drive pulley onto the Y-axis stepper motor shaft.
7. Route the Y-axis timing belt through the raft assembly and around its corresponding drive and idler pulleys.
8. Secure the belt to the Y-axis carriage using the designated mounting points.
9. Adjust the belt tension to maintain proper engagement with the pulleys.

Proper belt tension is important for accurate movement. Loose belts may cause slipping, positioning errors, and backlash, whereas excessively tight belts can increase friction and place unnecessary load on the motors and bearings.

## 4. Pen-Lift Mechanism

The pen-lift mechanism controls the vertical movement of the pen, allowing it to make contact with or move away from the drawing surface.

A micro servo motor operates this mechanism through a printed servo arm and pen slider mounted on the Y-axis carriage.

**Components used:**

- Y servo housing
- Micro servo motor
- Servo arm
- Pen slider
- Pen holder assembly

**Assembly procedure:**

1. Install the micro servo motor into the Y servo housing.
2. Position the servo arm onto the motor shaft.
3. Set the servo arm to the required initial position before securing it.
4. Assemble the pen slider onto the pen carriage.
5. Connect the servo arm to the pen slider using the designated linkage mechanism.
6. Ensure that the slider can move vertically without obstruction.
7. Adjust the servo movement to provide sufficient pen clearance and drawing contact without forcing the mechanism beyond its mechanical limits.

The servo-operated mechanism provides two basic operating states:

- **Pen up:** The pen is lifted away from the drawing surface during repositioning.
- **Pen down:** The pen is lowered onto the drawing surface to produce the required lines and patterns.

## 5. Mounting Limit Switches

Limit switches are used to detect the reference positions of the X and Y axes. They allow the controller to establish a known machine position during the homing operation.

**Components used:**

- Roller limit switches
- Mounting screws
- Switch mounting points
- Connecting wires

**Assembly procedure:**

1. Identify the designated limit-switch mounting positions on the frame.
2. Mount the switches near the corresponding axis travel limits.
3. Position each switch so that the moving carriage or its designated contact point can activate the roller.
4. Secure the switches using suitable screws.
5. Adjust the switch positions to ensure reliable activation when the carriage reaches the reference position.
6. Ensure that the switches do not interfere with normal axis movement.
7. Route the switch wires safely towards the controller.

During operation, the controller uses the signals generated by the limit switches to identify the machine's reference position. This process, known as homing, allows the CNC plotter to establish a consistent starting position before executing drawing commands.
