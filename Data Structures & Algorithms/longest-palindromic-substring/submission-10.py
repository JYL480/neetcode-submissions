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

27/12
- THis question we have to check from insize
- i will 2 while loops
1. Would be to check if palndin fro odd ybnmbver 
2. Would be to checl for even


"""



class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Another classic question this one......
        # can be a dp, but this one we can 2 while loops from teh insde to check i thin 
        res = 0 

        resstr = ""

        for i in range(len(s)):

            l = i 
            r = i 
            
            while l >= 0 and r <len(s) and s[l] == s[r]: # Then tjhis is a palandirom 
                if (r - l + 1) > res: # its larger than we updatea
                    res = r - l + 1
                    resstr = s[l:r + 1] # i think 

                l -= 1
                r += 1

            l = i
            r = i + 1

            while l >= 0 and r <len(s) and s[l] == s[r]: # Then tjhis is a palandirom 
                if (r - l + 1) > res: # its larger than we updatea
                    res = r - l + 1
                    resstr = s[l:r + 1] # i think 
                l -= 1
                r += 1

        return resstr

    












