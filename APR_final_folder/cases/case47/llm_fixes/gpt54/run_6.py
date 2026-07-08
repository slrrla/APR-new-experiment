from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.transpiler import PassManager, CouplingMap
from qiskit.transpiler.passes import DenseLayout, StochasticSwap, Decompose
from qiskit.circuit.library.standard_gates import SwapGate

# Assume 'backend' is already defined

q = QuantumRegister(2, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.cx(q[0], q[1])
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

coupling = CouplingMap(backend.configuration().coupling_map)

pm = PassManager([
    DenseLayout(coupling),
    StochasticSwap(coupling),
    Decompose(SwapGate())
])

new_circuit = pm.run(qc)

print(new_circuit)


from qiskit.converters import circuit_to_dag

new_dag = circuit_to_dag(new_circuit)