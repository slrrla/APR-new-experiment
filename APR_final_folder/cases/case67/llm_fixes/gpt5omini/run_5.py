
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.converters import dag_to_circuit
from qiskit.dagcircuit import DAGCircuit
from qiskit.providers.aer import AerSimulator  # modern Aer import

# build registers and circuit
qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(qreg[3], qreg[1])
qc.h(qreg[1])

qc.measure(qreg[0], creg[0])
qc.measure(qreg[1], creg[1])
qc.measure(qreg[2], creg[2])
qc.measure(qreg[3], creg[3])

# backend / simulator
simulator = AerSimulator()

# run passes
p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])
pass_out = p.run(qc)

# ensure we have a QuantumCircuit for transpile
if isinstance(pass_out, DAGCircuit):
    qc = dag_to_circuit(pass_out)
else:
    qc = pass_out

# transpile and run
compiled_circuit = transpile(qc, backend=simulator)
job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
