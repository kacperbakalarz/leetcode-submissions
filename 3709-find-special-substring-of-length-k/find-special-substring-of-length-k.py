class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        counter = 1
        if len(s) == 1:
            return True
        prev = None
        for i in range(len(s)-1):
            el = s[i]
            if s[i] == s[i+1]:
                counter += 1
            else:
                if counter == k:
                    if prev != el:
                        return True
                counter = 1
                prev = s[i]
        if counter == k:
            if prev != s[len(s)-1]:
                    return True
        return False
