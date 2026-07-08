
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.circuit.library import XGate, Initialize
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CommutativeInverseCancellation
from math import pi

qreg = QuantumRegister(5)
creg = ClassicalRegister(5)
qc = QuantumCircuit(qreg, creg)

qc.append(XGate(), [qreg[1]])
qc.append(Initialize([(0.6675295366963846+0.7159907893058729j),
                      (0.024362866765987624-0.20289888612312826j)]), [qreg[1]])

qc.measure(qreg, creg)  # measure all qubits concisely

simulator = Aer.get_backend("aer_simulator")

# apply a simple pass manager (optional)
p = PassManager(CommutativeInverseCancellation())
qc = p.run(qc)

# transpile using only supported args; you can add seed_transpiler or coupling_map explicitly if needed
compiled_circuit = transpile(qc, backend=simulator, optimization_level=3)

# (optional) if you want to see a decomposed version of the original circuit:
decomposed_qc = qc.decompose(reps=10)

job = simulator.run(compiled_circuit, shots=10000)
result = job.result().get_counts()
print(result)
