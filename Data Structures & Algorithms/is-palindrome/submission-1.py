class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        letters = []
        for word in s:
            if word.isalnum():
                letters.append(word)

        original = letters[:]
        letters.reverse()

        if original == letters:
            return True 
        else:
            return False           

        