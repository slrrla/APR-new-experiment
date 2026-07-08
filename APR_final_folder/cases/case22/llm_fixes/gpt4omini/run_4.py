from qiskit.circuit.library import ZZFeatureMap
from qiskit.visualization import plot_bloch_multivector

zz = ZZFeatureMap(num_qubits=2, entanglement="full", reps=2)
zz.draw("mpl")