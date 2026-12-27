class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i,j = 0, len(numbers)-1
        n = len(numbers)
        while (i<j):
            if target == (numbers[i] + numbers[j]):
                return [i+1, j+1]
            elif target > (numbers[i] + numbers[j]):
                if i +1 < n-1: i+=1
                continue
            else:
                if j-1 > 0: j -=1
                continue
        return []

