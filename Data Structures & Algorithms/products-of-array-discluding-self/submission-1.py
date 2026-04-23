




class Solution:
    def _product(self, nums: List[int]):
        pro = 1
        count = 0
        for i in range(len(nums)):
            if nums[i] != 0: # without 0 product
                pro = pro*nums[i]
            else:
                count += 1
                continue
        return pro, count
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, count = self._product(nums)
        if count > 1 and count == len(nums):
            return nums
        
        for i in range(len(nums)):
            if nums[i] != 0:
                if count == 0:
                    nums[i] = int(product / nums[i])
                else:
                    nums[i]= 0
            else: # nums[i] == 0
                if count > 1:
                    nums[i] = 0
                else:
                    nums[i] = product

        return nums


        
