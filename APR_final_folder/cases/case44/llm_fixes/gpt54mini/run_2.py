from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - (Y ^ I)   # Hermitian observable

exp_val = ~StateFn(obs) @ StateFn(state)

print(exp_val.eval())
print(
    CircuitSampler(
        QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
    ).convert(exp_val).eval()
)
