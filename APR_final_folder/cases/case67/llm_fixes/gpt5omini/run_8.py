
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
# Depending on your Qiskit/Aer version you may prefer:
# from qiskit.providers.aer import Aer
from qiskit_aer import Aer
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.transpiler import PassManager
from qiskit.converters import dag_to_circuit
from qiskit.dagcircuit import DAGCircuit

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(3, 1)
qc.h(1)

qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

simulator = Aer.get_backend("aer_simulator")

p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])
pm_out = p.run(qc)

# If PassManager returned a DAG, convert back to QuantumCircuit
if isinstance(pm_out, DAGCircuit):
    qc = dag_to_circuit(pm_out)
else:
    qc = pm_out

compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
