import heapq

def min_cost(cables):
    heapq.heapify(cables)
    cost = 0

    while len(cables) > 1:
        a = heapq.heappop(cables)
        b = heapq.heappop(cables)
        cost += a + b
        heapq.heappush(cables, a + b)

    return cost