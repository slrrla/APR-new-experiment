from qiskit.circuit.library import ZZFeatureMap
from qiskit import QuantumCircuit

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Optional: decompose for a more readable circuit
zz_decomposed = zz.decompose()

# Draw using Matplotlib if available
zz_decomposed.draw(output="mpl")
