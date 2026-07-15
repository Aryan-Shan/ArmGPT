#include <Servo.h>

Servo baseServo;
Servo arm1Servo;
Servo arm2Servo;
Servo gripperServo;

int basePos = 90;
int arm1Pos = 45;
int arm2Pos = 90;
int gripperPos = 120;

void setup()
{
    Serial.begin(115200);
    Serial.setTimeout(5);

    baseServo.attach(9);
    arm1Servo.attach(10);
    arm2Servo.attach(11);
    gripperServo.attach(8);

    baseServo.write(basePos);
    arm1Servo.write(arm1Pos);
    arm2Servo.write(arm2Pos);
    gripperServo.write(gripperPos);

    Serial.println("READY");
}

void loop()
{
    if (Serial.available())
    {
        String data = Serial.readStringUntil('\n');

        int b, a1, a2, g;

        int parsed = sscanf(
            data.c_str(),
            "%d,%d,%d,%d",
            &b,
            &a1,
            &a2,
            &g
        );

        if (parsed == 4)
        {
            basePos = constrain(b, 0, 180);
            arm1Pos = constrain(a1, 0, 90);
            arm2Pos = constrain(a2, 0, 180);
            gripperPos = constrain(g, 60, 180);

            baseServo.write(basePos);
            arm1Servo.write(arm1Pos);
            arm2Servo.write(arm2Pos);
            gripperServo.write(gripperPos);
        }
    }
}
