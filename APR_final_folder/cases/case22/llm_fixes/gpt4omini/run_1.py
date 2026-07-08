from qiskit.circuit.library import ZZFeatureMap

# Specifying the number of features and qubits correctly
zz = ZZFeatureMap(feature_dimension=2, entanglement='full', reps=2)

# Draw the circuit using the correct method
zz.draw('mpl')