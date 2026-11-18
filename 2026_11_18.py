def allocate_tasks(
        tasks: list[tuple[str, int, int]],
        capacities: list[int]
) -> tuple[list[list[str]], list[str], list[int]]:

    temp = sorted(tasks, key=lambda x: x[0])
    sorted_tasks = sorted(temp, key=lambda x: x[1], reverse=True)


    now_capacities = capacities.copy()
    failed = []
    worker = [[] for _ in capacities]

    for task in sorted_tasks:
        task_id, priority, cost = task
        
        capa_judge(task_id, cost, now_capacities, failed, worker)


    return (worker, failed, now_capacities)

def capa_judge(task_id, cost, now_capacities, failed, worker):

    for i, capacity in enumerate(now_capacities):
        if cost <= capacity:
            worker[i].append(task_id)
            now_capacities[i] -= cost
            return

    failed.append(task_id)
    return

# --- test ---
def test_potitive_allocate_tasks():
    tasks = [
        ("A", 3, 4),
        ("B", 5, 3),
        ("C", 4, 2),
        ("D", 2, 5)
    ]

    capacities = [5, 6]

    assert allocate_tasks(tasks, capacities) == (
    [["B", "C"], ["A"]],
    ["D"],
    [0, 2]
)

def test_same_priority_tasks():
    
    tasks = [
        ("C", 3, 2),
        ("A", 3, 3),
        ("B", 3, 2)
    ]

    capacities = [4, 4]
    
    assert allocate_tasks(tasks, capacities) == (
            [["A"], ["B", "C"]],
            [],
            [1, 0]
    )

def test_worker_not_exist():
    tasks = [
        ("A", 5, 2),
        ("B", 1, 1)
    ]

    capacities = []

    assert allocate_tasks(tasks, capacities) == (
        [],
        ["A", "B"],
        []
    )

def test_failed():

    tasks = [
        ("A", 5, 6),
        ("B", 4, 2),
        ("C", 3, 3),
        ("D", 2, 1)
    ]

    capacities = [3, 2]

    assert allocate_tasks(tasks, capacities) == (
        [["B", "D"], []],
        ["A", "C"],
        [0, 2]
    )

def test_empty_tasks():

    tasks = []
    capacities = [2, 2]

    assert allocate_tasks(tasks, capacities) == (
            [[], []],
            [],
            [2, 2]
            )

def test_empty_capacities():

    tasks = [
        ("A", 3, 4),
        ("B", 5, 3),
        ("C", 4, 2),
        ("D", 2, 5)
    ]
    
    capacities = []

    assert allocate_tasks(tasks, capacities) == (
            [],["B", "C", "A", "D"],[]
            )

def test_zero_worker():
    
    tasks = [
            ("A", 3, 4),
            ("B", 2, 2)
            ]

    capacities = [0, 4]

    assert allocate_tasks(tasks, capacities) == (
            [[],["A"]], ["B"], [0, 0]
            )
