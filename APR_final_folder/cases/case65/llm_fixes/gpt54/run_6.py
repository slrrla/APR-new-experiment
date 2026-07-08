from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Initialize qubit 1 directly; this overwrites any previous state on that qubit
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measure all qubits
qc.measure(qreg, creg)

# Simulator backend
simulator = Aer.get_backend("aer_simulator")

# Optional: decompose initialize into basis operations before transpiling
qc = qc.decompose(reps=10)

# Transpile with backend-compatible options
compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3,
    routing_method="default",
    approximation_degree=1
)

# Run the compiled circuit
job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()

print(result)