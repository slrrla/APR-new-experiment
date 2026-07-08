
from qiskit import QuantumCircuit
from qiskit.circuit.library.arithmetic.adders import CDKMRippleCarryAdder
# Prefer AerSimulator if available in your environment:
try:
    from qiskit_aer import AerSimulator as AerBackend
except ImportError:
    # fallback to Aer from qiskit (older packaging)
    from qiskit import Aer as AerBackendProvider
    AerBackend = AerBackendProvider.get_backend

# prepare single-bit-initialized 8-qubit circuits
p = QuantumCircuit(8)
p.x(0)
q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)  # adder contains the qubits for the two operands (+ carry if present)

# Map p and q onto the appropriate adder qubits using qubit objects (zero-based and robust)
# Choose slices according to the adder layout. Using adder.qubits avoids guessing indices.
adder.compose(p, qubits=adder.qubits[0:8], inplace=True, front=True)
adder.compose(q, qubits=adder.qubits[8:16], inplace=True, front=True)

# Run on a statevector simulator (use AerSimulator if available)
try:
    backend = AerBackend()  # qiskit_aer.AerSimulator
    job = backend.run(adder)
except TypeError:
    # fallback if AerBackend is a get_backend function (older qiskit.Aer)
    backend = AerBackendProvider.get_backend('statevector_simulator')
    job = backend.run(adder)

result = job.result()
# result usage follows (e.g., get_statevector/result.get_statevector()) depending on backend version
