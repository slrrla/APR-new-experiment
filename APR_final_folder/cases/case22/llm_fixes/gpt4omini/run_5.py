from qiskit.circuit.library import ZZFeatureMap

# Create the ZZFeatureMap with 2 features, full entanglement, and 2 repetitions
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Draw the circuit in the default (text-based) format
zz.draw(output='mpl')