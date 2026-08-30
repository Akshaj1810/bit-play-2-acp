# Odd hunt
a,b=7,7

# Part1. XOR identity and equality
print("a^a:",a^a)
print("a^0:",a^0)
print("a^b:",a^b)
print()

# Part2. XOR cancelation
num=[3,3,5,5,9]
res=0
for i in num: res^=i
print("value of RES:",res)
print()

# Part3. 1 odd occuring number
num=[4,1,4,8,8]
res=0
for i in num: res^=i
print("value of the odd occuring number is:",res)
print()

# Part4. XOR of 2 odd occuring numbers
num=[3,3,9,5,5,7]
res=0
for i in num: res^=i
print("the value of two odd occuring numbers is:",res,"\nbinary value:",bin(res))
print()

# Part5. split by rightmost set bit
setbit=res & -res
x,y=0,0
for n in num:
    if n & setbit: x^=n
    else: y^=n
print("the two groupds of odd occuring nuumber are:",x,"and",y)