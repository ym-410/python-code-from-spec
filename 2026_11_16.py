def manage_reservations(
        stock: dict[str, int],
        commands: list[tuple]
) -> tuple[dict[str, int], dict[str, tuple[str, int]], list[str], list[int]]:

    current_stock = stock.copy()
    valid_reservations = {}
    used_id = []
    confirmed = []
    failed = []

    for i, command in enumerate(commands):
        handle, reservation_id = command[:2]

        if handle == "RESERVE":
            # print("==RESERVE==")
            product, quantity = command[2:]

            if not reserve(reservation_id, product, quantity, used_id, current_stock, valid_reservations):
                failed.append(i)

        elif handle == "CONFIRM":
            # print("==CONFIRM==")
            if not confirm(reservation_id, valid_reservations, confirmed):
                failed.append(i)

        elif handle == "CANCEL":
            # print("==CANCEL==")
            if not cancel(reservation_id, valid_reservations, current_stock):
                failed.append(i)

    tuple_valid_reservations = {}
    for key, valid_reservation in valid_reservations.items():
        tuple_valid_reservations[key] = tuple(valid_reservation)
        
    return (current_stock, tuple_valid_reservations, confirmed, failed)

def reserve(reservation_id, product, quantity, used_id, current_stock, valid_reservations):
    if reservation_id in used_id:
        return False

    elif product not in current_stock:
        return False

    elif quantity < 1:
        return False
    
    elif current_stock[product] < quantity:
        return False

    current_stock[product] -= quantity
    used_id.append(reservation_id)
    valid_reservations[reservation_id] = [product, quantity]

    return True


def confirm(reservation_id, valid_reservations, confirmed):
    if reservation_id in valid_reservations:
        confirmed.append(reservation_id)
        del valid_reservations[reservation_id]
        return True

    return False

def cancel(reservation_id, valid_reservations, current_stock):

    if reservation_id in valid_reservations:
        product, quantity = valid_reservations[reservation_id]
        current_stock[product] += quantity
        del valid_reservations[reservation_id]
        return True
    
    return False

# --- test ---

stock1 = {"apple": 5, "banana": 3}

commands1 = [
    ("RESERVE", "R001", "apple", 3),
    ("RESERVE", "R002", "banana", 1),
    ("CONFIRM", "R001"),
    ("CANCEL", "R002")
]

stock2 = {"apple": 4}

commands2 = [
    ("RESERVE", "A", "apple", 3),
    ("RESERVE", "B", "apple", 2),
    ("CANCEL", "A"),
    ("RESERVE", "B", "apple", 2),
    ("RESERVE", "A", "apple", 1),
    ("CONFIRM", "B")
]

stock3 = {"pen": 10}

commands3 = [
    ("RESERVE", "X", "pen", 4),
    ("RESERVE", "Y", "pen", 3),
    ("CONFIRM", "X"),
    ("CANCEL", "unknown")
]

stock4 = {"book": 5}

commands4 = [
    ("RESERVE", "R1", "book", 2),
    ("RESERVE", "R1", "book", 1),
    ("CONFIRM", "R1"),
    ("CONFIRM", "R1"),
    ("CANCEL", "R1")
]

stock5 = {}

stock6 = {"apple": 2}

commands6 = [
        ("RESERVE", "R1", "apple", 10),
        ("RESERVE", "R2", "apple", 1),
        ("CONFIRM", "R2"),
]
commands7 = []


def test_positive_manage_reservations():
    assert manage_reservations(stock1, commands1) == (
            {"apple": 2, "banana": 3},
            {},
            ["R001"],
            []
    )

def test_reserve_failed_reuse():
    assert manage_reservations(stock2, commands2) == (
            {"apple": 2},
            {},
            ["B"],
            [1, 4]
    )

def test_remain_reservation():
    assert manage_reservations(stock3, commands3) == (
            {"pen": 3},
            {"Y": ("pen", 3)},
            ["X"],
            [3]
    )

def test_duplication_reservation_id():
    assert manage_reservations(stock4, commands4) == (
            {"book": 3},
            {},
            ["R1"],
            [1, 3, 4]
    )

def test_stock_empty():
    assert manage_reservations(stock5, commands1) == ({},{},[],[0, 1, 2, 3])

def test_stock_below_zero():
    assert manage_reservations(stock6, commands6) == ({"apple": 1}, {}, ["R2"], [0])

def test_commands_empty():
    assert manage_reservations(stock1, commands7) == ({"apple": 5, "banana": 3}, {}, [], [])
