#3
dic={}
sen=input("Enter the sentence")
word=sen.split()

for i in word:
    dic[i]=dic.get(i,0)+1
    print(dic)
