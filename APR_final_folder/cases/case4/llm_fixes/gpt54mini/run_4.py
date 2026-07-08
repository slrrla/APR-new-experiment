from qiskit import QuantumCircuit, Aer, transpile
from qiskit.circuit.library import CDKMRippleCarryAdder

# Create the adder for 8-bit addition
adder = CDKMRippleCarryAdder(8)

# The CDKM adder needs a circuit with the proper number of qubits:
# 2 n-bit registers + carry/ancilla qubits depending on the mode.
# For the default adder, use its own qubit count.
qc = QuantumCircuit(adder.num_qubits)

# Prepare input states.
# The exact qubit positions depend on the adder's qubit ordering.
# Here we set one input bit in each operand register assuming the standard layout.
qc.x(1)          # first operand bit
qc.x(9)          # second operand bit

# Append the adder
qc.append(adder, qc.qubits)

backend = Aer.get_backend("statevector_simulator")
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
statevector = result.get_statevector()

print(qc)
print(statevector)
