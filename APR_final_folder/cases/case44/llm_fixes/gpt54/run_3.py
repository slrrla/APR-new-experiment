from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Target qubit 1, not qubit 0
obs = (I ^ Z) - 1j * (I ^ Y)

exp_val = ~StateFn(obs) @ StateFn(state)

print(state)
print(exp_val)
print('Eval ', exp_val.eval())
print('Qasm ', CircuitSampler(
    QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
).convert(exp_val).eval())
