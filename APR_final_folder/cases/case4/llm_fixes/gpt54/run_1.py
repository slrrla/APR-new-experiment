from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder

try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

p = QuantumCircuit(8)
p.x(0)

q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)

adder.compose(p, qubits=list(range(0, 8)), inplace=True, front=True)
adder.compose(q, qubits=list(range(8, 16)), inplace=True, front=True)

backend = Aer.get_backend('statevector_simulator')
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector()

print(adder)
print(statevector)
