from mbrobot_plusV2 import *
# Your code follows here.
def search():
    maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.LEFT_MOTOR,
        maqueenPlusV2.MyEnumDir.FORWARD,
        30)
    maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.RIGHT_MOTOR,
        maqueenPlusV2.MyEnumDir.BACKWARD,
        30)
def motor_control():
    if H1 > 160 or H2 > 160 or H3 > 160:
        maqueenPlusV2.control_motor_stop(maqueenPlusV2.MyEnumMotor.ALL_MOTOR)
    elif X1 < 140 or X2 < 140 or X3 < 140:
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.LEFT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            15)
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.RIGHT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            30)
    elif X1 > 180 or X2 > 180 or X3 > 180:
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.LEFT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            30)
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.RIGHT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            15)
    else:
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.LEFT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            30)
        maqueenPlusV2.control_motor(maqueenPlusV2.MyEnumMotor.RIGHT_MOTOR,
            maqueenPlusV2.MyEnumDir.FORWARD,
            30)
X3 = 0
X2 = 0
X1 = 0
H3 = 0
H2 = 0
H1 = 0
maqueenPlusV2.i2c_init()
maqueenPlusV2.control_motor_stop(maqueenPlusV2.MyEnumMotor.ALL_MOTOR)
huskylens.init_i2c()
huskylens.init_mode(protocolAlgorithm.ALGORITHM_COLOR_RECOGNITION)

def on_forever():
    global X1, X2, X3, H1, H2, H3
    huskylens.request()
    if huskylens.isAppear_s(HUSKYLENSResultType_t.HUSKYLENS_RESULT_BLOCK):
        if huskylens.is_appear(1, HUSKYLENSResultType_t.HUSKYLENS_RESULT_BLOCK) or huskylens.is_appear(2, HUSKYLENSResultType_t.HUSKYLENS_RESULT_BLOCK) or huskylens.is_appear(3, HUSKYLENSResultType_t.HUSKYLENS_RESULT_BLOCK):
            # set the x-coords from the 3 boxes
            X1 = huskylens.reade_box(1, Content1.X_CENTER)
            X2 = huskylens.reade_box(2, Content1.X_CENTER)
            X3 = huskylens.reade_box(3, Content1.X_CENTER)
            # set the heights from the 3 boxes
            H1 = huskylens.reade_box(1, Content1.HEIGHT)
            H2 = huskylens.reade_box(2, Content1.HEIGHT)
            H3 = huskylens.reade_box(3, Content1.HEIGHT)
            motor_control()
            basic.show_number(1)
            basic.pause(100)
            basic.show_icon(IconNames.YES)
            basic.pause(100)
        else:
            basic.show_icon(IconNames.NO)
            basic.pause(100)
            search()
    else:
        search()
basic.forever(on_forever)