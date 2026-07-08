
from qiskit import QuantumCircuit
from qiskit.circuit.library import Diagonal
from qiskit_aer import AerSimulator

# build circuit
qc = QuantumCircuit(3)
# convert to an instruction that carries an explicit matrix representation
diag_gate = Diagonal([1, 1, -1, 1, 1, 1, 1, 1]).to_instruction()
qc.append(diag_gate, [0, 1, 2])

# use the AerSimulator with unitary method and run
sim = AerSimulator(method='unitary')
job = sim.run(qc)
result = job.result()

# extract and print the unitary
unitary = result.get_unitary(qc)
print(unitary)
