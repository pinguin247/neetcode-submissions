class Solution:
    def firstUniqChar(self, s: str) -> int:
        # "neetcodeislove"

        #Brute force O(n^2)
        # for i in range(len(s)):
        #     repeat = False
        #     for j in range(i+1, len(s)):
        #         print(s[i])
        #         print(s[j])
        #         if s[i] == s[j]:
        #             repeat = True
        #             break
            
        #     if repeat != True:
        #         return i

        #Optimized solution: 1-pass O(n) use a frequency Hashmap to store while traversing

        hashMap = {}
        for char in s:
            hashMap[char] = hashMap.get(char, 0) + 1

        print(hashMap)
        
        for i in range(len(s)):
            if hashMap[s[i]] == 1:
                return i
            
        return -1