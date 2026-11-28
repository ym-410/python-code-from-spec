def process_cache(
        capacity: int,
        commands: list[tuple]
) -> tuple[dict[str, str], list[tuple[str, str | None]], list[str]]:

    caches = {}
    caches_result = {}
    get_log = []
    del_lru = []

    for i, command in enumerate(commands):
        handle, timestamp, key = command[:3]

        for cache_key in list(caches.keys()):
            if caches[cache_key][2] <= timestamp:
                del caches[cache_key]

        if handle == "SET":
            handle_set(timestamp, key, command, caches, capacity, del_lru, i)

        elif handle == "GET":
            if key not in caches:
                get_log.append((key, None))

            else:
                get_log.append((key, caches[key][0]))
                caches[key][1] = i

        elif handle == "DELETE":
            if key in caches:
                del caches[key]
        
    for key in caches.keys():
        caches_result[key] = caches[key][0]

    return (caches_result, get_log, del_lru)

def handle_set(timestamp, key, command, caches, capacity, del_lru, i):
    value, ttl = command[3:]

    if capacity == 0:
        return

    elif len(caches) >= capacity and key not in caches:
        old = i
        old_key = ""
        for cache_key in caches:
            if caches[cache_key][1] <= old:
                old = caches[cache_key][1]
                old_key = cache_key

        del_lru.append(old_key)
        del caches[old_key]


    caches[key] = [value, i, timestamp+ttl]


# --- test ---

def test_positive():

    capacity = 2

    commands = [
        ("SET", 0, "A", "apple", 5),
        ("SET", 1, "B", "banana", 10),
        ("GET", 2, "A"),
        ("SET", 3, "C", "cherry", 10),
        ("GET", 4, "B"),
        ("GET", 4, "C")
    ]
    assert process_cache(capacity, commands) == (
        {"A": "apple", "C": "cherry"},
        [
            ("A", "apple"),
            ("B", None),
            ("C", "cherry")
        ],
        ["B"]
    )

def test_expire_ttl():
        

    capacity = 2

    commands = [
        ("SET", 10, "X", "old", 3),
        ("GET", 12, "X"),
        ("GET", 13, "X"),
        ("SET", 13, "Y", "yes", 2),
        ("SET", 14, "Z", "z", 5),
        ("GET", 15, "Y")
    ]
    assert process_cache(capacity, commands) == (
        {"Z": "z"},
        [
            ("X", "old"),
            ("X", None),
            ("Y", None)
        ],
        []
    )

def test_set_overwrite():

    capacity = 2
    commands = [

        ("SET", 0, "A", "v1", 20),
        ("SET", 1, "B", "b", 20),
        ("SET", 2, "A", "v2", 3),
        ("SET", 3, "C", "c", 20),
        ("GET", 4, "A"),
        ("GET", 5, "A"),
        ("GET", 5, "C")
    ]
    
    assert process_cache(capacity, commands) == (
        {"C": "c"},
        [
            ("A", "v2"),
            ("A", None),
            ("C", "c")
        ],
        ["B"]
    )

def test_zero_capacity():

    capacity = 0

    commands = [
        ("SET", 0, "A", "one", 10),
        ("GET", 0, "A"),
        ("DELETE", 1, "A")
    ]

    assert process_cache(capacity, commands) == (
        {},
        [("A", None)],
        []
    )

def test_delete_and_reusing():

    capacity = 2

    commands = [
        ("SET", 0, "a", "1", 10),
        ("SET", 0, "b", "2", 10),
        ("DELETE", 1, "a"),
        ("SET", 2, "c", "3", 10),
        ("GET", 3, "a"),
        ("DELETE", 4, "unknown"),
        ("GET", 4, "b")
    ]
    
    assert process_cache(capacity, commands) == (
        {"b": "2", "c": "3"},
        [
            ("a", None),
            ("b", "2")
        ],
        []
    )

def test_empty_commands():
    capacity = 3
    commands = []

    assert process_cache(capacity, commands) == (
            {},
            [],
            []
    )

def test_capacity_one():
    capacity = 1
    commands = [
            ("SET", 0, "A", "value1", 10),
            ("SET", 2, "B", "value2", 8),
            ("SET", 10, "C", "value3", 10)
    ]


    assert process_cache(capacity, commands) == (
            {"C": "value3"},
            [],
            ["A"]
    )

def test_just_limit_get():
    capacity = 2
    commands = [
            ("SET", 0, "A", "value1", 3),
            ("GET", 3, "A")
            ]
    assert process_cache(capacity, commands) == (
            {},
            [("A", None)],
            []
    )
