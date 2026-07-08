from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation

# Registers and circuit
qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Initialize qreg[1] directly; prior X is unnecessary because Initialize overwrites the state
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measurements
qc.measure(qreg, creg)

# Optional optimization pass
pm = PassManager([CommutativeInverseCancellation()])
qc_optimized = pm.run(qc)

# Optional decomposition BEFORE transpilation
qc_decomposed = qc_optimized.decompose(reps=10)

# Simulator backend
simulator = Aer.get_backend("aer_simulator")

# Safe transpilation settings for Aer
compiled_circuit = transpile(
    qc_decomposed,
    backend=simulator,
    optimization_level=3
)

# Run the circuit that was actually transpiled
job = simulator.run(compiled_circuit, shots=10000)
result = job.result()
counts = result.get_counts()

print(counts)