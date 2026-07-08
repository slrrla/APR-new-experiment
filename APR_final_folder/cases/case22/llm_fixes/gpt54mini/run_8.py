from qiskit.circuit.library import ZZFeatureMap
from qiskit.visualization import plot_bloch_multivector

# Create a ZZFeatureMap with valid parameters
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Draw the circuit using the 'mpl' method
zz.draw('mpl')