from qiskit import QuantumCircuit
from qiskit.circuit.library.arithmetic.adders import CDKMRippleCarryAdder
from qiskit.providers.aer import AerSimulator

p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)  # this adder has the expected qubit layout for two 8-bit registers (+carry as designed)

# map p into adder qubits 0..7 and q into adder qubits 8..15 (0-based)
adder.compose(p, list(range(0, 8)), inplace=True, front=True)
adder.compose(q, list(range(8, 16)), inplace=True, front=True)

backend = AerSimulator()          # AerSimulator from qiskit.providers.aer
job = backend.run(adder)
result = job.result()
