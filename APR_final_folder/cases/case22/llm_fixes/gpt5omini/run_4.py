
from qiskit.circuit.library import ZZFeatureMap
import inspect

# choose the right constructor keyword for entanglement mapping
params = inspect.signature(ZZFeatureMap.__init__).parameters
if 'entanglement' in params:
    zz = ZZFeatureMap(2, entanglement="full", reps=2)
elif 'entangler_map' in params:
    zz = ZZFeatureMap(2, entangler_map="full", reps=2)
else:
    # fallback: plain construction (use default entanglement)
    zz = ZZFeatureMap(2, reps=2)

# drawing: prefer mpl if available, otherwise fall back to text
try:
    fig = zz.draw("mpl")
except ModuleNotFoundError:
    # matplotlib not installed; use text drawer instead
    print("matplotlib not installed; using text drawer instead.")
    print(zz.draw("text"))
