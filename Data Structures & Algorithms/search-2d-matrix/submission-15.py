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

26/12
- OKay search in a 2D matrix....
- binary search twice 
- we will play around with the first and last item in each row to see if we are in teh correct row or not....

"""


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Okay what now 
        l = 0 
        r = len(matrix) - 1

        while l <=r :
            # Then we will play aorund///
            mid = ( l + r)//2
            row = matrix[mid]
            chosen = 0 
            if row[0] > target:
                r = mid - 1

            elif row[-1] < target:
                l = mid + 1

            # if not that if your row chosne 
            else:
                # This wil lbe uyour then break
                chosen = mid
                break

        chosen_row = matrix[chosen] # So its like this 
        print(chosen_row)

        # then we do oanother one here
        l = 0 
        r = len(matrix[0]) - 1

        while l<=r:
            mid = (l + r)//2
            
            if chosen_row[mid] > target:
                r = mid - 1
            
            elif chosen_row[mid] < target:
                l = mid + 1

            else:
                return True

        return False















                     
