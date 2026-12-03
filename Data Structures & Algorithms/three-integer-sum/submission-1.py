class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [nums[i], nums[j], nums[k]]
        # nums[i] + nums[j] + nums[k] == 0
        # i, j, k all distinct
        # output NO duplicate triplets, triplets can be in any order
        
        # nums = [-1,0,1,2,-1,-4]
        # [[-1,-1,2],[-1,0,1]]
        # nums[i] = - (nums[j] + nums[k])  -1 = -(-1 + 2)
        result = set()

        sortedNums = sorted(nums)
        
        length = len(nums)
        hashSet = set()
        for i in range(length):
            if sortedNums[i] in hashSet:
                continue
            hashSet.add(sortedNums[i])
            target = -sortedNums[i] #1
            hashMap = {}
            for j in range(i+1,length):
                complement = target - sortedNums[j] 
                if complement in hashMap:
                    result.add((sortedNums[i], complement, sortedNums[j]))
                hashMap[sortedNums[j]] = j

        return [list(triplet) for triplet in result]

 



