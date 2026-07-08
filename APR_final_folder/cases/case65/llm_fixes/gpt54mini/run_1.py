from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation

qreg = QuantumRegister(5, "q")
creg = ClassicalRegister(5, "c")
qc = QuantumCircuit(qreg, creg)

# Prepare the desired state directly on qubit 1
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measure all qubits
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# Optional pass manager; harmless, but not needed for this circuit
p = PassManager([CommutativeInverseCancellation()])
qc = p.run(qc)

compiled_circuit = transpile(
    qc,
    backend=simulator,
    optimization_level=3
)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
