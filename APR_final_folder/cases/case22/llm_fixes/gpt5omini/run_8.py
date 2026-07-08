# ensure matplotlib is installed in your environment (e.g. pip install matplotlib)
from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

zz = ZZFeatureMap(2, entanglement="full", reps=2)
fig = zz.draw(output="mpl")   # returns a matplotlib Figure
plt.show()
