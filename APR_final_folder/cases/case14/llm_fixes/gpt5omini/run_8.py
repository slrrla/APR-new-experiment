from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Original non-Hermitian operator
obs = (Z ^ I) - 1j * (Y ^ I)

# Decompose into Hermitian components:
re_op = Z ^ I            # real part
im_op = Y ^ I            # because obs = Z - i Y => <obs> = <Z> - i <Y>

re_exp = ~StateFn(re_op) @ StateFn(state)
im_exp = ~StateFn(im_op) @ StateFn(state)

qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(qi)

re_meas = sampler.convert(re_exp).eval()    # real-valued estimate of <Z>
im_meas = sampler.convert(im_exp).eval()    # real-valued estimate of <Y>

combined = re_meas - 1j * im_meas
print("QASM sampled combined:", combined)
