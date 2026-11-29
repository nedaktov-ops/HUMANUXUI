#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
# Mechanism source: https://github.com/icjia/contrastcap-mcp
"""Advisory unit tests for engine/tokens/contrast.py — NOT a conformance claim.

Source component: https://github.com/icjia/contrastcap-mcp
Every asserted verdict compares a computed ratio with a caller-supplied floor;
it says nothing about accessibility, conformance or human outcomes.
"""

import json
import os
import sys
import unittest

TOKENS_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "tokens")
)
if TOKENS_DIR not in sys.path:
    sys.path.insert(0, TOKENS_DIR)

import contrast  # noqa: E402

REAL_TOKENS = os.path.join(TOKENS_DIR, "tokens.json")
EXPECTED_STAMP = "NOT PROVEN — advisory, not a conformance claim"


class StampTest(unittest.TestCase):
    def test_stamp_is_the_literal_string(self):
        self.assertEqual(contrast.STAMP, EXPECTED_STAMP)
        self.assertEqual(
            contrast.SOURCE_URL, "https://github.com/icjia/contrastcap-mcp"
        )

    def test_every_compare_result_carries_the_stamp(self):
        result = contrast.compare("#1a1a1a", "#f7f7f5")
        self.assertEqual(result["stamp"], EXPECTED_STAMP)
        self.assertIn("ratio", result)
        self.assertIn("threshold", result)
        self.assertIn("verdict", result)


class ParsingTest(unittest.TestCase):
    def test_hex_and_rgb_forms_resolve_to_same_channels(self):
        self.assertEqual(contrast.parse_colour("#1f5f8b"), (31, 95, 139))
        self.assertEqual(contrast.parse_colour("rgb(31, 95, 139)"), (31, 95, 139))
        self.assertEqual(contrast.parse_colour("#fff"), (255, 255, 255))
        self.assertEqual(contrast.parse_colour("#ffffffff"), (255, 255, 255))
        self.assertEqual(
            contrast.parse_colour("rgba(255, 255, 255, 1)"), (255, 255, 255)
        )

    def test_malformed_colours_raise_colour_error(self):
        bad = [
            "#xyz",
            "#12",
            "not-a-colour",
            "rgb(300, 0, 0)",
            "rgb(1, 2)",
            "#ffffff80",  # alpha is not composited
            "rgba(1, 2, 3, 0.5)",
            None,
            16777215,
        ]
        for value in bad:
            with self.subTest(value=value):
                with self.assertRaises(contrast.ColourError):
                    contrast.parse_colour(value)

    def test_malformed_colour_yields_structured_parse_error(self):
        result = contrast.compare("not-a-colour", "#ffffff", threshold=4.5)
        self.assertIsNone(result["ratio"])
        self.assertEqual(result["verdict"], contrast.VERDICT_PARSE_ERROR)
        self.assertEqual(result["threshold"], 4.5)
        self.assertEqual(result["stamp"], EXPECTED_STAMP)
        self.assertIn("error", result)


class RatioTest(unittest.TestCase):
    def test_known_pairs_with_expected_ratios(self):
        known = [
            ("#000000", "#ffffff", 21.0),
            ("#ffffff", "#000000", 21.0),
            ("#1a1a1a", "#f7f7f5", 16.225517),  # color.fg on color.bg
            ("#55554f", "#ffffff", 7.503855),  # color.fg-muted on color.surface
            ("#1f5f8b", "#f7f7f5", 6.381324),  # color.focus on color.bg
            ("#ffffff", "#ffffff", 1.0),
        ]
        for foreground, background, expected in known:
            with self.subTest(foreground=foreground, background=background):
                self.assertAlmostEqual(
                    contrast.contrast_ratio(foreground, background),
                    expected,
                    places=5,
                )

    def test_failing_pair_and_configurable_threshold(self):
        below = contrast.compare("#ffffff", "#ffffff", threshold=4.5)
        self.assertAlmostEqual(below["ratio"], 1.0, places=5)
        self.assertEqual(below["verdict"], contrast.VERDICT_BELOW)
        self.assertEqual(below["stamp"], EXPECTED_STAMP)

        at_floor = contrast.compare("#ffffff", "#ffffff", threshold=1.0)
        self.assertEqual(at_floor["verdict"], contrast.VERDICT_AT_OR_ABOVE)

        with self.assertRaises(ValueError):
            contrast.compare("#ffffff", "#000000", threshold=0.0)


class DeclaredPairsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(REAL_TOKENS, "r", encoding="utf-8") as handle:
            cls.doc = json.load(handle)

    def test_real_tokens_three_declared_pairs(self):
        report = contrast.check_pairs(self.doc, threshold=4.5)
        self.assertEqual(report["summary"]["total"], 3)
        self.assertEqual(report["summary"]["parse_errors"], 0)
        self.assertEqual(report["stamp"], EXPECTED_STAMP)
        expected = {
            "bg/fg": ("color.bg", "color.fg", 16.225517),
            "surface/fg-muted": ("color.surface", "color.fg-muted", 7.503855),
            "bg/focus": ("color.bg", "color.focus", 6.381324),
        }
        for pair in report["pairs"]:
            with self.subTest(pair=pair["pair"]):
                bg_path, fg_path, ratio = expected[pair["pair"]]
                self.assertEqual(pair["background_token"], bg_path)
                self.assertEqual(pair["foreground_token"], fg_path)
                self.assertAlmostEqual(pair["ratio"], ratio, places=5)
                self.assertEqual(pair["threshold"], 4.5)
                self.assertEqual(pair["verdict"], contrast.VERDICT_AT_OR_ABOVE)
                self.assertEqual(pair["stamp"], EXPECTED_STAMP)

    def test_higher_floor_flips_verdict_without_claiming_conformance(self):
        report = contrast.check_pairs(self.doc, threshold=20.0)
        self.assertEqual(report["summary"]["below_threshold"], 3)
        for pair in report["pairs"]:
            self.assertEqual(pair["verdict"], contrast.VERDICT_BELOW)
            self.assertEqual(pair["stamp"], EXPECTED_STAMP)

    def test_malformed_declared_token_is_reported_not_crashed(self):
        doc = json.loads(json.dumps(self.doc))
        doc["color"]["focus"]["$value"] = "#nope"
        report = contrast.check_pairs(doc)
        focus = next(p for p in report["pairs"] if p["pair"] == "bg/focus")
        self.assertEqual(focus["verdict"], contrast.VERDICT_PARSE_ERROR)
        self.assertIsNone(focus["ratio"])
        self.assertEqual(focus["stamp"], EXPECTED_STAMP)
        self.assertEqual(report["summary"]["parse_errors"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
