class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # Base case
        if len(nums) <= 1:
            return nums

        # Divide the array
        mid = len(nums) // 2
        left = nums[:mid]
        right = nums[mid:]

        # Sort both halves recursively
        left = self.sortArray(left)
        right = self.sortArray(right)

        # Merge the sorted halves
        return self.merge(left, right)

    def merge(self, left, right):
        i = 0
        j = 0
        merged = []

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged