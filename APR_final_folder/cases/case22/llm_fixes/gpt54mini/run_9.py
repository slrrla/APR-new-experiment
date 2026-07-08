from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

# Create a ZZFeatureMap instance
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Draw the circuit using matplotlib
zz.draw('mpl')

# Show the plot
plt.show()