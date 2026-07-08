from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

# Build the circuit
circuit = QuantumCircuit(1)
circuit.x(0)
circuit.rx(np.pi, 0)

# Simulate the final statevector
state = Statevector.from_instruction(circuit)

print(state.data.round(3))