class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        h = len(nums) -1
        while l <= h:
            middle = (l+h)//2
            print(middle)
            if target == nums[middle]:
                return middle
            elif target < nums[middle]:
                h = middle -1
                print(h)
            else:
                l = middle + 1
                print(l)

        return -1        

        