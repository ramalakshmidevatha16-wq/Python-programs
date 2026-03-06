Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import numpy as np
arr=np.arry([1,2,3,4])
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    arr=np.arry([1,2,3,4])
  File "C:\Users\DELL\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\numpy\__init__.py", line 808, in __getattr__
    raise AttributeError(f"module {__name__!r} has no attribute {attr!r}")
AttributeError: module 'numpy' has no attribute 'arry'. Did you mean: 'array'?
>>> AttributeError: module 'numpy' has no attribute 'arry'. Did you mean: 'array'?import numpy as np
SyntaxError: invalid syntax
>>> arr=np.array([1,2,3,4])
>>> print(arr)
[1 2 3 4]
>>> print(arr+5)
[6 7 8 9]
>>> print(arr*2)
[2 4 6 8]
>>> #array transposition
>>> arr2d=np.array([[1,2],[3,4]])
>>> print(arr2d.T)
[[1 3]
 [2 4]]
>>> #universal array functions
>>> arr=np.array([1,4,9])
>>> print(np.sqrt(arr))
[1. 2. 3.]
>>> print(np.exp(arr))
[2.71828183e+00 5.45981500e+01 8.10308393e+03]
>>> #array processing
>>> arr=np.array([1,2,3,4])
>>> print(np.sum(arr))
10
>>> print(np.mean(arr))
2.5
>>> print(np.max(arr))
4
>>> #arange
>>> arr=np.arange(1,6)
>>> print("ARRAY:",arr)
ARRAY: [1 2 3 4 5]
>>> print("ARRAYSQUARE:",arr**2)
ARRAYSQUARE: [ 1  4  9 16 25]
>>> print("SUM:",np.sum(arr))
SUM: 15
>>> print("ARRAY:",arr)
ARRAY: [1 2 3 4 5]
>>> #above are summary of before ones
