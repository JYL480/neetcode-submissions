"""
0. This question keeps pissing  me off bruv ,Try again 
- First instinct, you knomw this is a general stack question, where if there still things inside aftet the single pass ,then you will return false etc...

class Solution:
    def isValid(self, s: str) -> bool:
        ch = { ")" : "(", "]" : "[", "}" : "{" }
        stack = []

        for char in s:
            
            # Rmb when dealing we input stringn ts, we will prcess and then add

            if stack and char in ch:
                top = stack[-1]
                if stack and top == ch[char]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(char)

        return not stack

- This is a 


class Solution:
    def isValid(self, s: str) -> bool:
        # okay stack question 
        stack = []

        pairs = {
                ")":"(",
                "]":"[",
                "}":"{"
                    } # so we have this we can check 

        for char in s:

            
            if char not in pairs:
                stack.append(char)
                continue
            
            if not stack or stack[-1] != pairs[char]:
                return False

            stack.pop()
    
        return not stack

# Tehre is no fkin while loop LOL, throwing me off....

26/12
- What is this?
- this will be a stack
- And you wll have map for this
- Mauye have a check seen for this?


"""


class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        mapping = {"]":"[",")":"(","}":"{" }
        # You will ahve thi mapping 

        # No while loop
        

        for char in s:
            
            if char not in mapping:        
                stack.append(char)
                continue
            
            # Then we got to pya with the stack
            if not stack or stack[-1] != mapping[char]: # meanign that we dont match 
                return False

            stack.pop()
        print(stack)
        return not len(stack) 











        