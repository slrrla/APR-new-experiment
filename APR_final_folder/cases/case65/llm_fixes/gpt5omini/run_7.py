
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.circuit.library import XGate, Initialize
from qiskit.transpiler.passes import CommutativeInverseCancellation
from qiskit.transpiler import PassManager

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

qc.append(XGate(), [qreg[1]])
qc.append(Initialize([(0.6675295366963846+0.7159907893058729j),
                      (0.024362866765987624-0.20289888612312826j)]), [qreg[1]])

qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])
qc.measure(qreg[4], creg[4])

simulator = Aer.get_backend("aer_simulator")

# Use PassManager with the pass (pass list form)
p = PassManager([CommutativeInverseCancellation()])
qc = p.run(qc)

# Remove layout_method/routing_method that require device properties.
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# optional local decomposition (doesn't affect the run below)
qc = qc.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
