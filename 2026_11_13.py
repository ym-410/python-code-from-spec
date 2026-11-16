def rate_limit(
        requests: list[tuple[int, str]],
        window: int,
        limit: int
) -> tuple[list[int], list[int]]:
    
    indexed_requests = list(enumerate(requests))
    sorted_requests = sorted(indexed_requests, key=lambda x: x[1][0])

    allowed_requests = []
    rejected_requests = []

    for request in sorted_requests:
        index = request[0]
        time, user = request[1]
        count = 0
        win_start = time - window
        win_end = time
     
        for allowed_index in allowed_requests:

            if requests[allowed_index][1] == user and win_start < requests[allowed_index][0] <= win_end:
                count += 1

        if count < limit:
            allowed_requests.append(index)
        else:
            rejected_requests.append(index)

    allowed_requests.sort()
    rejected_requests.sort()

    return (allowed_requests, rejected_requests)
      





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


requests4 = [
    (10, "alice"),
    (10, "alice"),
    (10, "alice"),
    (10, "bob")
]

window4 = 10
limit4 = 2



def test_rate_limit():
    assert rate_limit(requests, window, limit) == ([0, 1, 4], [2, 3])
    assert rate_limit(requests2, window2, limit2) == ([0, 1, 2, 3], [4])
    assert rate_limit(requests3, window3, limit3) == ([0, 1, 2, 3], [])
    assert rate_limit(requests4, window4, limit4) == ([0, 1, 3], [2])
