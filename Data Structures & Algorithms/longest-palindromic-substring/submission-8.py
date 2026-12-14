"""
class Solution:
    def longestPalindrome(self, s: str) -> str:

        # Basically check frmo the inside out,.....
        res = 0 
        resstr = ""
        


        for i in range(len(s)):

            # Then we will expand out yah 
            # check whehte rin bounds and that must equal to each toehr to make it work
            l,r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]: # when they are qeual to each other
                if ( r - l + 1) > res:
                    res = r - l + 1
                    resstr = s[l:r + 1] # slice nicely
                
                l -= 1
                r += 1


            l,r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]: # when they are qeual to each other
                if ( r - l + 1) > res:
                    res = r - l + 1
                    resstr = s[l:r + 1] # slice nicely
                
                l -= 1
                r += 1

        return resstr

"""



class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Another classic question this one......
        # can be a dp, but this one we can 2 while loops from teh insde to check i thin 

        res = 0 
        resstr = ""
        if len(s) == 1:
            return s
            

        # I guess this would be the odd case, where it will be the same num for this yah 

        for i, char in enumerate(s):
            l, r = i,i

            while l >= 0 and r < len(s)  and s[l] == s[r]: # that means if they equial then 
                    
                    if (r-l + 1) > res:
                        res = r -l + 1
                        resstr = s[l:r + 1]
                
                    l -=1
                    r += 1

                        

            l,r = i, i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]: # that means if they equial then 
                    
                    if (r-l + 1) > res:
                        res = r -l + 1
                        resstr = s[l:r + 1]
                    
            
                    l -=1
                    r += 1
                            
        return resstr

         












