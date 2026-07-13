import random


def read_npk():
    """
    Temporary NPK Reader

    Future:
        Replace with
        RS485 Modbus Communication
    """

    nitrogen = random.randint(40, 60)

    phosphorus = random.randint(30, 50)

    potassium = random.randint(45, 65)

    return {

        "N": nitrogen,

        "P": phosphorus,

        "K": potassium

    }


if __name__ == "__main__":

    while True:

        print(read_npk())

        import time

        time.sleep(2)