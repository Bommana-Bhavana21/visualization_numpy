"Write a Python program to convert degrees to radians."
import math
# print(math.pi)   # 3.141592653589793

# degrees=eval(input("Enter degrees: "))
# radians=degrees * math.pi / 180
# print(f"radians: {radians}")   # radians: 1.1693705988362006

"--> Using built-in radians function"
# print(math.radians(67))   # 1.1693705988362009 , to get this cmnt above 

"--> Using lambda"
# radians=lambda deg:deg*math.pi/180
# print(radians(67))   # 1.1693705988362006

"--> Using with numpy(if working with arrays)"
import numpy as np    # numpy is installed through command prompt 
# degrees=np.array([45,67,180,23])
# radians=np.deg2rad(degrees)
# print(radians)    # [0.78539816 1.1693706  3.14159265 0.40142573]

lis=[45,67,180,23]
# res=[]
# for i in lis:
#     deg=i*math.pi/180
#     res.append(deg)
# print(res)     # [0.7853981633974483, 1.1693705988362006, 3.141592653589793, 0.40142572795869574]

# degrees=np.array(lis)
# radians=np.deg2rad(degrees)
# print(radians)   # [0.78539816 1.1693706  3.14159265 0.40142573]

# tup=45,23
# print(type(tup))   # <class 'tuple'>

# deg=np.array(tup)
# rad=np.deg2rad(deg)
# print(rad)      # [0.78539816 0.40142573]

"Write a Python program to convert radians to degrees."
# rad=eval(input("Enter radians: "))
# deg=rad*180/math.pi
# print(deg)   # 3838.817227376516

"--> Using built-in degrees function"
# print(math.degrees(67))   # 3838.817227376516

"--> Using lambda function"
# deg=lambda rad:rad*180/math.pi
# print(deg(67))   # 3838.817227376516
# print(deg(45/2))  # 1289.1550390443522

"--> Using numpy"
# rad=np.array(lis)
# deg=np.rad2deg(rad)
# print(deg)   # [ 2578.31007809  3838.81722738 10313.24031235  1317.8029288 ]


# rad=np.array([np.pi/4,np.pi/2,np.pi])  
# deg=np.rad2deg(rad)
# print(deg)       # [ 45.  90. 180.]

"Write a Python program to calculate the area of a trapezoid."
# a=eval(input("Enter a: "))
# b=eval(input("Enter b: "))
# h=eval(input("Enter h: "))
# area=(a+b)*h/2
# print(area)   # 342.0

"--> Using lambda"
# area=lambda a,b,h:(a+b)*h/2
# print(area(5,4,76))  # 342.0

"-->Using objects"
# class trapezoid:
#     def __init__(self,a,b,h):
#         self.a=a
#         self.b=b
#         self.h=h
#     def area(self):
#         return (self.a+self.b)*self.h/2
# obj=trapezoid(2,3,56)
# print(obj.area())    # 140.0

"--> Using numpy (vectorized for multiple trapezoids)"
# If you have arrays of bases and heights
# a=np.array([2,6])
# b=np.array([5,9])
# h=np.array([6,3])
# areas=(a+b)*h/2
# print(areas)      # [21.  22.5]

"--> User Input with Error Checking"
# try:
#     a=eval(input("Enter a: "))
#     b=eval(input("Enter b: "))
#     h=eval(input("Enter h: "))
#     if a<=0 or b<=0 or h<=0:
#         raise ValueError("All should be positives")
#     area=(a+b)*h/2
#     print(area)
# except ValueError as e:
#     print(f"Invalid Input: {e}")   # if any value or all be "0" then o/p: Invalid Input: All should be positives

"Write a Python program to calculate the surface volume and area of a cylinder."
# r=eval(input("Enter radius: "))
# h=eval(input("Enter height: "))
# surf_area=2*math.pi*r*(r+h)
# volume=math.pi*r*r*h
# print(surf_area)    # 276.46015351590177
# print(volume)      # 351.85837720205683

"-->Using functions"
# def cylinder(r,h):
#     surf_area=2*math.pi*r*(r+h)
#     volume=math.pi*r**2*h
#     return volume,surf_area
#     # return surf_area  # can't write 2 return stat.'s
# c=cylinder(4,7)
# print(c)   # (351.85837720205683, 276.46015351590177)   # volume, cylinder as order we return 

# print(f"surface_area: {surf_area},volume: {volume}")  # surface_area: 276.46015351590177,volume: 351.85837720205683

"--> Using lambda"
# surf_area=lambda r,h:2*math.pi*r*(r+h)
# volume=lambda r,h:math.pi*r**2*h

# print(f"volume: {volume(4,7)}")   # volume: 351.85837720205683
# print(f"surface_area: {surf_area(4,7)}")   # surface_area: 276.46015351590177

"--> Using class(OOP)"
# class cylinder:
#     def __init__(self,r,h):
#         self.r=r
#         self.h=h
#     def surf_area(self):
#         return 2*math.pi*self.r*(self.r+self.h)
#     def volume(self):
#         return math.pi*self.r*self.r*self.h
# c=cylinder(4,7)
# print(c.surf_area())   # 276.46015351590177
# print(c.volume())       # 351.85837720205683

"--> Using numpy (for multiple cylinders at once)"
# r=np.array([3,4])
# h=np.array([6,7])

# surf_areas=2*np.pi*r*(r+h)  # (or) math.pi
# volumes=np.pi*r*r*h

# print(surf_areas, volumes)  # [169.64600329 276.46015352] [169.64600329 351.8583772 ]

"--> With Error checking"
# try:
#     r=eval(input("Enter radius: "))
#     h=eval(input("Enter height: "))
#     if r<=0 or h<=0:
#         raise ValueError("Should be positive")
#     surf_area=2*math.pi*r*(r+h)
#     volume=math.pi*r*r*h
#     print(surf_area, volume)  # 276.46015351590177 351.85837720205683
# except ValueError as e:
#     print("Error:",e)

"--> Using sympy(symbolic math, if installed)"
from sympy import symbols,pi
r,h=symbols('r h')
surf_area=2*pi*r*(r+h)
volume=pi*r*r*h        # if we didn't write "val" line then o/p: 2*pi*r*(h + r) pi*h*r**2
# val={r:4,h:7}  # same ans if we put {'r':3,'h':7}
# print(surf_area.subs(val),volume.subs(val))   # 88*pi 112*pi

# --> to get pi value instead of pi
# print(float(surf_area.subs(val)), float(volume.subs(val)))  # 276.4601535159018 351.85837720205683

"(or)"

# r,h=symbols('4 7')  # actually creating symbols "4" and "7" not numbers so, expressions are showed
# surf_area=2*pi*r*(r+h)
# volume=pi*r*r*h
# print((surf_area),(volume))  # 2*pi*4*(4 + 7) pi*4**2*7
# print(float(surf_area), float(volume)) # TypeError: Cannot convert expression to float

"Write a Python program to calculate the arc length of an angle."
# r=eval(input("Enter radius: "))  # 4.5
# theta=eval(input('Enter theta in radians: '))  # 67
# arc_length=theta*r
# print(arc_length)  # 301.5

"--> By converting degrees to radians"
# r=eval(input("Enter radius: "))  # 4.5
# theta_deg=eval(input("Enter degrees: "))  # 67
# theta_rad=theta_deg*math.pi/180

"--> using math.radians()"
# theta_rad = math.radians(theta_deg)
# arc_length=r*theta_rad
# print(arc_length)  # 5.262167694762903

"--> using numpy"
# theta_rad=np.deg2rad(theta_deg)
# arc_length=r*theta_rad
# print(arc_length)   # 5.262167694762904

"Write a Python program to find the smallest multiple of the first n numbers. Also, display the factors."
# n=int(input("Enter n: "))



"Write a Python program to calculate the difference between the squared sum of the first n natural numbers and the sum of squared first n natural numbers.(default value of number=2)."


