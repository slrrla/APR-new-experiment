import qiskit_aer
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal

# Correcting the Diagonal gate initialization
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])
backend = Aer.get_backend('unitary_simulator')

# Ensure that the job is run correctly
job = backend.run(qc, shots=1024)  # Adding shots for simulation
result = job.result()
print(result.get_unitary(qc, decimals=3))