
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile, Aer
from qiskit.transpiler import PassManager

# Try to import the two passes explicitly; fall back to an empty pass list if they are not available.
try:
    from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
    pass_list = [CollectCliffords(), CommutativeInverseCancellation()]
except Exception:
    # If those passes are not present in this Terra version, run no custom passes.
    pass_list = []

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

# two-qubit iSWAP between qubits 3 and 1, then H on qubit 1
qc.iswap(3, 1)
qc.h(1)

# measure all qubits
qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

simulator = Aer.get_backend("aer_simulator")

# apply the pass manager only if we have passes available
if pass_list:
    pm = PassManager(pass_list)
    qc = pm.run(qc)

compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
