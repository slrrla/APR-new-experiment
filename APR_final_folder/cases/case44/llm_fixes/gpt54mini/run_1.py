from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliSumOp
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Split into Hermitian parts
obs_real = (Z ^ I)
obs_imag = (Y ^ I)

exp_real = (~StateFn(obs_real) @ StateFn(state)).eval()
exp_imag = (~StateFn(obs_imag) @ StateFn(state)).eval()

complex_value = exp_real - 1j * exp_imag
print("Complex expectation:", complex_value)

qi = QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100000)
sampler = CircuitSampler(qi)

sampled_real = sampler.convert(~StateFn(obs_real) @ StateFn(state)).eval()
sampled_imag = sampler.convert(~StateFn(obs_imag) @ StateFn(state)).eval()

sampled_complex = sampled_real - 1j * sampled_imag
print("Sampled complex expectation:", sampled_complex)
