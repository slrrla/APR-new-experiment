# intent: CommutativeInverseCancellation must run on a circuit containing Initialize without raising CircuitError; resulting circuit measures qubit1 into the intended state.
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))


def _run(path):
    # Buggy version raises CircuitError during PassManager.run -> propagates here -> test fails.
    return runpy.run_path(path)


class Test(unittest.TestCase):
    def test_intent(self):
        try:
            ns = _run(MUT)
        except Exception as e:  # buggy code raises CircuitError here
            self.fail("CommutativeInverseCancellation crashed on Initialize: %r" % (e,))

        # The script prints measurement counts; locate the resulting counts dict.
        counts = None
        counts = None
        for k, v in ns.items():
            if k.startswith("__"):
                continue
            if (isinstance(v, dict) and v
                    and all(isinstance(key, str) for key in v)
                    and all(isinstance(val, int) for val in v.values())):
                counts = v
                break
        self.assertIsNotNone(counts, "no measurement counts produced by the script")

        total = sum(counts.values())
        self.assertGreater(total, 0)

        # INTENT: qubits 0,2,3,4 stay in |0>; qubit1 is in the normalized
        # Initialize state with |amp0|^2 ~= 0.96, |amp1|^2 ~= 0.04.
        # So the measured value of qubit1 (bit index 1, little-endian) is 1
        # with probability ~0.04, and all other qubits are always 0.
        p_q1_one = 0.0
        for bitstring, c in counts.items():
            # take the rightmost 5 chars (the q-register bits) regardless of spacing
            bits = bitstring.replace(" ", "")[-5:]
            # little-endian: rightmost char = qubit0
            q = bits[::-1]
            # all qubits except qubit1 must be 0
            for idx in (0, 2, 3, 4):
                self.assertEqual(q[idx], '0',
                                 "qubit %d unexpectedly measured 1: %r" % (idx, bitstring))
            if q[1] == '1':
                p_q1_one += c
        p_q1_one /= total

        self.assertAlmostEqual(p_q1_one, 0.04, delta=0.03)


if __name__ == '__main__':
    unittest.main(argv=[''])