t * H


U2.bind_parameters({t: time})


U1 = Suzuki(1, order=1).convert(time * H)


t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)


from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric case: works directly
U1 = Suzuki(reps=1, order=1).convert(time * H)
print(U1)

# Parameterized case: bind the parameter in the operator first, then convert
t = Parameter("t")
H_param = t * H

# Substitute parameter before Suzuki conversion
H_bound = H_param.assign_parameters({t: time})
U2_t = Suzuki(reps=1, order=1).convert(H_bound)
print(U2_t)