import math


def main():
    print("""ball blaster units: meters, seconds, degrees
scenario 1: shoot horizontally into water
scenario 2: shoot at angle to enemy at same level
scenario 3: shoot at angle to enemy at lower level""")

    while True:
        try:
            loop_logic()
        except ValueError:
            print("holy goofy ahh input gng")

        match input("wanna keep going (y/n)?? "):
            case "y":
                continue
            case "n":
                break
            case _:
                raise ValueError


def loop_logic():
    match input("\nblaster scenario?? "):
        case "1":
            scenario_1()
        case "2":
            scenario_2()
        case "3":
            scenario_3()
        case _:
            raise ValueError


def scenario_1():
    v = input_velocity()
    h = input_height()

    t = math.sqrt(h / -4.905)
    d = v * t

    print("ball distance:", d)


def scenario_2():
    v = input_velocity()
    a = input_angle()

    vx = v * math.cos(a)
    vy = v * math.sin(a)
    t = vy / 4.905
    dx = vx * t

    print("ball distance:", dx)


def scenario_3():
    v = input_velocity()
    a = input_angle()
    h = input_height()

    vx = v * math.cos(a)
    vy = v * math.sin(a)
    t = (-vy - math.sqrt(vy**2 - 19.62 * h)) / -9.81
    dx = vx * t

    print("ball distance:", dx)


def input_velocity():
    v = float(input("ball velocity?? "))

    if v <= 0:
        raise ValueError

    return v


def input_height():
    h = -float(input("blaster height?? "))

    if h > 0:
        raise ValueError

    return h


def input_angle():
    a = float(input("blaster angle?? ")) % 360
    if a < 0:
        a + 360

    if a >= 90:
        raise ValueError

    return math.radians(a)


if __name__ == "__main__":
    main()
