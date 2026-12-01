class Solution:
    def executeInstructions(self, n: int, startPos: list[int], s: str) -> list[int]:
        ans_tab = []
        for i in range(len(s)):
            row = startPos[0]
            col = startPos[1]
            ans = 0
            tab = s[i:]
            for j in range(len(tab)):
                new_row = row
                new_col = col
                if tab[j] == "R":
                    new_col += 1
                elif tab[j] == "L":
                    new_col -= 1
                elif tab[j] == "D":
                    new_row += 1
                else:
                    new_row -= 1
                    
                if 0 <= new_row and new_row <= n-1 and 0 <= new_col and new_col <= n-1:
                    row = new_row
                    col = new_col 
                    ans += 1
                else:
                    break 
            ans_tab.append(ans)
        return ans_tab