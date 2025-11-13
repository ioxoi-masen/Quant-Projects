import matplotlib.pyplot as plt
import numpy as np
from math import pi

def fsinh(x,n):
  an = 1.0
  hasil = an
  for i in range (1,n+1):
    an *= x**2/((2.0*i+1.0)*2.0*i)
    hasil += an

  hasil *= x
  return hasil

x = np.linspace(-np.pi,np.pi,50)
y = np.zeros(50)
for i in range (50):
    xx = x[i]
    y[i] = fsinh(xx,100)

yeksak = np.sinh(x);

plt.plot(x,y,'.')
plt.xlabel("x",fontsize=20)
plt.ylabel("y",fontsize=20)
plt.legend(["$sinh(x)$"],loc='best')
plt.axhline(y=0, color='k')
plt.show()