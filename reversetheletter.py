def reverseOnlyLetters(s):
    letters = [c for c in s if c.isalpha()]
    return ''.join([letters.pop() if c.isalpha() else c for c in s])

print(reverseOnlyLetters("a-bC-dEf-ghIj")) 
