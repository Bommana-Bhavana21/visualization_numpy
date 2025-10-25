# "What is Numpy"
#     # --> Numpy is a library => collection of modules
#     # modules: python file containing variables, functions, classes, methods, etc.

# "Types of Modules: "
# # 1). Built-in Module --> comes with python by default
# # 2). User defined/custom Module
# # 3). third party Module

# "pip: "
#     # --> pip: pip installs packages (package manager for python)

# import numpy as np
# # print(numpy.__version__)
# s=np.array([1,2,3,4])
# print(s)

# # from scipy import stats
# # s=[1,2,3,1,1,1]
# # print(stats.mode(s))

# "--> list"
# print([1,2,3]*2)  # --> scalar calcu 
#   # --> o/p: [1, 2, 3, 1, 2, 3]

# "--> numpy array"
# print(np.array([1,2,3])*2)  # --> vector calcu
#     # --> o/p: [2,4,6]

# print(np.array([1,2,3])*2) # --> [1 2 3 1 2 3]



# import requests
# from bs4 import BeautifulSoup

# url="https://books.toscrape.com/"
# r=requests.get(url)
# # print(r.status_code)
# s=BeautifulSoup(r.text,"lxml")
# # print(s.div.p)
# tag=s.header
# print(tag.attrs)



import numpy as np

arr=np.array([])
# print(arr,type(arr)) 

# arr[0]=1
# print(arr)   # IndexError --> arr shape is (0,) length is 0, ur adding element to non existed index

"# --> numpy arrays are fixed length, can't directly add elements using assignment."
"--> use append()"
# arr=np.array([])
# arr=np.append(arr,1)
# print(arr)   # [1.] --> by default empty numpy arrays are dtype is float64

# --> specify if int want

# arr=np.array([],dtype=int)
# arr=np.append(arr,1)
# arr=np.append(arr,[1,5])     # [1,5]
# arr=np.append(arr,[1,5,5.6])  # [1. 5. 5.6]   --> if not cmnt above lines o/p will be [1. 1. 5. 1. 5. 5.6]
# print(arr)    # [1]

# arr=np.array([1,2,3,4])
# print(arr.shape)
# print(arr.ndim)
# print(arr,type(arr))

# lis=list([2,3,4])
# arr=np.array(lis)
# print(arr,type(arr))

# arr=np.array([[[[1,2,3],[8,6,7]]],[[[2,4,6],[6,7,8]]]])
# print(arr.shape)
# print(arr.ndim)

# arr=np.array([['A','B','C'],['D','E','F']])
# print(arr.shape)
# print(arr.ndim)

# print(arr[1][1])

# arr=np.array([[['A','B','C'],['D','E','F']],
#              [['G','H','I'],['J','K','L']]])
# # print(arr[0][1][1])

# word=arr[0][0][1]+arr[0][0][0]+arr[0][1][1]
# print(word)

arr=np.array([['A','B','C'],['D','E','F']])

# print(arr[0:2, 0:])

# print(arr[-1])
# print(arr[::-1])
# print(arr[:-1])
# print(arr[0,0])
# print(arr[::-1, 2::3])

arr=np.array([[['A','B','C'],['D','E','F']],
              [['G','H','I'],['J','K','L']]])

# print(arr[:1,:1,1:2])
# print(arr[::1,:1,1:2])
# print(arr[::-1, ::-1, 1::-1])

# arr=np.array([1,2,3,4])
# print(arr+2)
# print(arr-1)
# print(4*arr)
# print(10//arr)
# print(arr/3)
# print(arr%5)

# print(arr+arr)
# print(arr*arr)

# arr=np.array([3,4]*2)
# print(arr)

# print(np.pi)

# prices=np.array([300, 250, 150 ,299, 143, 149])
# # print(prices==250)  # [False  True False False False False]
# prices[prices>=299]="6"
# print(prices)

" --> Broadcasting: allows to perform arithmetic operations on different shapes of arrays, avoiding python loops, to make code more concise and efficient."
# arr1=np.array([1,2,3,4])
# arr2=np.array([2])
# print(arr1.shape, arr2.shape)
# print(arr1+arr2)
# print(arr1*arr2)

# arr1=np.array([[2,3,4]])
# arr2=np.array([[5],[6]])

# arr1=np.array([[2,3,4],[3,6,9]])
# arr2=np.array([[5],[6],[4]])
# print(arr1.shape, arr2.shape)
# print(arr1+arr2)

from scipy import stats 
# arr=np.array([3,8,5,7,3,8])
# print(np.sum(arr))

# arr=np.array([[1,6,3],[4,7,6]])
# print(np.sum(arr,axis=1))
# print(arr[1][1])

# print(np.sum(arr))
# print(np.average(arr))
# print(np.mean(arr))
# print(np.median(arr))
# print(stats.mode(arr))
# print(stats.mode(arr,keepdims=False).mode)
# print(np.std(arr))
# print(np.var(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.argmin(arr))
# print(np.argmax(arr))

"--> Filtering"
# --> to select specific elements in an arrayfor a given matching condition

arr=np.array([[10,56,78,34,98],[56,34,67,23,43]])
# adults=arr[arr>=18]
# print(adults)

# seniors=arr[arr>=65]
# print(seniors)

# ages=arr[arr<=20] & arr[arr>=65] # --> creates a filtered array for arr<=20 and another for arr>=65 as shape of them is not same so can't broadcast
# print(ages)  # --> but here got [10 2 2] --> this is bitwise & operation done here
        # --> [10] & [78,98,67]

# --> so write code as arr([arr > ] & [arr> ])

# ages=arr[(arr<=20) | (arr>=65)]
# print(ages)     # [10 78 98 67]  --> if we put & here gives []

"--> As Numpy is implemented in C logical and, or not used like in python"
"--> Use &,|"

# rng=np.random.default_rng(seed=6)
# print(rng.integers(low=1,high=45,size=(4,2)))

# # np.random.seed(2)
# num=np.random.uniform(low=2,high=6,size=(2,2))  # --> uniform distribution, gives chance to each value 
# print(num)   # decimal values

# rng=np.random.default_rng()    # --> can give seed also
# arr=np.array([1,2,3,4,5])
# rng.shuffle(arr)   # modifies original array
# print(arr)

# rng=np.random.default_rng()
# arr=np.array([1,2,3,4,5])
# a=rng.shuffle(arr)   
# print(a)   # None

# rng=np.random.default_rng()
# arr=np.array(['Apple','Banana','Orange','Grapes'])

# arr=np.array([1,2,3,4])
# rng.shuffle(arr)
# print(arr)

# arr=np.arange(10)
# arr1=rng.choice(arr,(4,4))  # got o/p no error
# print(arr1)

# rng=np.random.default_rng()
# arr=np.array(['🍎','🍅','🫒','🍓','🫑'])
# arr1=rng.choice(arr,(6,2))
# print(arr1)

"--> converting numpy array to python list"
# arr1=np.array([1,2,3,4])
# lis=list(map(int,arr1))
# print(lis,type(lis))

# arr=np.random.randint(low=10,high=20,size=(3,2))
# print(arr,type(arr))

" --> can specify diff low ang values for each column"
# arr=np.random.randint(low=[20,30],high=[35,45],size=(4,3))
# print(arr)

# arr=np.random.rand(4,2)
# print(arr,type(arr))

# arr=np.zeros(5)
# print("1d array of zeros\n",arr,type(arr))

# arr=np.zeros((3,4,2),dtype=int)  # --> if dtype=str then all this [''] came with same shape, if dtype=bool then False came in same shape, default dtype=float64
# print(arr)

# arr=np.ones(6)
# print(arr)

# arr=np.ones((1,2,4))
# print(arr,arr.shape, arr.ndim)

"--> placeholders for computations"
# arr=np.zeros((2,3), dtype=int)
# for i in range(2):
#     for j in range(3):
#         arr[i,j]=i+j
# print(arr)

# arr=np.ones((2,3,3),dtype=int)
# for i in range(2):
#     for j in range(3):
#         for k in range(3):
#             arr[i,j,k]=j+k  # --> can add i+j+k ans will come
# print(arr)

"--> In weights of ml neural networks"


"--> Multiplicative"
# arr=np.ones((2,2))
# for i in range(2):
#     for j in range(2):
#         arr[i,j]=2*j
# print(arr)

"--> Masking"
        # --> used to select elements in an array
# arr=np.array([10,3,6,89])
# mask=np.array([0,1,1,0])
# select=arr[mask==0]
# print(select)        # [10 89]


"--> Baseline/reference"
arr=np.array([2,3,4,5])
# data=np.zeros(arr.shape)  # mean is 0

# data=np.ones(arr.shape)
# res=arr-data.mean()   # mran is 1 
# print(res)

# arr=np.zeros((8,8),dtype=int)
# print(arr)

"--> Creating array like another array"

# arr=np.array([[1,2],[5,6]])
# zer_like=np.zeros_like(arr)
# print(zer_like)
# one_like=np.ones_like(arr)
# print(one_like)

"--> Combining zeros or ones with math"

# arr=np.ones((3,2))*4
# print(arr)

"--> arange()"
# arr=np.arange(2,10,2)
# print(arr)

# arr=np.arange(10,1,-2)
# print(arr)

"--> np.empty() --> create numpy array without entries faster than np.zeros and np.ones as no initialization, and can overwrite any values"
# arr=np.empty((3,2))
# print(arr)

# arr=np.empty((3,3),dtype=int)
# for i in range(3):
#     for j in range(3):
#         arr[i,j]=i+j
# print(arr)

# arr=np.empty((3,),dtype=bool)
# print(arr)

# arr=np.empty((3,4),dtype=int,order='F')
# print(arr)

# arr2=np.array([2,3,6,8])
# arr=np.empty_like(arr2,dtype=int)
# print(arr,type(arr))

"--> Identity"
                # --> create a array with main diagonal as 1 ans remaining elements as 0
# arr=np.identity(3)  # --> don't give (3,2) error
# print(arr)

# arr=np.eye(3,4)  # --> same values as identity, but can specify rows and columns too 
# print(arr)

"--> asarray"
        # --> unlike np.array, it doesn't copy input if it is already an array
        # --> converts any sequence-like objects into numpy ndarray

# arr=np.array([1,2,3,4])
# arr1=np.asarray(arr)
# print(arr1)   # [1 2 3 4]
# print(arr is arr1)  # True

# arr=np.array([1,2,3,4])
# arr1=np.array(arr)
# print(arr1)    # [1 2 3 4]
# print(arr is arr1)  # False 

"--> astype"
        # --> converts data type of numpy array to another type
        # --> creates a new array remains old unchanged
        # --> useful in ml processing, memory optimization and type conversions.

# arr=np.array([1,2,3,4])
# arr1=arr.astype(float)   # [1. 2. 3. 4.]
# print(arr1)
# arr2=arr.astype(str)
# print(arr2)           #  ['1' '2' '3' '4']
# print(type(arr),type(arr2))   # <class 'numpy.ndarray'> <class 'numpy.ndarray'>

# arr=np.array([True,False,True])
# print(arr.astype(int))  # [1 0 1]


"--> np.delete()"
        # --> removes elements with given index/indices by creating new array, doesn't modify old array
        # --> new_arr = np.delete(old_arr,[index/indices],axis)
        # --> axis=None --> flatten first then removes elements
        # --> axis=0 --> row-wise removes elemnts
        # --> axis=1 --> column-wise removes elements

# arr=np.array([1,2,5,7,8])
# arr1=np.delete(arr,3)
# print(arr1)   # [1 2 5 8]

arr=np.array([[1,2,3],[4,6,7]])
# arr1=np.delete(arr,1)  # axis=None by default so array flattened [1,2,3,4,6,7] then removes index 1 element = 2
# print(arr1)  # [1 3 4 6 7]
# arr1=np.delete(arr,1,axis=0)
# print(arr1)    # [[1 2 3]]

# arr2=np.delete(arr,1,axis=1)
# print(arr2)   # [[1 3]
              # [4 7]]

# arr3=np.delete(arr,[3,4])
# print(arr3)   #  [1 2 3 7]

# arr=np.array([[1,2,3,4]])
# print(arr.shape,arr.ndim)   # (1,4)  2 

"--> reshape()"
        # --> can change the shape of an array

# arr=np.array([1,2,3,4])
# new_arr=np.reshape(arr,newshape=(2,2))
# print(new_arr)

# arr=np.random.randint(low=10,size=(3,4))
# print(arr)
# arr1=np.reshape(arr,shape=(6,2))
# print(arr1)

# arr=np.random.randint(low=10,high=25,size=(3,2))
# print(arr)
# arr1=np.reshape(arr,shape=(2,-1))
# print(arr1)

# arr1=np.reshape(arr,shape=(-1,-1))
# print(arr1)   # ValueError

"--> Universal Functions"
        # --> universal functions or ufunc performs element-wise operations on ndarrays.
arr=np.arange(10)
print(arr)  #  [0 1 2 3 4 5 6 7 8 9]
# print(np.sqrt(arr))  # [0.         1.         1.41421356 1.73205081 2.         2.23606798  2.44948974 2.64575131 2.82842712 3.        ]

# print(np.exp(arr))

"--> abs() ans np.fabs()"
        # --> both returns positive numbers by changing -ve to +ve remains unchanged +ve
        # --> abs() ==> python built-in function
        # --> np.fabs() ==> NumPy function

# arr=np.array([5,-7,6,-8])
# print(np.abs(arr))  # [5 7 6 8] --> returns int

# arr=np.array([5,-7,6,-8.9])
# print(np.abs(arr))   #  [5.  7.  6.  8.9]

# arr=np.array([1,4,-6,5])
# print(np.fabs(arr))   # [1. 4. 6. 5.] --> returns float

" # --> abs() works on numbers,list,numpy arrays"
"--> but in list/tuple abs() is not for whole list, for element-wise, so use loop"

# tup=(1,2,3,-4)
# print(tup,type(tup))
# # print(abs(tup))    # TypeError

# res=[]
# for i in tup:
#     res.append(abs(i))
# print(res)   # [1, 2, 3, 4]

"# --> fabs() works only on Numpy arrays"
# arr=np.array([1,2,3,-4])
# print(np.fabs(arr))      # [1. 2. 3. 4.]

"--> abs() works on complex numbers"
# arr=complex(3,-4)
# # print(arr)
# print(arr.imag) # -4.0
# print(abs(arr.imag))  # 4.0
# print(abs(arr)) # 5.0

"--> fabs() won't work on complex numbers"
# print(np.fabs(arr))  # TypeError


# arr=[1,2,3-4]
# print(arr)   # [1,2,-1]

# print(np.fabs(arr))  # [1. 2. 1.]

# print(np.square(arr))  # [ 0  1  4  9 16 25 36 49 64 81]
# print(np.ceil(arr))
# print(np.floor(arr))


# arr=np.array([1,2,3,4])
# arr1=np.array([5,6,7,8])
# print(np.power(arr,2))
# print(np.mod(arr1,arr))


