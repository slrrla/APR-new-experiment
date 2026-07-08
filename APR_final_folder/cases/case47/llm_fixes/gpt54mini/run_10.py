from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.transpiler import CouplingMap
from qiskit.providers.fake_provider import FakeVigo  # example backend

# Build circuit
q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)
qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Example backend (replace with your actual backend)
backend = FakeVigo()

# Transpile for backend coupling map
coupling = CouplingMap(backend.configuration().coupling_map)
tqc = transpile(qc, backend=backend, coupling_map=coupling, optimization_level=1)

print(tqc)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.transpiler import PassManager, CouplingMap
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
coupling = CouplingMap(backend.configuration().coupling_map)

pm = PassManager()
pm.append(DenseLayout(coupling))
pm.append(StochasticSwap(coupling))

new_circuit = pm.run(qc)
print(new_circuit)