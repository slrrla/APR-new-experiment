from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# FIX: Create Statevector from QuantumCircuit
qc = QuantumCircuit(2)
ket = Statevector(qc)
# Now ket properly represents |00> state from the circuit
print(ket)
