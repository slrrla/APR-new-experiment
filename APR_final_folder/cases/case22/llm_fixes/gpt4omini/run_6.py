from qiskit.circuit.library import ZZFeatureMap

# Create the ZZFeatureMap with the correct parameters
zz = ZZFeatureMap(feature_dimension=2, entanglement='full', reps=2)

# Draw the circuit
zz.draw('mpl')