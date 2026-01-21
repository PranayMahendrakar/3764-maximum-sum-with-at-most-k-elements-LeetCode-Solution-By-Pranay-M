class Solution:
    def maxSum(self, grid: List[List[int]], limits: List[int], k: int) -> int:
        # For each row, get the top limits[i] elements
        candidates = []
        for i, row in enumerate(grid):
            # Sort row in descending order and take top limits[i] elements
            sorted_row = sorted(row, reverse=True)
            candidates.extend(sorted_row[:limits[i]])
        
        # Sort all candidates in descending order and take top k
        candidates.sort(reverse=True)
        return sum(candidates[:k])