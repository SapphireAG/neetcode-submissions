class Solution:
    def isValid(self, s: str) -> bool:
        stack=deque()
        parenth={')':'(','}':'{',']':'['}
        stack.append('0')
        for c in s:
            if c in parenth.values():
                stack.append(c)
            elif c in parenth.keys() and parenth[c]==stack[-1]:
                stack.pop()
            else:
                return False
        if(stack[-1] == '0'):
            return True
        else:
            return False
