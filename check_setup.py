import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

print("Python version:", sys.version.split()[0])
print("numpy version:", np.__version__)
print("pandas:", pd.__version__)
print("matplotlib:", matplotlib.__version__)
print("Setup verified!")
print("Roll Number: 18EC01036")
print("Date of Birth: 27-02-2001")
# a one-line smoke test of the plotting back-end
plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works")
plt.xlabel("Independent Variable x")
plt.ylabel("x squared")
plt.grid(True)
plt.show()