Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
#positive indexing
#indexing for a sindle string
a="vijayawada"
a[0]
'v'
a[1]
'i'
>>> a[2]
'j'
>>> a[1]+a[2]+a[3]+a[4]
'ijay'
>>> #indexong for a sentence
>>> a="i am a python trainee in codegnan"
>>> #here each space is equal to one character
>>> a[1]
' '
>>> a[3]
'm'
>>> a[8]
'y'
>>> a[7]
'p'
>>> x="vijayawada is a royal city"
>>> x[3]
'a'
>>> x[1]
'i'
>>> x[2]
'j'
>>> x[16]+x[17]+x[18]+x[19]+x[20]
'royal'
>>> x[22]+x[23]+x[24]+x[25]
'city'
>>> x[0]+x[1]+x[2]+x[3]+x[4]+x[5]+x[6]+x[7]+x[8]+x[9]
'vijayawada'
>>> y="vizag is a city of destiny"
>>> [0y]+y[1]+y[2]+y[3]+y[4]
SyntaxError: invalid decimal literal
>>> y[0]+y[1]+y[2]+y[3]+y[4]
'vizag'
>>> y[11]+y[12]+y[13]+y[14]
'city'
>>> y[19]+y[20]+y[21]+y[22]+y[23]+y[24]+y[25]
'destiny'
>>> #negative indexing
>>> a="codegnan it solutions"
>>> a[-1]+a[-2]+a[-3]+a[-1]+a[-5]+a[-6]+a[-7]+a[-8]+a[-9]
'snostulos'
>>> a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]+a[-8]+a[-9]
'snoitulos'
a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'solutions'
a[-21]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'cdegnan'
a[-21]+a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]
'codegnan'
a[-12]+a[-11]
'it'
b="I Love Python"
b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'Python'
b[-11]+b[-10]+b[-9]+b[-8]
'Love'
