
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# original 3-qubit fragment with a parametrized CRX
base = QuantumCircuit(3)
base.crx(beta, 2, 0)

# make it a Gate and then add one control qubit
g = base.to_gate()           # convert circuit to a Gate
ctrl_g = g.control(1)        # controlled version: now occupies 4 qubits

# build a new circuit that has room for the extra control qubit
qc = QuantumCircuit(4, 4)    # 4 qubits and 4 classical bits
qc.append(ctrl_g, qc.qubits) # append controlled gate onto all 4 qubits (controls are first)
qc.measure_all()

# transpile, bind the parameter using the original Parameter object, and run
backend = Aer.get_backend('aer_simulator')
tqc = transpile(qc, backend)
bound = tqc.bind_parameters({beta: 2.0})
job = backend.run(bound)
counts = job.result().get_counts()
print(counts)
