from step3_frozen import SETTINGS

NOT_GIVEN = sentinel("NOT_GIVEN")


def net_price(total, discount=NOT_GIVEN, settings=SETTINGS):
    if discount is NOT_GIVEN:
        discount = settings["discount"]  # nothing said: use settings
    if discount is None:
        return total  # explicitly no discount
    return total * (1 - discount)


if __name__ == "__main__":
    print("net_price(100)       ", net_price(100))
    print("net_price(100, None) ", net_price(100, None))
    print("net_price(100, 0.20) ", net_price(100, 0.20))
    print("default value:       ", NOT_GIVEN)
