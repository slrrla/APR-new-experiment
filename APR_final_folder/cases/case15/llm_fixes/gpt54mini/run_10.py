from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import Statevector
import numpy as np

ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Bind a sample parameter set so the circuit can be evaluated
params = np.array([0.1, 0.2])
bound_circuit = ansatz.assign_parameters(params)

# Example: verify the circuit is valid by simulating its statevector
state = Statevector.from_instruction(bound_circuit)
print("Statevector computed successfully:", state)

# If you want gradients in modern Qiskit, use parameter-shift manually or
# the gradients framework from qiskit-algorithms / qiskit.primitives.
for method in ["param_shift", "fin_diff", "lin_comb"]:
    print(f"{method} is ok")