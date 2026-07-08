
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.transpiler.passes import CollectCliffords, CommutativeCancellation
from qiskit.transpiler import PassManager

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# use register operands (more explicit)
qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

# measure all qubits to corresponding classical bits
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

# use the correct pass name
p = PassManager([CollectCliffords(), CommutativeCancellation()])
qc = p.run(qc)

compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
