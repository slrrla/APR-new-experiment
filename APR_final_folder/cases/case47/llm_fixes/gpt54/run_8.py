from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.converters import circuit_to_dag
from qiskit.transpiler import CouplingMap, PassManager
from qiskit.transpiler.passes import DenseLayout, StochasticSwap

# Example: backend must already be defined
# coupling map from backend
coupling = CouplingMap(backend.configuration().coupling_map)

# Build circuit
q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Build pass manager
pm = PassManager([
    DenseLayout(coupling),
    StochasticSwap(coupling),
])

# Run passes on the circuit
new_qc = pm.run(qc)

# Optional: convert result to DAG if needed later
new_dag = circuit_to_dag(new_qc)

print(new_qc)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile

q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

new_qc = transpile(qc, backend=backend, optimization_level=1)
print(new_qc)