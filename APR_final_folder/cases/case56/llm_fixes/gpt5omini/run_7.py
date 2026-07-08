
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# numeric-time conversion works as-is
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

# parameterized conversion: convert, then bind USING the parameter object(s) from U2
t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)

# get the parameter(s) that appear inside the converted object and bind them
converted_params = list(U2.parameters)   # these are the actual Parameter instances in U2
if not converted_params:
    raise RuntimeError("No parameters found in converted operator.")
# If multiple parameters appear, map each accordingly; here there's one
U2_t = U2.bind_parameters({converted_params[0]: time})

print(U2_t)
