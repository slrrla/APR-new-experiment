from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

# Ensure that matplotlib is available
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Draw the circuit and display it using Matplotlib
fig = zz.draw("mpl")
plt.show()