class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        Merged = []
        for i in range(min(len(word1), len(word2))):
            Merged.append(word1[i])
            Merged.append(word2[i])

        Merged.extend(word2[len(word1):])
        Merged.extend(word1[len(word2):])
        

        return "".join(Merged)

        


        