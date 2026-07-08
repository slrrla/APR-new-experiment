from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# If running in a notebook, this will display automatically in many cases:
zz.draw(output="mpl")
