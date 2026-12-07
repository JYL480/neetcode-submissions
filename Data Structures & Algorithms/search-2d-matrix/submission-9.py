"""
0. What gives it away?
- That this is in ascending order
- And that it is log(m*n) meaning you have logM + logn, what is the complexity 
- Likely will be binary search twice!!!!


4. You have to do binary search twice, do it properly with special segmnetation in 
rows cols then top and down typeshit yeah


        
        top, down = 0, len(matrix)-1
        print(len(matrix))
        chosen = 0 

        while top <= down:
            mid = (down + top) //2


            if matrix[mid][-1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                down = mid - 1

            else: 
                chosen = mid 
                # Why it wont stop? Because 
                break # Lol becasue in the other things you have a return statement LOL, so just hav eto note 
                
        print(chosen)

        l , r = 0, len(matrix[0]) - 1

        while l <= r:
            mid = ( l + r ) //2

            if matrix[chosen][mid] < target:
                l = mid + 1
            elif matrix[chosen][mid] > target:
                r = mid - 1
            else:
                return True
        return False

"""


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
            


                     
