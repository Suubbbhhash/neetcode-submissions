class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False

        s1 = []

        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                s1.append(s[i])

            elif s[i] == ")" or s[i] == "}" or s[i] == "]":

                if not s1:
                    return False

                if s[i] == ")" and s1[-1] == "(":
                    s1.pop()
                elif s[i] == "}" and s1[-1] == "{":
                    s1.pop()
                elif s[i] == "]" and s1[-1] == "[":
                    s1.pop()
                else:
                    return False

        return len(s1) == 0
        