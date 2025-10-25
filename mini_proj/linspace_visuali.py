"--> np.linspace(start,stop,num)"
    # --> generates n values within the given values (creates evenly spaced numbers)

"--> np.meshgrid(x,y)"
    # --> generates coordinates, takes 2 1D arrays and creates 2D grid coordinates

# --> purpose : to visualize mathematicial functions like z=f(x,y)
import numpy as np


x=np.linspace(-5,5,100)
y=np.linspace(-4,4,100)

X,Y=np.meshgrid(x,y)
# print(X)
# print(Y)

"--> Paraboloid : Z=X**2 + Y**2"

# --> performing computations without loops and append
# --> z=x**2 + y**2 ==> performs for each (x,y) element, using Vectorization so NumPy calculates efficiently in C.

Z=X**2 + Y**2

"--> Visualizing 3D plot surface"

import matplotlib.pyplot as plt

fig=plt.figure(figsize=(8,6))
ax=fig.add_subplot(111,projection='3d')
ax.plot_surface(X,Y,Z,cmap='viridis')
plt.show()

"--> Visualizing Ripple Function(wave)"
        # --> Z=sin(sqrt(X**2 + Y**2))

Z = np.sin(np.sqrt(X**2 + Y**2))
ax.plot_surface(X,Y,Z,cmap='plasma')
plt.show()

"--> Saddle function(looks like horse saddle)"
        # --> Z = X**2 - Y**2

Z = X**2 - Y**2
ax.plot_surface(X,Y,Z,cmap='coolwarm')
plt.show()

"--> Color contour map"

Z = X**2 + Y**2

plt.contourf(X,Y,Z,cmap='jet')
plt.colorbar(label="Z label")
plt.title("Contour map of X**2 + Y**2")
plt.xlabel("x axis")
plt.ylabel("Y axis")
plt.show()