"""

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])

            
        # Okay now we have reached the closing! Then we will play
            else:
                substr = ""
                while stack and stack[-1] != "[": # opending 
                    pop_char = stack.pop()
                    substr =  pop_char+ substr 
                stack.pop() # To move out this thingy 

                num = ""
                while stack and stack[-1].isdigit():
                    num =  stack.pop() + num
                # Then we append backj 
                stack.append(int(num) * substr)
            print(stack)
        return ''.join(stack)

- We will use a stack adn do this until the inner brackets.....
- append until we reach closing!
- We have to while loops!! First to get all the char out, then put that in a substr
- We have another while loop, to extract all the number out!! Then multiple and append back to the stack

26/12
we will have 2 while loops, 
to extract the char
pop 
to extract the numbers
These is what we want 

- Then we multiply and add bacl to that stack

And we will have a stack

29/12
- What is this?
- I will keep appending until we reach the "]" then we will something about, 2 while loops 1 for the letters
- 1 for the numbers!
- Right this is a stack question
- We will deal with taht and append it back
"""

class Solution:
    def decodeString(self, s: str) -> str:

        stack = []
        for char in s:
            if char != "]":
                stack.append(char)
            else:
                
                # First extract the letters
                temp_char = ""
                while stack and stack[-1].isalpha():
                    pop_char = stack.pop()
                    temp_char = pop_char + temp_char

                stack.pop() # fot the [

                temp_num = ""
                while stack and stack[-1].isdigit():
                    pop_char = stack.pop()
                    temp_num = pop_char + temp_num

                # Then i will mulpty and append
                final = int(temp_num) * temp_char

                stack.append(final)


        return "".join(stack)












