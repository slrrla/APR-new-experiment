# intent: binding a Parameter for the evolution time must yield the SAME unitary as using the float time directly (no squaring of t).
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import numpy as np
from qiskit.circuit import QuantumCircuit
from qiskit.quantum_info import Operator

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


def _objects(path):
    ns = runpy.run_path(path)
    return ns


def _to_circuit(obj):
    # fixed.py exposes QuantumCircuit definitions; buggy.py exposes opflow ops.
    if isinstance(obj, QuantumCircuit):
        return obj
    # opflow operator -> circuit via to_circuit if available
    try:
        return obj.to_circuit()
    except Exception:
        return None


def _operator_for(name_candidates, ns):
    for name in name_candidates:
        if name in ns:
            obj = ns[name]
            qc = _to_circuit(obj)
            if qc is not None:
                return Operator(qc)
            # opflow operator -> matrix
            try:
                return Operator(np.asarray(obj.to_matrix()))
            except Exception:
                continue
    return None


class Test(unittest.TestCase):
    def test_param_binding_matches_float_time(self):
        ns = _objects(MUT)

        # U1 = float-time evolution (reference, time=11.0)
        op_float = _operator_for(["U1"], ns)
        # U2_t = parameter-time evolution bound to time=11.0
        op_bound = _operator_for(["U2_t"], ns)

        self.assertIsNotNone(op_float, "could not obtain operator for U1")
        self.assertIsNotNone(op_bound, "could not obtain operator for U2_t")

        # INTENT: binding t=11.0 must reproduce the float-time unitary exactly.
        # In the buggy version the time is squared (121.0), so the unitaries differ.
        self.assertTrue(
            op_bound.equiv(op_float),
            "bound-parameter unitary does not match float-time unitary (time was squared)",
        )


if __name__ == '__main__':
    unittest.main(argv=[''])
