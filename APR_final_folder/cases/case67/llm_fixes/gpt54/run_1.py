from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.transpiler import PassManager
from qiskit.circuit.library import iSwapGate

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.append(iSwapGate(), [qreg[3], qreg[1]])
qc.h(qreg[1])

qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

simulator = Aer.get_backend("aer_simulator")

pm = PassManager([
    CollectCliffords(),
    CommutativeInverseCancellation()
])

qc_optimized = pm.run(qc)
compiled_circuit = transpile(qc_optimized, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
