from qiskit import QuantumCircuit, transpile, Aer
from qiskit.circuit.library import CDKMRippleCarryAdder

# Create a CDKM adder for 8-bit addition
adder = CDKMRippleCarryAdder(8)

# Prepare a circuit with the same number of qubits as the adder
qc = QuantumCircuit(adder.num_qubits)

# Example: set one input bit
qc.x(1)  # depends on the adder's register layout

# Compose the adder onto the circuit
qc.compose(adder, inplace=True)

backend = Aer.get_backend('statevector_simulator')
qc = transpile(qc, backend)
job = backend.run(qc)
result = job.result()
statevector = result.get_statevector()
print(statevector)
