
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library.arithmetic.adders.cdkm_ripple_carry_adder import CDKMRippleCarryAdder

# prepare single-qubit-X operands (8 qubits each)
p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

# create CDKM adder for n=8
adder = CDKMRippleCarryAdder(8)

# Map p and q onto the adder using 0-based indices.
# Most CDKM implementations expect operand registers to occupy contiguous blocks.
# Use adder.num_qubits to be robust to variations in the adder's qubit count.
n = 8
# If the adder has exactly 2*n qubits, map p->0..n-1 and q->n..2*n-1
# (If the adder has an extra carry qubit at index 0 you would instead shift accordingly;
#  using adder.num_qubits below makes the mapping explicit.)
if adder.num_qubits >= 2 * n:
    # typical mapping: a register at 0..n-1, b register at n..2*n-1 (adjust if your adder documents a different order)
    a_indices = list(range(0, n))
    b_indices = list(range(n, 2*n))
else:
    # fallback: explicitly query adder.num_qubits and build mapping carefully
    raise RuntimeError(f"Unexpected adder size: {adder.num_qubits}")

# Compose the 8-qubit operand circuits onto the adder using 0-based indices
adder.compose(p, a_indices, inplace=True, front=True)
adder.compose(q, b_indices, inplace=True, front=True)

# Run on Aer statevector simulator
backend = Aer.get_backend('aer_simulator')   # or 'statevector_simulator' on older installs
# request statevector method explicitly if backend is AerSimulator
backend.set_options(method='statevector')
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector(adder)

# statevector now contains the circuit result
