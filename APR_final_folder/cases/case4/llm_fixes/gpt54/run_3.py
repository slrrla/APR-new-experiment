from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

p = QuantumCircuit(8)
p.x(0)

q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)

# Map the two 8-qubit inputs onto the adder's operand registers.
# For this adder, use the first 8 qubits for one operand and the next 8 for the other.
adder.compose(p, qubits=list(range(0, 8)), inplace=True, front=True)
adder.compose(q, qubits=list(range(8, 16)), inplace=True, front=True)

backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector()

print(statevector)
