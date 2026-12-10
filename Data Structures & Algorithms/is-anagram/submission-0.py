class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}

        for letter in "qwertyuiopasdfghjklzxcvbnm":
            letters[letter] = 0

        for letter in s:
            letters[letter] += 1
        
        for letter in t:
            letters[letter] -= 1

        for letter in letters:
            if letters[letter] != 0:
                return False

        return True