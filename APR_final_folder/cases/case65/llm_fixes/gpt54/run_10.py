from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation

# Registers
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Optional X gate; note Initialize will overwrite the qubit state anyway
qc.x(qreg[1])

# Initialize qubit 1 to a valid normalized 1-qubit state
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measure all qubits
qc.measure(qreg, creg)

# Backend
simulator = Aer.get_backend("aer_simulator")

# Optional pass manager
pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

# Transpile with safe options
compiled_circuit = transpile(
    qc_optimized,
    backend=simulator,
    optimization_level=3
)

# Run
job = simulator.run(compiled_circuit, shots=10000)
result = job.result()
counts = result.get_counts()

print(counts)


  qc_decomposed = qc_optimized.decompose(reps=10)
  compiled_circuit = transpile(qc_decomposed, backend=simulator, optimization_level=3)