class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix)-1
        

        while left <= right:
            middle = (right+left) // 2

            first = matrix[middle][0]   # First integer
            last = matrix[middle][-1]  # Last integer

            if target < first: #disregard all lists underneath (we lookin at the rows above now)
                right = middle - 1
            elif target > last: #disregard all lists above (looking at rows below)
                left = middle + 1
            else: #row found
                row = matrix[middle]
                coLeft = 0
                coRight = len(matrix[middle]) - 1

                while coLeft <= coRight:
                    coMiddle = (coLeft + coRight)//2

                    if target == row[coMiddle]:
                        return True
                    elif target > row[coMiddle]:
                        coLeft = coMiddle + 1
                    elif target < row[coMiddle]:
                        coRight = coMiddle - 1
                return False
        return False

#1st solve
 #matrix = [[1,2,4,8],[10,11,12,13],[14,20,30,40]], target = 10
        #how to treat every list as one ? the elements are sorted in increasing order anyway
        #adding everything into one list and running bsearch on it seems excessive. 
        #maybe, we can skip lists entirely ? maybe we can use the first integer of each list as pointers first 
        #for example, 1248 and then 10111213, lets check if the number is greater than one and less than 10. if so, it shoujld be in the first list. then we know we onlyt have to check one specific list instead of all 3, that would be awaste of resources.
        #and then for another example, say target is 15 
        #its greater than 10, and also greater than 14. so it should be someplace in the lastmost list.
        #what if a target is greater than 10 and less than 14 ? it will be in the currently examined list.

        #so if i were to very roughly describe how the logic were to work, 
        #left pointer will examine the first element of a list, and the right pointer will examine the first element of the next list. 
        #if the target is > left pointer but < right pointer, look at the current list.
        #if > left pointer and > right pointer, we may have to look at the following lists. disregard the current one, and start looking for the first element in a list thats  > than the target.