from qiskit.circuit.library import ZZFeatureMap

# Create the ZZFeatureMap circuit
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Draw the circuit using the default method
zz.draw('text')  # Using 'text' as a fallback for visualization