class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        count = []
        for num in nums:
            if num not in count:
                count.append(num)
        nums[:] = count
        return len(nums)            

        