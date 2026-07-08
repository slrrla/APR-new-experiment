from qiskit.circuit.library import ZZFeatureMap
from qiskit.visualization import plot_bloch_multivector
from qiskit import Aer, execute

# Create the ZZFeatureMap with 2 qubits, full entanglement, and 2 repetitions
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Draw the circuit
print(zz.draw("mpl"))