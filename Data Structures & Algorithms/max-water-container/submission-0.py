class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''Let's solves the question:-
        We have to find the max amount of water this container can store
        here comes the challanging part-
        we have we simultaniously consider the longest distance between too indexes,
        such that after height difference between those 2 indexes, we get the maximum value of 
        multiplication of height of smallest between two indexes and the distance between two of these indexes. 
        imagine-
        can we solve it like this that-
        taking the difference between all the indexes like i2-i1, i2-0 and so on
        and then take height difference between two indexes and whose height difference is min we take its value as p
        and we compare q = p*width difference and the q which comes max is the final answer?
        '''
        
        max_area = 0

        l= 0
        r = len(heights)-1

        while l < r:
            width = r - l
            height = min(heights[l], heights[r])
            area = width * height

            max_area = max(max_area, area)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_area
