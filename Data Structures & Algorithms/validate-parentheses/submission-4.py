class Solution:
    def isValid(self, s: str) -> bool:
        res = ""
        for i in s:
            if i=='(':
                res += ')'
            elif i=='[':
                res += ']'
            elif i=='{':
                res += '}'
            elif res=='' and i in {')', ']', '}'}:
                return False
            elif i==')' and res[-1]==')':
                res = res[0:-1]
            elif i==']' and res[-1]==']':
                res = res[0:-1]
            elif i=='}' and res[-1]=='}':
                res = res[0:-1]
            else:
                return False
        if not res:
            return True
        else:
            return False
