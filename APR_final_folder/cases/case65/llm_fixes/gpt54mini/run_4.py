from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Initialize

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

# Prepare the desired state on qubit 1
qc.append(
    Initialize([
        0.6675295366963846 + 0.7159907893058729j,
        0.024362866765987624 - 0.20289888612312826j
    ]),
    [qreg[1]]
)

# Measure all qubits
for i in range(5):
    qc.measure(qreg[i], creg[i])

simulator = Aer.get_backend("aer_simulator")

compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
