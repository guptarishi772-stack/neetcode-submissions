class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        #lets write the solution:-
        #we have to bring elements of nums2 from starting and remove m+nth-1 term and m+nth-2 element from nums1.
        #then we have to sort the new nums1 dict. 

        nums3 = []
        for num in nums2:
            nums3.append(num)

        for num in nums1[:m]:
            nums3.append(num)

        nums1[:] = sorted(nums3)    
        
        