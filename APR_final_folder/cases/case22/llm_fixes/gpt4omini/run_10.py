from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt  # Importing the matplotlib library

zz = ZZFeatureMap(2, entanglement="full", reps=2)
zz.draw("mpl")
plt.show()  # Ensure the plot is displayed