class Solution(object):
    def wateringPlants(self, plants, capacity):
        """
        :type plants: List[int]
        :type capacity: int
        :rtype: int
        """
        curr = capacity
        ans = 0 
        for i in range(len(plants)):
            if plants[i] <= curr:
                curr = curr - plants[i]
                ans += 1
            else:
                ans += 2*i + 1
                curr = capacity-plants[i]
        
        return ans
