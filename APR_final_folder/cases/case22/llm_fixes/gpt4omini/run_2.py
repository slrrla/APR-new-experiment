import matplotlib.pyplot as plt  # Ensure Matplotlib is imported
from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(2, entanglement="full", reps=2)
zz.draw("mpl")  # This will now render the circuit diagram correctly
plt.show()  # This line ensures the plot will be displayed if running in a script