# intent: run parallel circuits using transpile/assemble instead of the removed compile(); each circuit i applies X to qubit i then measures, so circuit i yields the single bitstring with only bit i set
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_37.py"))

def _run(path):
    return runpy.run_path(path)  # buggy version imports removed compile -> raises here -> bug found

class Test(unittest.TestCase):
    def test_intent(self):
        ns = _run(MUT)
        # The script must build 5 circuits, transpile, assemble, and run them.
        n_qubits = ns.get("n_qubits", 5)
        self.assertEqual(n_qubits, 5)

        transpiled = ns.get("transpiled_circs")
        job_info = ns.get("job_info")
        self.assertIsNotNone(transpiled, "expected transpiled circuits")
        self.assertIsNotNone(job_info, "expected a run job")
        self.assertEqual(len(transpiled), n_qubits)

        result = job_info.result()
        # Circuit i applies X to qubit i then measures all -> deterministic single outcome.
        for i in range(n_qubits):
            counts = result.get_counts(transpiled[i])
            self.assertEqual(len(counts), 1, "measurement must be deterministic")
            outcome = next(iter(counts)).replace(" ", "")
            self.assertEqual(len(outcome), n_qubits)
            # little-endian: rightmost char = qubit 0; only qubit i should be '1'
            expected = ['0'] * n_qubits
            expected[n_qubits - 1 - i] = '1'
            self.assertEqual(outcome, ''.join(expected))

if __name__ == '__main__':
    unittest.main(argv=[''])
