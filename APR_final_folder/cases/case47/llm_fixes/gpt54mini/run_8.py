from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.providers.fake_provider import FakeVigo  # example backend

# Build the circuit
q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Example backend with a coupling map
backend = FakeVigo()

# Transpile for the backend
new_qc = transpile(qc, backend=backend, optimization_level=1)

print(new_qc)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes import DenseLayout, StochasticSwap
from qiskit.providers.fake_provider import FakeVigo

q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

backend = FakeVigo()
coupling = backend.configuration().coupling_map

pm = PassManager()
pm.append(DenseLayout(coupling))
pm.append(StochasticSwap(coupling))

new_qc = pm.run(qc)
print(new_qc)