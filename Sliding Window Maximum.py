#Implementing Sliding Window Maximum using Deque
from collections import deque

def sliding_window_maximum(nums, k):
    """
    Find the maximum value in every sliding window of size k.
    Uses deque to achieve O(n) time complexity.
    """
    if not nums or k == 0:
        return []

    dq = deque()   # will store indices of useful elements
    result = []

    for i in range(len(nums)):
        # 1. Remove indices that are out of this window (i - k + 1)
        while dq and dq[0] <= i - k:
            dq.popleft()

        # 2. Remove smaller elements (they can't be max if bigger one exists)
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()

        # 3. Add current index to deque
        dq.append(i)

        # 4. Add current max to result (from k-1 onward)
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
# Example usage
nums = [1,3,-1,-3,5,3,6,7]  
k = 3
print(sliding_window_maximum(nums, k))  # Output: [3,3,5,5,6,7]