U2 = Suzuki(1, order=1).convert(t * H)


from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric evolution works
U1 = Suzuki(reps=1, order=1).convert(time * H)
print(U1)

# Keep the parameter separate, bind first, then convert
t = Parameter('t')
expr = t * H

bound_expr = expr.bind_parameters({t: time})
U2_t = Suzuki(reps=1, order=1).convert(bound_expr)
print(U2_t)


from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

H = (X ^ X ^ X) + (Z ^ Z ^ Z)
t = Parameter('t')

def suzuki_evolution_at(time_value):
    expr = (t * H).bind_parameters({t: time_value})
    return Suzuki(reps=1, order=1).convert(expr)

U = suzuki_evolution_at(11.0)
print(U)