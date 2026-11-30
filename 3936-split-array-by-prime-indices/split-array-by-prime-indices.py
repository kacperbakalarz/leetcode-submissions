class Solution:
    import math
    def splitArray(self, nums: List[int]) -> int:
        def isPrime(n):
            tab = []
            if n < 2:
                return set()
            for i in range(n+1):
                tab.append(0) # uzupełniam listę zerami 
            tab[0] = tab[1] = 1 # liczby 0 i 1 nie są pierwsze
            i = 2 # liczba 2 jest pierwszą liczbą pierwszą
            while i*i <= n: # (**)
                if tab[i] == 0: # jeżli liczba i jest pierwsza
                    for j in range(i*i, n+1, i): # (*)
                        tab[j] = 1 # wykreślamy wielokrotności liczby i
                i += 1 
            sets = set()
            for i in range(n+1):
                if tab[i] == 0:
                    sets.add(i)

            return sets

        sets = isPrime(len(nums))
    
        A = 0
        B = 0
        #sets = set()
        
        for i in range(len(nums)):
            if i in sets:
                A += nums[i]
            else:
                B += nums[i]
        return abs(A-B)
