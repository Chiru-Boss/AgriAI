import random


def read_dht():
    """
    Temporary DHT22 Reader

    Later:
        Replace fake values with
        actual ESP32 / DHT22 values.
    """

    temperature = round(random.uniform(10, 50), 1)

    humidity = round(random.uniform(60, 85), 1)

    return {

        "temperature": temperature,

        "humidity": humidity

    }


if __name__ == "__main__":

    while True:

        print(read_dht())

        import time

        time.sleep(2)