
from qiskit import QuantumCircuit, transpile, Aer
from qiskit.circuit.library.arithmetic.adders import CDKMRippleCarryAdder

# prepare two 8-qubit input registers
p = QuantumCircuit(8)
p.x(0)  # example: flip lowest bit in p
q = QuantumCircuit(8)
q.x(0)  # example: flip lowest bit in q

# create an 8-bit CDKM ripple-carry adder
adder = CDKMRippleCarryAdder(8)  # this circuit has 2*n + 1 = 17 qubits (0..16)

# compose p onto the adder's input qubits for the first operand (qubits 1..8)
adder.compose(p, qubits=list(range(1, 9)), inplace=True, front=True)

# compose q onto the adder's second operand (qubits 9..16)
adder.compose(q, qubits=list(range(9, 17)), inplace=True, front=True)

# run on Aer simulator (transpile first)
backend = Aer.get_backend('aer_simulator')   # use 'aer_simulator' in current Aer
t_adder = transpile(adder, backend)
job = backend.run(t_adder)
result = job.result()
statevector = result.get_statevector(t_adder)
