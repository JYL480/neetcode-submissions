"""
- We will use a stack adn do this until the inner brackets.....
- append until we reach closing!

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








