from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer import AerSimulator
from qiskit.primitives import BackendEstimatorV2

qc = QuantumCircuit(2)
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

obs = SparsePauliOp(["ZI", "YI"], coeffs=[1, -1j])

backend = AerSimulator()
estimator = BackendEstimatorV2(backend=backend)

job = estimator.run([(qc, obs)])
result = job.result()
print(result[0].data.evs)
