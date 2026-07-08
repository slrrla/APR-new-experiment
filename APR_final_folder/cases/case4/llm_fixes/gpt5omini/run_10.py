
from qiskit import QuantumCircuit, Aer
# Import the adder implementation directly
from qiskit.circuit.library.arithmetic.adders.cdkm_ripple_carry_adder import CDKMRippleCarryAdder

# Prepare the operand subcircuits (8 qubits each)
p = QuantumCircuit(8, name='p')
p.x(0)
q = QuantumCircuit(8, name='q')
q.x(0)

# Create an 8-bit CDKM ripple-carry adder (it uses 2*n + 1 qubits: carry + a + b)
adder = CDKMRippleCarryAdder(8)  # total qubits = 17 (indices 0..16)

# Map operand p to adder qubits 1..8 (carry is usually qubit 0)
adder.compose(p, list(range(1, 9)), inplace=True, front=True)

# Map operand q to adder qubits 9..16
adder.compose(q, list(range(9, 17)), inplace=True, front=True)

# Run on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector()
print(statevector)
