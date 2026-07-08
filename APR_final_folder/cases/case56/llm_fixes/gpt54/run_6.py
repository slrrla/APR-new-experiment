t * H


  U1 = Suzuki(1, order=1).convert(time * H)
  

  t = Parameter('t')
  U2 = Suzuki(1, order=1).convert(t * H)
  

  U2_t = U2.bind_parameters({t: time})
  

from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric evolution works
U1 = Suzuki(reps=1, order=1).convert(time * H)
print(U1)

# If you need a symbolic parameter, bind it BEFORE calling Suzuki.convert
t = Parameter("t")
param_value = {t: time}

# Build the symbolic scalar expression separately, then substitute to numeric
scaled_H = t * H
scaled_H_bound = scaled_H.assign_parameters(param_value)

U2_t = Suzuki(reps=1, order=1).convert(scaled_H_bound)
print(U2_t)