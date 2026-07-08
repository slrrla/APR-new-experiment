
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# assign numeric values for parameters in the circuit
circuit.assign_parameters({x: 0.001}, inplace=True)

# assign_parameters does not update global_phase, so substitute it manually
# set the numeric value explicitly
circuit.global_phase = 0.001

print(circuit.parameters)     # should be empty or not contain x
print(circuit.global_phase)   # will print 0.001
