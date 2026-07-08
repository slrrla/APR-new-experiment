
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Substitute parameters used by gates
mapping = {x: 0.001}
circuit.assign_parameters(mapping, inplace=True)

# Ensure global_phase is substituted as well (handle simple Parameter and ParameterExpression cases)
gp = circuit.global_phase
if isinstance(gp, Parameter):
    # simple Parameter -> replace from the mapping if present
    circuit.global_phase = mapping.get(gp, gp)
else:
    # for ParameterExpression or other expressions, attempt a numeric substitution by
    # evaluating if all parameters in the expression are present in mapping
    try:
        # ParameterExpression supports .parameters to inspect contained Parameters
        expr_params = getattr(gp, "parameters", set())
        if expr_params and all(p in mapping for p in expr_params):
            # build a numeric value by replacing each parameter
            # convert gp to float by repeated substitution (works for simple expressions)
            # construct a mapping of Parameter->float
            numeric_map = {p: mapping[p] for p in expr_params}
            # use the 'assign' API on ParameterExpression if available, otherwise fallback:
            if hasattr(gp, "assign"):
                circuit.global_phase = gp.assign(numeric_map)
            else:
                # fallback: if it's a single parameter already handled above; otherwise leave unchanged
                circuit.global_phase = gp
    except Exception:
        # if substitution cannot be performed robustly, leave global_phase unchanged
        pass

print(circuit.parameters)
print(circuit.global_phase)
