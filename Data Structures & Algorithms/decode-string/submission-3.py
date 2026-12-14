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


"""

class Solution:
    def decodeString(self, s: str) -> str:
        # we have 2 while loops, one to extract the letters and another to extract the numbers

        stack = []

        for i, char in enumerate(s):
            if char != "]":
                stack.append(char)

            else:
                # Okay now we have the stack with tout sclosing 
                # We want to remove the letters
                total_str = ""
                while stack and stack[-1] != "[":
                    pop_str = stack.pop()
                    total_str = pop_str + total_str

                stack.pop() # for the "["

                num_str = ""
                while stack and stack[-1].isdigit():
                    pop_num = stack.pop()
                    num_str = pop_num + num_str

                # Then we append back 
                total = int(num_str) * total_str

                stack.append(total)

        return "".join(stack)





















