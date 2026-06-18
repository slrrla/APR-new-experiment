from qiskit import QuantumCircuit, Aer, transpile
from qiskit.circuit.library import CDKMRippleCarryAdder

# two 8-qubit input circuits
p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

# 8-bit CDKM ripple-carry adder (uses 2*n + 1 qubits -> 17 qubits for n=8)
adder = CDKMRippleCarryAdder(8)

# map p onto adder qubits 0..7 and q onto 8..15 (0-based indexing),
# keep the last qubit (index 16) as the carry qubit
adder.compose(p, qubits=list(range(0, 8)), inplace=True, front=True)
adder.compose(q, qubits=list(range(8, 16)), inplace=True, front=True)

# get a modern Aer simulator backend and run
backend = Aer.get_backend('aer_simulator')   # use 'statevector_simulator' on very old Aer
circ = transpile(adder, backend)
job = backend.run(circ)
result = job.result()

# retrieve statevector (API may vary slightly by version)
statevec = result.get_statevector(circ)
print(statevec)
