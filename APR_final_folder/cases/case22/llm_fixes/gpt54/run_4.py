from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)
print(zz.decompose().draw(output="text"))
