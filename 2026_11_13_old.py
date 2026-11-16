def rate_limit(
        requests: list[tuple[int, str]],
        window: int,
        limit: int
) -> tuple[list[int], list[int]]:

    sorted_requests = sorted(requests)
    allowed_indices = []
    rejected_indices = []

    for i, request in enumerate(requests):
        time, user = request

        win_start = time - window
        win_end = time
    
        if is_over_limit(sorted_requests, limit, user, win_start, win_end):
            rejected_indices.append(i)
        else:
            allowed_indices.append(i)

    return (allowed_indices, rejected_indices)

def is_over_limit(allowed_indices, requests, limit, user, start, end) -> bool:
    count = 0
    for request in allowed_indices:
        t, u = request

        if u == user and start < t <= end:
            count += 1

            if count > limit:
                return True
    return False



"""
def is_over_limit(requests, limit, user, start, end) -> bool:
    loop_count = 0
    request_count = 0
    while loop_count <= len(requests) - 1:
        if requests[loop_count][1] == user:
            if start < requests[loop_count][0] <= end:
                request_count += 1
                if request_count >= limit:
                    return True
        loop_count += 1
    return False
"""
# --- test ---

requests = [
    (1, "alice"),
    (3, "alice"),
    (5, "alice"),
    (7, "alice"),
    (12, "alice")
]

window = 10
limit = 2

requests2 = [
    (1, "alice"),
    (2, "bob"),
    (3, "alice"),
    (4, "bob"),
    (5, "alice")
]

window2 = 10
limit2 = 2

requests3 = [
    (20, "alice"),
    (5, "alice"),
    (10, "alice"),
    (15, "alice")
]

window3 = 10
limit3 = 2

print(rate_limit(requests, window, limit)) 

def test_rate_limit():
    # assert rate_limit(requests, window, limit) == ([0, 1, 4], [2, 3])
    assert rate_limit(requests2, window2, limit2) == ([0, 1, 2, 3], [4])
    assert rate_limit(requests3, window3, limit3) == ([0, 1, 2, 3], [])
