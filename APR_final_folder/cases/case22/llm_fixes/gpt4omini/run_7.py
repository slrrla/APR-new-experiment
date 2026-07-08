from qiskit.circuit.library import ZZFeatureMap

# Specify the feature dimension correctly
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)
zz.draw("mpl")