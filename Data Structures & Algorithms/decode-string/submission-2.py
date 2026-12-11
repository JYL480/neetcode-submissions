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
        # decode string, shee, this question i got this before in my leet code LOL
        # ANy ways we have to use a staack and 2 whil loop for this!!

        stack = []

        for char in s:
            if char != "]":
                # we will appendhere LOL
                stack.append(char)
            else:
                print(stack)
                # Then we will play ffrom here with 2 while loops

                substr = ""
                while stack and stack[-1] != "[": # We will pop out until it reaches the [ to store the sub string 
                    pop_char = stack.pop()
                    substr = pop_char + substr
                stack.pop() # this is for the [
                

                num = ""

                while stack and stack[-1].isdigit():
                    pop_num = stack.pop()
                    num = pop_num + num

                stack.append(int(num) * substr)


            
        return "".join(stack)




