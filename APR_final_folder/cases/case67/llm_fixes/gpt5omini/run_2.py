
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
from qiskit.transpiler.passes import CollectCliffords, CommutativeInverseCancellation
from qiskit.transpiler import PassManager
from qiskit.converters import dag_to_circuit
import numpy as np

qreg = QuantumRegister(4)
creg = ClassicalRegister(4)
qc = QuantumCircuit(qreg, creg)

qc.iswap(3, 1)
qc.h(1)

# measure all at once (equivalent to the explicit measures)
qc.measure(qreg, creg)

simulator = Aer.get_backend("aer_simulator")

p = PassManager([CollectCliffords(), CommutativeInverseCancellation()])

# run the pass manager (may return a DAGCircuit)
result = p.run(qc)

# if a DAGCircuit is returned, convert it back to a QuantumCircuit
from qiskit.dagcircuit import DAGCircuit
if isinstance(result, DAGCircuit):
    qc = dag_to_circuit(result)
else:
    qc = result

compiled_circuit = transpile(qc, backend=simulator)

job = simulator.run(compiled_circuit, shots=500)
result = job.result().get_counts()
print(result)
