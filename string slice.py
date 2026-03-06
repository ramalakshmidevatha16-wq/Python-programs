s="     learning python is easy!!!    "
print(s[1:7:1])
print(s[:7])
print(s[::-1])
print(s[7:])
print(s[2:10:2])
print(s[10:2:-2])
print(s[1:10:-2])
print(dir(str))
print(len(s))
print(s.strip()) #removes spaces at start and end of the  string
print(s.find("python")) #returns the index of first occurence of that letter
print(s.find("n")) #find gives first occurence
print(s.rfind("n"))#rfind gives last occurence
print(s.index("python"))
#print(s.index("z")) #if not there the value then it give error in index
print(s.find("z")) #prints -1
d="16-12-2006"
l=d.split('-')
for x in l :
    print(x)
t=('Sunny','Bunny','Munny') #the symbol we gave here comes in output
s='-'.join(t)
print(s)
print(s.upper())
print(s.swapcase())
