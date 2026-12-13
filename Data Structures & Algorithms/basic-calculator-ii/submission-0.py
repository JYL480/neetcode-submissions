class Solution:
    def calculate(self, s: str) -> int:
        stack = []

        # I do i reverse this
        stack = []

        num = 0 
        # Hve to remove the empty space
        s = s.replace(" ", "")
        op = "+" # So that first num will be appended first......
        
        # Then we will play from there!!
        for i, char in enumerate(s):
            # so we will to convert the char into number, until its we reach to thje non difit
            if char.isdigit():
                num = num * 10 + int(char)
            
            # WHen we are in teh lst digit m then we will calcluate as well 
            if not char.isdigit() or i == len(s) - 1: # Will be if here to allow for the last number!!
                if op == "+":
                    stack.append(num)
                elif op == "-":
                    stack.append(-num)

                elif op == "*":
                    pop_num = stack.pop()
                    stack.append(pop_num * num)
                elif op == "/":
                    pop_num = stack.pop()
                    stack.append(int(pop_num / num))

                # This is store the thingy, so that we can move on the operation after?
                op = char
                num = 0
        return sum(stack)
        
