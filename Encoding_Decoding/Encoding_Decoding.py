import random
import string

def encoding(word):
    res = []
    for i in word:
        if(len(i) >=3 ):
            pref = "".join(random.choice(string.ascii_letters) for _ in range(0,3))
            suff = "".join(random.choice(string.ascii_letters) for _ in range(0,3))
            i = pref + i[1:] + i[0] + suff
            res.append(i)
        else:
            i = i[::-1]
            res.append(i)
    
    return " ".join(res)


def decoding(word):
    res = []
    for i in word:
        if(len(i) >= 3):
            i = i[3:-3]
            i = i[-1] + i[:-1]
            res.append(i)
        else:
            i = i[::-1]
            res.append(i)
    return " ".join(res)



isCoding = input("Do you want to Encode or Decode (1 for Encode, 0 for Decode)?")

CodeEncode = True if isCoding == "1" else False

message = input("Enter your message ").split(" ")

if CodeEncode == True:
    print("Encoded message is ", encoding(message))
else:
    print("Decoded  message is ", decoding(message))


