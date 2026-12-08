"""
0. What gives it away?
- That this is in ascending order
- And that it is log(m*n) meaning you have logM + logn, what is the complexity 
- Likely will be binary search twice!!!!


4. You have to do binary search twice, do it properly with special segmnetation in 
rows cols then top and down typeshit yeah



class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:


        top, down = 0, len(matrix) - 1
        chosen = 0
        while top <=  down:
            mid = (top + down) //2

            if matrix[mid][0] > target: # row to larg. move down 
                down = mid - 1
            elif matrix[mid][-1] < target: # row too small, mve up 
                top = mid + 1
            else:
                chosen = mid
                
                break

        
        # Now that we have a hcosne row, we do the search inside here
        l, r = 0, len(matrix[0]) - 1
        chosen_row = matrix[chosen]

        while l <= r:
            mid = (l + r)//2
            if chosen_row[mid] < target:
                # Too small,  move up 
                l = mid + 1
            elif chosen_row[mid] > target:
                # too big, move down
                r = mid - 1

            else:
                # That means it is in here 
                return True

        return False
            

- OKay when we are doign this 2D matrix thingy, and its sorted in each row, we got to compare with first and last item in the array!!! 
- This can help us pin point which row to look for 
- We are doing 2 binary searches yah 

"""


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Okay what now
        # We need to find the row to use 

        top = 0 
        down = len(matrix) - 1

        # We will find the row to use yah 
        chosen = 0 

        while top <= down:
            mid = (top + down) //2
            
            if target < matrix[mid][0]:
                down = mid - 1
            
            elif target > matrix[mid][-1]:
                top = mid + 1

            else:
                chosen = mid
                break

        print(chosen)
        chosen_row = matrix[chosen]

        l = 0 
        r = len(matrix[0]) - 1

        while l <= r:
            
            mid = (l + r)//2
            print(mid)
            if target < chosen_row[mid]:
                r = mid - 1

            elif target > chosen_row[mid]:
                
                l = mid + 1

            else:
                return True

        return False



                     
