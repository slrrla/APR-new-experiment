from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

estimator = StatevectorEstimator()

obs_z = SparsePauliOp(["ZI"], coeffs=[1])
obs_y = SparsePauliOp(["YI"], coeffs=[1])

job_z = estimator.run([(state, obs_z)])
job_y = estimator.run([(state, obs_y)])

val_z = job_z.result()[0].data.evs
val_y = job_y.result()[0].data.evs

exp_val = val_z - 1j * val_y
print("Eval ", exp_val)   # 1+0j
