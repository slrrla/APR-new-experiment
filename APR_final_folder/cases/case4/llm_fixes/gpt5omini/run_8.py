
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library.arithmetic.adders.cdkm_ripple_carry_adder import CDKMRippleCarryAdder

# small helper to ensure indices are valid for the adder produced
n = 8
p = QuantumCircuit(n)
p.x(0)
q = QuantumCircuit(n)
q.x(0)

adder = CDKMRippleCarryAdder(n)  # CDKM adder for n-bit addends

# verify adder has enough qubits (CDKM adder uses 2*n + 1 qubits)
if adder.num_qubits < 2 * n + 1:
    raise RuntimeError(f"Unexpected adder size: {adder.num_qubits} qubits for n={n}")

# compose the two n-qubit input register circuits into the adder's registers
adder.compose(p, qubits=list(range(1, 1 + n)), inplace=True, front=True)   # map p -> qubits 1..n
adder.compose(q, qubits=list(range(1 + n, 1 + 2 * n)), inplace=True, front=True)  # map q -> qubits n+1..2n

# choose an Aer backend name appropriate for your installed Aer version
# Newer Aer: 'aer_simulator' (preferred). Older Aer: 'statevector_simulator'
backend_name = 'aer_simulator'
backend = Aer.get_backend(backend_name)
job = backend.run(adder)
result = job.result()
