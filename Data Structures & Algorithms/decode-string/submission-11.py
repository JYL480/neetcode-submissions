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


"""

class Solution:
    def decodeString(self, s: str) -> str:
        # Urmm what

        stack = [] 
        for char in s:
            if char != "]": # Such that when we reached the thingy then we will double for loop
                stack.append(char)

            else:
                # Whichi is waht
                print(stack)
                total_char = ""
                while stack and stack[-1].isalpha():
                    pop_char = stack.pop()
                    total_char = pop_char + total_char

                stack.pop() # for the []

                total_num = ""
                while stack and stack[-1].isdigit():
                    pop_num = stack.pop()
                    total_num = pop_num + total_num

                stack.append(int(total_num)* total_char)

        return "".join(stack)            
























