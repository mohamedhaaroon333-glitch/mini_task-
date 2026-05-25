paragraph=input("Enter A Paragraph:")
word=paragraph.lower().split()
unique_words=set(word)
print(f"\n Unique Word is {unique_words} ")
ferquency={}
for words in word:
    if words in ferquency:
        ferquency[words]+=1
    else:
        ferquency[words]=1
print("\n word frequency")
for key,value in ferquency.items():
    print(key,":",value)
print("\n Top 3 Words Used ")
sorted_list=sorted(ferquency.items(),key=lambda x:x[1],reverse=True)
for word,count in sorted_list[:3]:
    print(word,";",count)
