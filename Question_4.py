# Question4 --> # "Hello World" → {'h':1,'e':1,'l':3,'o':2,'w':1,'r':1,'d':1}
string = "Hello World"
dic = {}
for i in string:
    if i in dic:
        dic[i] += 1
    else:
        dic[i] = 1
print(dic)
