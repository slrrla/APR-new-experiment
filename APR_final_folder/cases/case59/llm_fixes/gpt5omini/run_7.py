
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# original 3-qubit circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# make an instruction from the circuit and add one extra control
controlled_inst = circ.to_instruction().control(1)  # this is an Instruction (not a Circuit)

# create a circuit with 4 qubits (3 original + 1 extra control) and append the controlled instruction
qc = QuantumCircuit(4)
qc.append(controlled_inst, qc.qubits)
qc.measure_all()

# run on Aer simulator
backend = Aer.get_backend('aer_simulator')
tqc = transpile(qc, backend)

# bind the Parameter object and execute
bound = tqc.bind_parameters({beta: 2.0})
job = backend.run(bound)
counts = job.result().get_counts()
print(counts)
