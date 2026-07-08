from qiskit import QuantumCircuit
from qiskit.opflow import X
from qiskit.opflow.evolutions import PauliTrotterEvolution

op = (0.5 * X).exp_i()
evo = PauliTrotterEvolution().convert(op)

qc = QuantumCircuit(1)
qc.append(evo.to_circuit().to_instruction(), [0])
