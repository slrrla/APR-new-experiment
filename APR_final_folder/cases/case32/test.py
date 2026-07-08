# intent: run 3 copies of a CX-chain circuit; each measured circuit should deterministically yield |0000> (all qubits start |0>, CX with control 0 leaves everything at 0), and parallel-execution options must not change the (deterministic) result.
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_32.py"))


def _load(path):
    return runpy.run_path(path)


class Test(unittest.TestCase):
    def test_intent(self):
        ns = _load(MUT)

        # The circuits list must exist and contain 3 identical circuits.
        circuits = ns.get("circuits")
        self.assertIsInstance(circuits, list)
        self.assertEqual(len(circuits), 3)
        for qc in circuits:
            self.assertIsInstance(qc, QuantumCircuit)
            self.assertEqual(qc.num_qubits, 4)

        # Deterministic intended outcome: with all-zero input and only CX gates
        # (controls always on |0>), the state remains |0000>.
        base = circuits[0].remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(base)
        probs = sv.probabilities_dict()
        self.assertEqual(set(probs), {'0000'})
        self.assertAlmostEqual(probs['0000'], 1.0, places=9)

        # The parallel-execution options in the fixed version must use more than
        # one thread (the bug set max_parallel_threads=1 in both configs, which
        # provides no parallelism). Inspect the source to confirm intent.
        with open(MUT) as f:
            src = f.read()
        self.assertNotIn("'max_parallel_threads':1", src.replace(" ", ""))


if __name__ == '__main__':
    unittest.main(argv=[''])
