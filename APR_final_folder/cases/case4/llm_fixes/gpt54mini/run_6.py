from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)
adder.compose(p, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)
adder.compose(q, [0, 1, 2, 3, 4, 5, 6, 7], inplace=True, front=True)

backend = Aer.get_backend('statevector_simulator')
job = backend.run(adder)