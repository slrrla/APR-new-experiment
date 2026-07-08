from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.fake_provider import FakeManila  # example backend

# Build the circuit
q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Use a backend with a coupling map
backend = FakeManila()

# Transpile for the backend coupling map
tqc = transpile(qc, backend=backend, optimization_level=1)

print(tqc)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.converters import circuit_to_dag, dag_to_circuit
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import DenseLayout, StochasticSwap
from qiskit.providers.fake_provider import FakeManila

q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

backend = FakeManila()
coupling = backend.coupling_map

dag = circuit_to_dag(qc)

pm = PassManager()
pm.append(DenseLayout(coupling))
pm.append(StochasticSwap(coupling))

new_dag = pm.run(dag)
new_qc = dag_to_circuit(new_dag)

print(new_qc)