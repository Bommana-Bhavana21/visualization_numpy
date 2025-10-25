"---Operators---"
"--->It is a symbol which is used to manipulate/change data."

"--->Arithmetic Operators:"
            #used to perform mathematical operations(+,-,*,/,//,%,**)
"---Addition---"
# print(2+3) #5
# print(2.3+4.5) #6.8  --> int() # 6 
# print("Bha"+"vana") #Bhavana   
"---Multiplication---"
# print(3*5) #15
# print(7.6*4.3) #32.68
# print("Bhavana"*3) #BhavanaBhavanaBhavana
"---Division---"
#print(10/2) #5.0
#print(23.9/34.0) #0.7029
"---Floor Division---"
# print(10//2) #5
# print(23.9//34.0) #0.0
"---Modulus---"
#print(2%3) #2
"---Exponent---"
#print(4**3) #64=4*4*4

# print(9+5) --->14
# print(5+7+3) --->15
# print(9-5-2) --->2
# print(5*2*1) --->10
# print(199/37) --->2.3783
# print(257//36) --->7
# print(312%6) --->0
# print(12**5) --->248832

"---Comparision/Relational Operators---"
                #used to compare two values and returns a boolean value
"-->Equalsto(==) :" 
# print(3==3.0)   #True
"-->NotEqualsto(!=) :"
# print(2!=2)    #False
"-->Greaterthan(>) :"
# print(7>5)     #True
# print(7>7.0)  #False
"-->Lessthan(<) :"
# print(5<3)   #False
"-->Greaterthan or equalto(>=) :"
# print(9>=23) #False
"-->Lt or equalsto(<=):"
#print(6<=8) #True

# print(9=='9') #False
# print(57>76) #False
# print(99<176) #True
# print(25<=25) #True
# print(194>=215) #False

"---Logical Operators---"
            #used to 
"--->AND :"
        
#         A       B      RESULT
#        ----    ----   -------- 
#         True   True    True
#         True   False   False
#         False  True    False
#         False  False   False   

# a=10
# b=5
# print(a>5 and b==5)     #True
# print(a!=5 and b>10)    #False 
# print(a>=10 and b<5)    #False
# print(a<4 and b!=10)    #False
# print(a!=10 and b!=5)   #False

# a=int(input("Enter a number:")) #2
# b=int(input("Enter another number:")) #2
# print(a==b and b<5) #True
# print(a!=10 and b==15) #False
# print(a>5 and b!=a) #False
# print(a>25 and b<21) #False
"-->OR :"
        #Returns True when any one condition is True or else returns False.
        
    #     A      B      RESULT
    #    ----   ----   ---------
    #    True   True    True
    #    True   False   True
    #    False  True    True
    #    False  False   False

# a=10
# b=5
# print(a>5 or b==5)     #True
# print(a!=5 or b>10)    #True
# print(a>=10 or b<5)    #True
# print(a<4 or b!=10)    #True
# print(a!=10 or b!=5)   #False

# print(5>5 or 10!=10.0)  #False
# print(5>5 or 10!=10.1)  #True
# print(12>=11 or 15<16)  #True
# print(24>=20 or 12.0<11.99) #True

"-->NOT :"
      #Returns opposite result

    #     A        RESULT
    #   ----       -------
    #   True        False
    #   False       True

#print(not True)  #False

x=10
y=5
#print(not(x>y))  #False
#print(not(x<y))  #True

"---Assignment Operators---"
            #used to assign values to the variables, also make assigning values to the variables much simpler.
"-->(=) assign"
a=10
#a=a+10 #(or) a+=10
#print(a) #20 a=10+10
"-->(+=) add and assign"
#a+=10    
#print(a) #30 a=20+10 -->takes a=20 from line 123, as i didn't put it in comments.
"-->(-=) sub and assign"
#a-=10
#print(a) #0
"-->(*=) mul and assign"
#a*=10
#print(a) #100
"-->(/=) div and assign"
#a/=3
#print(a) #3.3333
"-->(//=) floor div and assign"
#a//=5
#print(a) #2
"-->(%=) modulus and assign"
#a%=6
#print(a) #4
"-->(**=) exponent and assign"
#a**=7
#print(a) #16384

a=125
"-->increment a by 25: "
#a+=25
#print(a)    #150
"-->subtract a by 123: "
# a-=123
# print(a)   #2
"-->multiply a by 2: "
# a*=2
# print(a) #250

"---Bitwise Operators---"
            #it operates bit by bit on the data.
            #Bit stands for binary digit,it represents smallest value of the data i.e. either "0" or "1".
#        8 4 2 1
#       ---------
# 0 -->  0 0 0 0
# 1-->   0 0 0 1
# 2-->   0 0 1 0
# 3-->   0 0 1 1
# 4-->   0 1 0 0
# 5-->   0 1 0 1
# 6-->   0 1 1 0
# 7-->   0 1 1 1
# 8-->   1 0 0 0
# 9-->   1 0 0 1
# 10-->  1 0 1 0

        #   &  --->  Bitwise AND
        #   |  --->  Bitwise OR
        #   ^  --->  Bitwise XOR
        #   ~  --->  Bitwise NOT
        #   << --->  Left Shift
        #   >> --->  Right Shift

"-->Bitwise AND(&): "

        #     A      B      RESULT
        #    ---    ---     -------
        #     T(1)   T(1)     T(1)
        #     T(1)   F(0)     F(0)
        #     F(0)   T(1)     F(0)
        #     F(0)   F(0)     F(0)

a=5
b=3
# print(bin(5))         #0b101     --> 0 1 0 1
# print(bin(b))         #0b11      --> 0 0 1 1
#                                   ------------
#print(a&b)              #1         (&) 0  0  0 1   <--

#print(a&b,bin(a&b))      #1   0b1

"-->Bitwise OR(|): "

        #     A      B      RESULT
        #    ---    ---     -------
        #    T(1)   T(1)     T(1)
        #    T(1)   F(0)     T(1)
        #    F(0)   T(1)     T(1)
        #    F(0)   F(0)     F(0)

#                                     --> 0 1 0 1 
#                                     --> 0 0 1 1
#                                     ------------
#                                     (|) 0 1 1 1    <--
#print(a|b,bin(a|b))       #7    0b111

"-->BITWISE XOR(^): "

#          A      B      RESULT
#         ---    ---    -------
#          T      T        F
#          T      F        T
#          F      T        T
#          F      F        F

#                                 -->  0 1 0 1 
#                                 -->  0 0 1 1 
#                                     ---------
#                                 (^)  0 1 1 0    <--
#print(a^b,bin(a^b))    #6    0b110

"-->Bitwise NOT(~): "
#           A       RESULT
#          ---      ------
#           T(1)      F(0)
#           F(0)      T(1)

                        # -->        0 1 0 1  -->(negation) =   1010 =10
                           
                            #        1 0 1 0 
                             
                            # 1's=   0 1 0 1   <--
                            #       (+)    1
                            #           (1)=carry
                            #       ---------
                            #        0 1 1 0 <--    =6 -->(negation) = -6.

#print(~a)     #-6      

#2's complement = 1's complement + 1


"-->Left Shift(<<): "
                     #          8 4 2 1
                     #         ---------
                     # |0|0|0|0|0|1|0|1|   =5
                     #          8 4 2 1
                     #         ---------
                     # |0|0|0|0|1|0|1|0|   =10

#print(5<<1)      #10   5*2 power 1 -->5*2=10

                       #           8 4 2 1
                       #           -------
                       #  |0|0|0|0|0|1|0|1|
                       #           8 4 2 1
                       #           -------
                       #  |0|0|0|0|0|0|1|0|
print(5>>1)       #2    5/2 power 1 -->5//2=2

