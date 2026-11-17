def manage_jobs(
        commands: list[tuple]
) -> tuple[list[tuple[str, int]], list[str], list[int]]:

    queued = []
    executed = []
    failed = []
    success_added = []

    for index, command in enumerate(commands):
        handle = command[0]

        if handle == "ADD":
            job_id, priority = command[1:]
            if not handle_add(job_id, priority, queued, success_added):
                failed.append(index)

        elif handle == "RUN":
            if not handle_run(queued, executed):
                failed.append(index)

        elif handle == "CANCEL":
            job_id = command[1]
            if not handle_cancel(job_id, queued):
                failed.append(index)

        elif handle == "PRIORITY":
            job_id, new_priority = command[1:]
            if not handle_priority(job_id, new_priority, queued):
                failed.append(index)

    sorted_queued = sorted(queued, key=lambda x: x[1], reverse=True)
    sorted_tuple_queued = [tuple(sorted_job) for sorted_job in sorted_queued]

    return (sorted_tuple_queued, executed, failed)


def handle_add(job_id, priority, queued, success_added) -> bool:
    if job_id in success_added:
        return False
    
    elif priority < 1 or 5 < priority:
        return False

    queued.append([job_id, priority])
    success_added.append(job_id)
    return True

def handle_run(queued, executed) -> bool:
    priority = 0
    priority_job = ""
    index = 0

    for i, job in enumerate(queued):
        if priority < job[1]:
            priority_job, priority = job
            index = i

    if priority != 0:
        executed.append(priority_job)
        queued.pop(index)
        return True

    return False

def handle_cancel(job_id, queued) -> bool:
    for i, job in enumerate(queued):
        if job[0] == job_id:
            queued.pop(i)
            return True

    return False

def handle_priority(job_id, new_priority, queued) -> bool:
    if new_priority < 1 or 5 < new_priority:
        return False

    for i, job in enumerate(queued):
        if job[0] == job_id:
            job[1] = new_priority
            return True

    return False

# --- test ---
def test_positive_manage_jobs():
    commands = [
        ("ADD", "A", 2),
        ("ADD", "B", 5),
        ("ADD", "C", 3),
        ("RUN",),
        ("RUN",)
    ]
    assert manage_jobs(commands) == (
        [("A", 2)],
        ["B", "C"],
        []
    )

def test_change_priority():
    commands = [
        ("ADD", "A", 2),
        ("ADD", "B", 3),
        ("ADD", "C", 3),
        ("PRIORITY", "A", 3),
        ("RUN",),
        ("RUN",)
    ]

    assert manage_jobs(commands) == (
        [("C", 3)],
        ["A", "B"],
        []
    )

def test_cancel_and_reuse_id():
    commands = [
        ("ADD", "X", 4),
        ("CANCEL", "X"),
        ("ADD", "X", 2),
        ("ADD", "Y", 6),
        ("ADD", "Y", 2),
        ("RUN",),
        ("RUN",)
    ]

    assert manage_jobs(commands) == (
        [],
        ["Y"],
        [2, 3, 6]
    )

def test_failed_handle():
    commands = [
        ("RUN",),
        ("ADD", "A", 1),
        ("PRIORITY", "A", 0),
        ("PRIORITY", "A", 5),
        ("RUN",),
        ("CANCEL", "A"),
        ("PRIORITY", "A", 3)
    ]
    assert manage_jobs(commands) == (
        [],
        ["A"],
        [0, 2, 5, 6]
    )

def test_queued_order():
    commands = [
        ("ADD", "A", 2),
        ("ADD", "B", 4),
        ("ADD", "C", 4),
        ("ADD", "D", 1),
        ("PRIORITY", "A", 4)
    ]

    assert manage_jobs(commands) == (
                    [
            ("A", 4),
            ("B", 4),
            ("C", 4),
            ("D", 1)
        ],
        [],
        []
    )

def test_empty_commands():
    commands = []
    assert manage_jobs(commands) == ([],[],[])

def test_not_exist_job():
    commands = [
            ("ADD", "A", 1),
            ("PRIORITY", "B", 4)
            ]
    assert manage_jobs(commands) == (
            [
                ("A", 1)
            ],
            [],
            [1]
    )

def test_over_priority():
    commands = [
            ("ADD", "A", 99),
            ("ADD", "B", 0),
            ("ADD", "C", 2),
            ("PRIORITY", "C", 99)
            ]

    assert manage_jobs(commands) == (
            [
                ("C", 2)
            ],
            [],
            [0, 1, 3]
    )
