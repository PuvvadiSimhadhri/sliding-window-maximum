from collections import deque

def maxslidingwindow(nums: list[int], k: int) -> list[int]:
    # dq will store indices, and the values at these indices are strictly decreasing
    dq = deque()
    result = []
    
    for i in range(len(nums)):
        # Clean up: remove indices which are out of the current window
        if dq and dq[0] == i - k:
            dq.popleft()
        
        # Remove elements smaller than the current element from the back of the deque
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Once we have processed at least 'k' elements, we can start adding to results
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

# Example provided 
nums = [1, 3, -1, -3, 5, 6, 7]
k = 3
output = maxslidingwindow(nums, k)
print(f"input: nums={nums}, k={k}")
print(f"output: {output}")