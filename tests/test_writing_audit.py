"""Synthetic checks for editorial candidates, without private manuscript text."""

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/scientific-writing/scripts/audit_technical_writing.py"


class WritingAuditTest(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("writing_audit", SCRIPT)
        self.audit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.audit)

    def test_closing_requirement_is_a_candidate(self):
        report = self.audit.build_report(
            "The model predicts the tested response. Wider use requires independent measurements.",
            Path("synthetic.txt"), [], genre="abstract",
        )
        candidates = report["targeted_review"]["closing_candidates"]
        self.assertTrue(any(item["kind"] == "requirement_or_plan" for item in candidates))
        self.assertIn("requires", candidates[0]["text"])

    def test_supported_positive_close_has_no_requirement_candidate(self):
        report = self.audit.build_report(
            "Independent measurements are required for wider use. Within the tested range, the model predicts the pressure response.",
            Path("synthetic.txt"), [], genre="conclusion",
        )
        self.assertEqual(report["targeted_review"]["closing_candidates"], [])

    def test_future_commitment_requires_source_review(self):
        report = self.audit.build_report(
            "The comparison bounds the approximation. Future work will test another material.",
            Path("synthetic.txt"), [], genre="conclusion",
        )
        self.assertTrue(report["targeted_review"]["closing_candidates"])

    def test_negative_scientific_close_is_flagged_for_contextual_review(self):
        report = self.audit.build_report(
            "The lower error does not demonstrate transfer to another material.",
            Path("synthetic.txt"), [], genre="abstract",
        )
        self.assertEqual(report["targeted_review"]["closing_candidates"][0]["kind"], "negative_scope")
        self.assertNotIn("passed", report)

    def test_term_and_contrast_candidates_have_locations(self):
        text = "The inlet pressure is fixed.\nThis establishes a trend rather than a mechanism."
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        candidates = report["targeted_review"]["surface_candidates"]
        self.assertTrue(any(item["kind"] == "broad_verb" and item["line"] == 2 for item in candidates))
        self.assertTrue(any(item["kind"] == "contrast" and item["line"] == 2 for item in candidates))
        self.assertEqual(report["targeted_review"]["closing_candidates"], [])

    def test_pointing_reference_candidates_name_the_line(self):
        text = (
            "This work measures the wall temperature.\n"
            "The two sensors agree within 2 percent. That agreement supports the calibration.\n"
            "The model has five inputs, each given a weight.\n"
            "Based on these observations, the threshold is fixed."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        lines = [item["line"] for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] == "pointing_reference"]
        self.assertEqual(sorted(set(lines)), [2, 3, 4])

    def test_rise_fall_candidates_skip_defined_terms(self):
        text = (
            "The rise time of the pulse is 20 us and the pressure drop is 3 kPa.\n"
            "The outlet pressure rises with flow rate and then falls near choking."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        matches = [item["match"].lower() for item in report["targeted_review"]["surface_candidates"]
                   if item["kind"] == "rise_fall"]
        self.assertEqual(matches, ["rises", "falls"])

    def test_set_verb_candidates_skip_the_noun(self):
        text = (
            "A set of 40 images is used for training.\n"
            "The ceiling is set by the dead time of the channel.\n"
            "The window sets the lowest frequency that can be resolved."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        lines = [item["line"] for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] == "set_verb"]
        self.assertEqual(lines, [2, 3])

    def test_count_announcement_candidates_skip_sentences_with_content(self):
        text = (
            "Two quantities describe the droplet images. Three outputs are available\n"
            "from the sensor. Two thermocouples are placed 5 mm from the inlet.\n"
            "Two quantities are used, i.e., the film thickness and the wave speed.\n"
            "The images are characterized with two quantities."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        found = [(item["line"], item["match"]) for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] == "count_announcement"]
        self.assertEqual(found, [
            (1, "Two quantities describe the droplet images."),
            (1, "Three outputs are available from the sensor."),
        ])

    def test_counted_reference_and_distinguish_candidates(self):
        text = (
            "The outlet temperature is steady in the other two tests.\n"
            "The flow rate is 2 L/min in one test and 3 L/min in the other, and both cases are stable.\n"
            "The two lower-flow tests start in the first state.\n"
            "The film is stable in all four tests, and both the inlet and the outlet are insulated.\n"
            "The pressure signal distinguishes slug flow from annular flow.\n"
            "The two curves are indistinguishable."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        found = [(item["line"], item["kind"], item["match"])
                 for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] in {"counted_reference", "distinguish_verb"}]
        self.assertEqual(found, [
            (1, "counted_reference", "the other two tests"),
            (2, "counted_reference", "the other"),
            (2, "counted_reference", "both cases"),
            (3, "counted_reference", "The two lower-flow tests"),
            (3, "counted_reference", "the first state"),
            (5, "distinguish_verb", "distinguishes"),
        ])

    def test_negative_statement_candidates_skip_numbered_labels(self):
        text = (
            "The flow meter was not calibrated below the lowest setting.\n"
            "The film thickness is listed for test No. 4.\n"
            "The nozzle was operated without a filter.\n"
            "The notation follows the nomenclature."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        found = [(item["line"], item["match"].lower()) for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] == "negative_statement"]
        self.assertEqual(found, [(1, "not"), (3, "without")])

    def test_sweep_position_and_multiple_candidates(self):
        text = (
            "The pressure drop minimum precedes the efficiency maximum.\n"
            "The Nusselt number increases 12-fold, by a factor of three, and threefold.\n"
            "The preceding section gives the friction factor of the manifold.\n"
            "One quarter of the surface is wet past the maximum."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        found = [(item["kind"], item["line"], item["match"].lower())
                 for item in report["targeted_review"]["surface_candidates"]
                 if item["kind"] in {"sweep_position", "multiple_wording"}]
        self.assertEqual(sorted(found), [
            ("multiple_wording", 2, "12-fold"),
            ("multiple_wording", 2, "a factor of"),
            ("multiple_wording", 2, "threefold"),
            ("multiple_wording", 4, "one quarter"),
            ("sweep_position", 1, "precedes"),
            ("sweep_position", 4, "past the"),
        ])

    def test_numbers_and_compound_units_count_as_one_word(self):
        self.assertEqual(self.audit.word_count("5.2 g/s, 1,024 W/cm^2 s^-1 flow-rate don't"), 7)
        self.assertEqual(self.audit.word_count("The flow is steady. The wall is dry,and hot."), 10)
        metrics = self.audit.prose_metrics("The heat flux increases from 4.2 to 12.5 W/cm^2 at 1,200 fps.")
        self.assertEqual(metrics["mean_sentence_words"], 12.0)

    def test_procedure_word_candidates_only_in_abstracts_and_conclusions(self):
        text = (
            "Synchronized infrared and PIV measurements are reported.\n"
            "The model is validated on held-out images in real time.\n"
            "The camera was calibrated with a dot target."
        )
        abstract = self.audit.build_report(text, Path("synthetic.txt"), [], genre="abstract")
        matches = [(item["line"], item["match"].lower()) for item in abstract["targeted_review"]["surface_candidates"]
                   if item["kind"] == "procedure_word"]
        self.assertEqual(matches, [(1, "synchronized"), (2, "validated"), (2, "real time"), (3, "calibrated")])
        general = self.audit.build_report(text, Path("synthetic.txt"), [])
        self.assertFalse([item for item in general["targeted_review"]["surface_candidates"]
                          if item["kind"] == "procedure_word"])

    def test_thousands_separator_candidates_skip_years_and_decimals(self):
        text = (
            "The camera records 2500 frames/s at 1,024 by 1024 pixels.\n"
            "The 2019 campaign used grade 6061 aluminum and ran 2000 iterations.\n"
            "The ratio is 0.12345 and the code is ABC-2410."
        )
        report = self.audit.build_report(text, Path("synthetic.txt"), [])
        matches = sorted((item["line"], item["match"]) for item in report["targeted_review"]["surface_candidates"]
                         if item["kind"] == "thousands_separator")
        self.assertEqual(matches, [(1, "1024"), (1, "2500"), (2, "2000"), (2, "6061")])

    def test_empty_prose_and_default_call_remain_supported(self):
        report = self.audit.build_report("", Path("synthetic.txt"), [])
        self.assertEqual(report["prose_metrics"]["sentence_count"], 0)
        self.assertEqual(report["targeted_review"]["surface_candidates"], [])

    def test_cli_genre_json_remains_advisory(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "synthetic.txt"
            source.write_text("The result is bounded. Wider use requires new data.", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(source), "--genre", "abstract", "--json"],
                capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(json.loads(result.stdout)["targeted_review"]["closing_candidates"])

    def test_cli_emits_utf8_under_a_legacy_windows_encoding(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "synthetic.txt"
            source.write_text("The pressure is bounded. Wider use requires a measurement of α.", encoding="utf-8")
            environment = dict(os.environ, PYTHONIOENCODING="cp1252")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(source), "--genre", "abstract", "--json"],
                capture_output=True, text=True, encoding="utf-8", env=environment,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("α", json.loads(result.stdout)["targeted_review"]["closing_candidates"][0]["text"])

    def test_repository_and_installed_cli_share_the_same_behavior(self):
        root_script = SCRIPT.parents[3] / "scripts/audit_technical_writing.py"
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "synthetic.txt"
            source.write_text("The comparison is bounded. Wider use requires new data.", encoding="utf-8")
            reports = []
            for script in [SCRIPT, root_script]:
                result = subprocess.run(
                    [sys.executable, str(script), str(source), "--genre", "abstract", "--json"],
                    capture_output=True, text=True, encoding="utf-8",
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                reports.append(json.loads(result.stdout))
            self.assertEqual(reports[0], reports[1])


if __name__ == "__main__":
    unittest.main()
