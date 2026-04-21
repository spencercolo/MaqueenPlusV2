def start_robot():
    global left_velocity, right_velocity
    left_velocity = 50
    right_velocity = 50
    while True:
        if maqueenPlusV2.read_ultrasonic(DigitalPin.P13, DigitalPin.P14):
            stop_robot()
        left_1 = maqueenPlusV2.read_line_sensor_state(maqueenPlusV2.MyEnumLineSensor.SENSOR_L1)
        right_1 = maqueenPlusV2.read_line_sensor_state(maqueenPlusV2.MyEnumLineSensor.SENSOR_R1)
        mid = maqueenPlusV2.read_line_sensor_state(maqueenPlusV2.MyEnumLineSensor.SENSOR_M)
        if mid == 0:
            left_velocity = (left_velocity + right_velocity) / 2
            right_velocity = left_velocity
            update_motor("both", left_velocity)
        elif right_1 == 0:
            left_velocity = min(left_velocity + 10, 100)
            right_velocity = max(right_velocity - 10, 0)
            update_motor("l", left_velocity)
            update_motor("r", right_velocity)
        elif left_1 == 0:
            left_velocity = max(left_velocity - 10, 0)
            right_velocity = min(right_velocity + 10, 100)
            update_motor("l", left_velocity)
            update_motor("r", right_velocity)
        else:
            left_velocity = (left_velocity + right_velocity) / 2
            right_velocity = left_velocity
            update_motor("both", -left_velocity)
def stop_robot():
    while True:
        if maqueenPlusV2.read_ultrasonic(DigitalPin.P13, DigitalPin.P14) > 16:
            return

def on_button_pressed_a():
    start_robot()
input.on_button_pressed(Button.A, on_button_pressed_a)

right_velocity = 0
left_velocity = 0
maqueenPlusV2.i2c_init()
def update_motor(motor: any, velocity: number):
    if motor == "l":
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.LEFT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            velocity)
    elif motor == "r":
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.RIGHT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            velocity)
    else:
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.ALL_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            velocity)
basic.show_leds("""
    . # # # #
    # . . . .
    . # # # .
    . . . . #
    # # # # .
    """)