import math

START_MESSAGE = """
  ▄▄▄▄    ▄▄▄       ██▓     ██▓         ▄▄▄▄     ██▓    ▄▄▄       ██████ ▄▄▄█████▓ ▓█████ ██▀███
 ▓█████▄ ▒████▄    ▓██▒    ▓██▒        ▓█████▄  ▓██▒   ▒████▄   ▒██    ▒ ▓  ██▒ ▓▒ ▓█   ▀▓██ ▒ ██▒
 ▒██▒ ▄██▒██  ▀█▄  ▒██░    ▒██░        ▒██▒ ▄██ ▒██░   ▒██  ▀█▄ ░ ▓██▄   ▒ ▓██░ ▒░ ▒███  ▓██ ░▄█ ▒
 ▒██░█▀  ░██▄▄▄▄██ ▒██░    ▒██░        ▒██░█▀   ▒██░   ░██▄▄▄▄██  ▒   ██▒░ ▓██▓ ░  ▒▓█  ▄▒██▀▀█▄
▒░▓█  ▀█▓▒▓█   ▓██▒░██████▒░██████    ▒░▓█  ▀█▓▒░██████▒▓█   ▓██▒██████▒▒  ▒██▒ ░ ▒░▒████░██▓ ▒██▒
░░▒▓███▀▒░▒▒   ▓▒█░░ ▒░▓  ░░ ▒░▓      ░░▒▓███▀▒░░ ▒░▓  ░▒▒   ▓▒█▒ ▒▓▒ ▒ ░  ▒ ░░   ░░░ ▒░ ░ ▒▓ ░▒▓░
░▒░▒   ░ ░ ░   ▒▒ ░░ ░ ▒  ░░ ░ ▒      ░▒░▒   ░ ░░ ░ ▒  ░ ░   ▒▒ ░ ░▒  ░ ░    ░    ░ ░ ░    ░▒ ░ ▒
  ░    ░   ░   ▒     ░ ░     ░ ░        ░    ░    ░ ░    ░   ▒  ░  ░  ░    ░          ░    ░░   ░
░ ░            ░  ░    ░  ░    ░      ░ ░      ░    ░        ░        ░           ░   ░     ░

Aggrandize the overall amount of suffering tainting our macrocosm under the aegis of Blasting a Ball™ provided a certain:
#1. velocity and height
#2. velocity and angle
#3. velocity, angle, and height
#4. velocity, angle, height, and gravity"""
END_MESSAGE = "\nWe hope you thoroughly enjoyed our signature Ball Blasting™ experience. Please come back soon!"
EARTH_GRAVITY = -9.81


def main():
    print(START_MESSAGE)

    prompt = "y"
    while prompt != "n":
        prompt = loop(prompt)

    print(END_MESSAGE)


def loop(prompt):
    """Determine whether to continue with the main loop or not.

    While checking for and reporting any errors, go through the process
    of determining the distance the ball will go, print it, and input
    whether the user would like to continue or not from standard input.
    """

    if prompt == "y":
        try:
            print("Ball distance (m): ", distance())
        except ValueError:
            print("Error detected in provided input!")

    return input("Retry (y/n)? ").lower()


def distance():
    """Get the scenario from the user and return the ball's distance.

    Input the scenario number from standard input, decide on the
    appropriate set of variables to ask from the user, and then compute
    and return the ball's horizontal distance.
    """

    match input("\nScenario (#): "):
        case "1":
            return calculate(velocity(), height(), 0, EARTH_GRAVITY)
        case "2":
            return calculate(velocity(), 0, angle(), EARTH_GRAVITY)
        case "3":
            return calculate(velocity(), height(), angle(), EARTH_GRAVITY)
        case "4":
            return calculate(velocity(), height(), angle(), gravity())
        case _:
            raise ValueError


def calculate(v, h, a, g):
    """Determine and return the ball's distance given some variables.

    Find out the horizontal distance the ball goes using its velocity,
    the blaster's height and angle, and the inhabited celestial body's
    gravity using a bunch of elementary physics magic.
    """

    vx = v * math.cos(a)
    vy = v * math.sin(a)
    t = (-vy - math.sqrt(vy**2 + 2 * g * -h)) / g
    d = vx * t

    return d


def velocity():
    """Get the ball's velocity from the user.

    Input the velocity of the ball being blasted in meters per second
    from standard input, check for any issues, and then return it.
    """

    v = float(input("Ball velocity (m/s): "))

    if v <= 0:
        raise ValueError

    return v


def height():
    """Get the blaster's height from the user.

    Input the height of the blaster in meters relative to either the
    water or an enemy ship from standard input, check for any issues,
    and then return it.
    """

    h = float(input("Blaster height (m): "))

    if h < 0:
        raise ValueError

    return h


def angle():
    """Get the blaster's angle from the user.

    Input the angle of the blaster in degrees from standard input, check
    for and try to correct any issues, and then return the final angle
    in radians.
    """

    a = float(input("Blaster angle (°): ")) % 360
    if a < 0:
        a + 360

    if a >= 90:
        raise ValueError

    return math.radians(a)


def gravity():
    """Get the surface gravity from the user.

    Input the gravity of the inhabited celestial body in meters per
    second squared from standard input, check for any issues, and then
    return it.
    """

    g = float(input("Surface gravity (m/s²): "))

    if g >= 0:
        raise ValueError

    return g


if __name__ == "__main__":
    main()
