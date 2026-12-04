class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
            curMax = -1

            for i in range(len(arr) -1 , -1, -1):
                if arr[i] > curMax:
                    temp = arr[i]
                    arr[i] = curMax
                    curMax = temp
                else:
                    arr[i] = curMax
                
            arr[len(arr) - 1] = -1
            return arr