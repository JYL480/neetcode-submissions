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



"""


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        ch = { ")" : "(", "]" : "[", "}" : "{" }
       

        for char in s:
            
            if char not in ch:
                stack.append(char)
                continue

            if stack and stack[-1] == ch[char]:
                stack.pop()
            
            else:
                return False


        return not len(stack)














        