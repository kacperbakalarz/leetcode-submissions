class Solution:
    def judgeCircle(self, moves: str) -> bool:
        hash_map = {"U":0,"D":0,"L":0,"R":0}
        for move in moves:
            hash_map[move] += 1
        return (hash_map["U"] == hash_map["D"] and hash_map["L"] == hash_map["R"])