"""Create 2 String sets and find their difference(elements in first set but
   not in second set)"""

str1={"Jay","call","Jaycall"}
str2={"ram","sham","aam"}

str4=str1.difference(str2)
print(str4)
str5=str2.difference(str1)
print(str5)
