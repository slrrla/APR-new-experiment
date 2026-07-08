from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# If matplotlib is installed and available:
zz.draw(output="mpl")
