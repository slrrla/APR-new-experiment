import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

# Define a parameter
x = Parameter("x")

# Create a base quantum circuit
base = QuantumCircuit(1)

# Add a rotation gate that uses the parameter
base.rx(x, 0)

# Now we can assign the parameter
base_with_param = base.bind_parameters({x: math.pi})

# Create an Operator from the circuit with the parameter bound
op = Operator(base_with_param)

print(op)