class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = {}
        n = len(nums)
        for num in nums:
            if num in count:
                count[num] = count[num] + 1
            else:
                count[num] = 1 

        calculate = []
        for num in count:
            if count[num] > n/3:
               calculate.append(num)
        return calculate        
                