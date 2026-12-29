class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        for i in s:
            if i=='(':
                res.append(')')
            elif i=='[':
                res.append(']')
            elif i=='{':
                res.append('}')
            elif not res and i in {')', ']', '}'}:
                return False
            elif i==')' and res[-1]==')':
                res.pop()
            elif i==']' and res[-1]==']':
                res.pop()
            elif i=='}' and res[-1]=='}':
                res.pop()
            else:
                return False
        if not res:
            return True
        else:
            return False
