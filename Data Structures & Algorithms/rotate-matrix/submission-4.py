"""

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l = 0
        r = len(matrix) - 1

        while l < r:
            for i in range(r - l): # We haev to rotatte at most r - l times ig, after we over then we will move about 

                top, bottom = l, r
                # We are doing tis in reverse
                top_left = matrix[top][l + i]

                matrix[top][l + i] = matrix[bottom - i][l] 

                # Bottom leeft = bpttpm right

                matrix[bottom - i][l] = matrix[bottom][r - i] 

                # bottom right = top right

                matrix[bottom][r - i] = matrix[top + i][r]

                # top right = saved
                matrix[top + i][r] = top_left

            l += 1
            r -= 1

        


27/12
- can do a l r pointer with a for loop to move aorund....
- Then we have to update the l and r 
- And some i inside
in place 


31/12
- I will complete the last question TMR LOL for the CW2
- But what is this wquestion? Rotate image? How do we do that, ?
- This is because some loop 2 pointer loop where we have to rotate in the anticlockwise direcotn 
- We have to update the inside poisitons well hence we will have an inner for loop


"""


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix) -1

        # I think its liket hat when we will do some 2 pointers and move and move
        n = len(matrix)

        while l < r:
            for i in range(r - l):

                top, bottom = l, r # Shoulbe like this

                # Store the top left
                top_left = matrix[top][l + i]

                matrix[top][top + i] = matrix[bottom - i][l]

                matrix[bottom - i][l] =  matrix[bottom][r - i]

                matrix[bottom][r - i] = matrix[top + i][r]

                matrix[top + i][r] = top_left

            l += 1
            r -=1
            







