from qiskit import QuantumCircuit
from qiskit.circuit.library import RXGate

# Equivalent to evolution under X for parameter 0.5 in Qiskit's convention
qc = QuantumCircuit(1)
qc.append(RXGate(1.0), [0])  # adjust angle if your intended evolution time differs

print(qc)


from qiskit.opflow import X
from qiskit.opflow.evolutions import PauliTrotterEvolution

evo = (0.5 * X).exp_i()
circuit = PauliTrotterEvolution().convert(evo).to_circuit()
print(circuit)