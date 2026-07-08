from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Prepare qubit 1 directly in the desired state.
# The prior X gate was redundant because Initialize overwrites the qubit state.
state = [
    0.6675295366963846 + 0.7159907893058729j,
    0.024362866765987624 - 0.20289888612312826j,
]
qc.append(Initialize(state), [qreg[1]])

# Measure all qubits
qc.measure(qreg, creg)

# Simulator backend
simulator = Aer.get_backend("aer_simulator")

# Optional: decompose before transpilation if desired
qc = qc.decompose(reps=10)

# Use conservative, version-stable transpile settings
compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3
)

# Run
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()

print(result)