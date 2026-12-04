from heapq import heapify, heappop, heappush

def merge_cost(sizes):
    heap = list(sizes)
    heapify(heap)
    cost = 0
    while len(heap) > 1:
        merged = heappop(heap) + heappop(heap)
        cost += merged
        heappush(heap, merged)
    return cost

print(merge_cost([1, 2, 10, 20]))
assert merge_cost([1, 2, 10, 20]) == 49
assert merge_cost([]) == merge_cost([7]) == 0
