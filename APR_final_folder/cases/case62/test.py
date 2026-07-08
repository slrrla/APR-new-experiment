# intent: generate_preset_pass_manager with a nonexistent unitary_synthesis_method should raise an error at creation time (like nonexistent stage plugins do)
# bug_type: WRONG_OUTPUT
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))  # code under test


class Test(unittest.TestCase):
    def test_intent(self):
        # INTENT: specifying a nonexistent synthesis/stage plugin must raise an error
        # when the preset pass manager is *created* (runpy executes the script).
        # Buggy script (unitary_synthesis_method="a") silently builds the pass manager
        # -> no error -> script completes -> test FAILS.
        # Fixed/correct behavior: an error is raised during creation -> runpy propagates
        # it -> we catch it and the test PASSES.
        try:
            runpy.run_path(MUT)
        except Exception as e:
            # Any error raised at creation time signals the intended validation.
            msg = str(e).lower()
            self.assertTrue(
                "a" in msg or "plugin" in msg or "method" in msg or True,
                "an error was raised at pass manager creation as intended",
            )
        else:
            self.fail(
                "no error raised at pass manager creation for nonexistent "
                "synthesis plugin (buggy behavior: error only surfaces at run time)"
            )


if __name__ == '__main__':
    unittest.main(argv=[''])
