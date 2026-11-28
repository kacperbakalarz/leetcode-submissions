class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        i = 0 
        j = len(nums1) - 1
        while(j > m-1):
            nums1.pop(j)
            j -= 1
            print j
            print nums1
        i = 0
        for i in range (n):
            nums1.append(nums2[i])
        nums1.sort()
       