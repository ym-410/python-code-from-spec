def execute_tasks(
        tasks: dict[str, list[str]],
        commands: list[tuple]
) -> tuple[list[str], list[str], list[tuple[str, int]], list[int]]:

    completed = []
    available = []
    check_result = []
    failed = []

    for task_id, depend in tasks.items():
        if len(depend) == 0:
            available.append(task_id)

    for i, command in enumerate(commands):
        handle = command[0]

        if handle == "COMPLETE":
            task_id = command[1]
            
            if not handle_completed(task_id, tasks, completed, available):
                failed.append(i)

        elif handle == "CHECK":
            check_result.append(("CHECK", len(available)))

    sorted_available = sorted(available)
    return (completed, sorted_available, check_result, failed)


def handle_completed(task_id, tasks, completed, available):
    if task_id not in tasks:
        return False
    
    elif task_id in completed:
        return False

    else:
        for child in tasks[task_id]:
            if child not in completed:
                return False

    completed.append(task_id)
    available.remove(task_id)

    for task, depend in tasks.items():
        if all(x in completed for x in depend) and task not in available and task not in completed:
            available.append(task)

    return True


# --- test ---

def test_potitive():

    tasks = {
        "A": [],
        "B": ["A"],
        "C": ["A"],
        "D": ["B", "C"]
    }

    commands = [
        ("CHECK",),
        ("COMPLETE", "B"),
        ("COMPLETE", "A"),
        ("CHECK",),
        ("COMPLETE", "B"),
        ("COMPLETE", "C"),
        ("COMPLETE", "D"),
        ("CHECK",)
        ]
    assert execute_tasks(tasks, commands) == (
        ["A", "B", "C", "D"],
        [],
        [
            ("CHECK", 1),
            ("CHECK", 2),
            ("CHECK", 0)
        ],
        [1]
    )

def test_not_existed_task_and_duplicate():

    tasks = {
        "A": [],
        "B": ["A"],
        "C": []
    }

    commands = [
        ("COMPLETE", "X"),
        ("COMPLETE", "A"),
        ("COMPLETE", "A"),
        ("CHECK",)
    ]

    assert execute_tasks(tasks, commands) == (
        ["A"],
        ["B", "C"],
        [("CHECK", 2)],
        [0, 2]
    )

def test_empty_commands():

    tasks = {
        "A": [],
        "B": ["A"],
        "C": []
    }

    commands = []
    assert execute_tasks(tasks, commands) == (
        [],
        ["A", "C"],
        [],
        []
    )

def test_no_depends():
    tasks = {
        "A": [],
        "B": [],
        "C": []
    }

    commands = [
        ("CHECK",),
        ("COMPLETE", "C"),
        ("CHECK",),
        ("COMPLETE", "A")
    ]
    assert execute_tasks(tasks, commands) == (
        ["C", "A"],
        ["B"],
        [
            ("CHECK", 3),
            ("CHECK", 2)
        ],
        []
    )

def test_empty_tasks():
    tasks = {}
    commands = [
            ("CHECK",),
            ("COMPLETE", "C")
    ]

    assert execute_tasks(tasks, commands) == (
            [],
            [],
            [
                ("CHECK", 0)
            ],
            [1]
    )

def test_check_continuous():
    tasks = {"A": []}
    commands = [
            ("CHECK",),
            ("CHECK",),
            ("CHECK",),
    ]

    assert execute_tasks(tasks, commands) == (
            [],
            ["A"],
            [
                ("CHECK", 1),
                ("CHECK", 1),
                ("CHECK", 1)
             ],
            []
    )

def test_re_complete():
    tasks = {
            "A": []
            }
    commands = [
            ("COMPLETE", "A"),
            ("COMPLETE", "A")
    ]

    assert execute_tasks(tasks, commands) == (
            ["A"],
            [],
            [],
            [1]
    )
