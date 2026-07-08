
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# numeric conversion (works as-is)
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

# parameterized conversion
t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)

# Replace the circuit's internal Parameter object with our Parameter('t')
# (the convert step usually creates a fresh Parameter object instance)
internal_param = next(iter(U2.parameters))  # usually a single parameter here
U2 = U2.assign_parameters({internal_param: t})

# Now we can bind our Parameter('t') to a numerical value
U2_t = U2.bind_parameters({t: time})
print(U2_t)
