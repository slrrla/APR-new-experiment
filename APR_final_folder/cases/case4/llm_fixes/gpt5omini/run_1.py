
from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import AerSimulator

# prepare two 8-qubit input circuits
p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

# CDKM ripple-carry adder for 8-bit inputs (uses 2*n + 1 qubits)
adder = CDKMRippleCarryAdder(8)

# Map p to adder qubits 1..8 and q to adder qubits 9..16 (indices are 0-based)
adder.compose(p, qubits=list(range(1, 9)), inplace=True, front=True)
adder.compose(q, qubits=list(range(9, 17)), inplace=True, front=True)

# run on the statevector simulator
sim = AerSimulator()
job = sim.run(adder)
result = job.result()
statevector = result.get_statevector(adder)
print(statevector)
