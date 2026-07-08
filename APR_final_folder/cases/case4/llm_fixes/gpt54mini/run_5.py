from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import AerSimulator

# CDKM ripple-carry adder for 8-bit numbers
adder = CDKMRippleCarryAdder(8)

# The circuit layout depends on the adder's qubit register structure.
# Build a circuit with the same number of qubits as the adder.
qc = QuantumCircuit(adder.num_qubits)

# Prepare first input register (a)
qc.x(1)  # Set least significant bit of a, adjust indices to match the adder layout

# Prepare second input register (b)
qc.x(9)  # Set least significant bit of b, adjust indices to match the adder layout

# Compose the adder circuit into the prepared circuit
qc.compose(adder, inplace=True)

# Simulate
sim = AerSimulator(method="statevector")
result = sim.run(qc).result()
statevector = result.get_statevector()

print(statevector)
