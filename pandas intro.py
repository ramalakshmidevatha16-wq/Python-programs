Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import pandas as pd
>>> s=pd.Series([10,20,30],index=['a','b','c'])
>>> print(s)
a    10
b    20
c    30
dtype: int64
>>> s=pd.Series([10,20,30])
>>> print(S)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    print(S)
NameError: name 'S' is not defined. Did you mean: 's'?
>>> s=pd.Series([10,20,30])
>>> print(s)
0    10
1    20
2    30
dtype: int64


