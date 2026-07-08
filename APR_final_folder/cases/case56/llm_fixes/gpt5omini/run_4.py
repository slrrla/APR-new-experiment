
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Works: numeric conversion
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

# Do NOT call convert on an operator containing a Parameter.
# Instead, bind the numeric value first (or build the circuit when you have the numeric value).
t = Parameter('t')

def build_suzuki_evolution(t_value):
    # perform conversion only with a numeric scalar
    return Suzuki(1, order=1).convert(t_value * H)

U2_t = build_suzuki_evolution(time)   # convert after substituting numeric time
print(U2_t)
