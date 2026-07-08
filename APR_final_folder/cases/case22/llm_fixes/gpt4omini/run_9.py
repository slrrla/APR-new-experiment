import matplotlib.pyplot as plt  # Ensure matplotlib is imported
from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(2, entanglement="full", reps=2)
zz.draw("mpl")
plt.show()  # Display the plot if running in a script