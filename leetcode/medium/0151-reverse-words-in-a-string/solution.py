class Solution:
    def reverseWords(self, s: str) -> str:
        strings=s.split()
        stack=[]
        rev=[]
        for word in strings:
            stack.append(word)
        while stack:
            popped=stack.pop()
            rev.append(popped)
        return " ".join(rev)
            
        