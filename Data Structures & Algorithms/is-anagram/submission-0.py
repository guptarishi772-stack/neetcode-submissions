class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}
        for char in s:
            if char in count:
                count[char] = count[char]+1
            else:
                count[char] = 1

        calculate = {}
        for char in t:
            if char in calculate:
                calculate[char] = calculate[char]+1
            else:
                calculate[char] = 1


        if count == calculate:
            return True

        else:
            return False

          


                     

                                    

        