"""Synthetic-only T3 tests. Never discover or access the real student_pack.

Run this file explicitly; existing test_evalkit.py contains real-pack tests.
"""
import contextlib
import copy
import csv
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import run_t3 as t3


def fake_seq(rows=None, keep=None, n_frames=60, gaps=(30,)):
    """rows = (frame, ID, x, class, n_points); boxes and predictions are invented."""
    if rows is None:
        rows = [(i * 5, 700 + i, x, i % 5 + 1, p)
                for i, (x, p) in enumerate(zip([0, 9.999, 10, 19.999, 20, 29.999, 30, 50],
                                             [0, 7, 8, 19, 20, 39, 40, None]))]
    labels = {
        "frame": np.array([r[0] for r in rows], int),
        "ts": np.array([r[0] * 100 for r in rows], np.int64),
        "id": np.array([r[1] for r in rows], int),
        "box": np.array([[r[2], 0, 0, 4, 2, 1.5, 0] for r in rows], float).reshape(-1, 7),
        "cls": np.array([r[3] for r in rows], int),
    }
    keep = np.array(list(range(len(rows))) if keep is None else keep, int)
    preds = {k: v[keep].copy() for k, v in labels.items()}
    preds["id"] += 1000
    preds["score"] = np.full(len(keep), 0.8)
    return {"name": "synthetic_sequence", "n_frames": n_frames, "ts": list(range(n_frames)),
            "gaps": list(gaps), "ego": [None] * n_frames, "labels": labels, "preds": preds,
            "support": {("label", r[0], r[1]): (r[4], r[2]) for r in rows if r[4] is not None},
            "pred_src": "pred", "version": "synthetic"}


class SyntheticT3Tests(unittest.TestCase):
    def pair(self):
        return fake_seq(keep=[0, 1, 2, 3, 4, 5]), fake_seq(keep=[0, 2, 4, 6])

    def result(self):
        return t3.analyze_pairs([self.pair()], expected=(8, 6, 4))

    def test_distance_boundaries(self):
        masks = t3.slice_masks(fake_seq())["Khoảng cách BEV"]
        self.assertEqual([np.flatnonzero(m).tolist() for m in masks], [[0, 1], [2, 3], [4, 5], [6, 7]])

    def test_points_boundaries_and_missing(self):
        masks = t3.slice_masks(fake_seq())["Điểm LiDAR"]
        self.assertEqual([np.flatnonzero(m).tolist() for m in masks], [[0, 1], [2, 3], [4, 5], [6], [7]])

    def test_invalid_points_separate_from_zero(self):
        seq = fake_seq()
        for i, p in enumerate([-1, np.nan, 2.5, np.inf]):
            seq["support"][("label", i * 5, 700 + i)] = (p, 0)
        masks = t3.slice_masks(seq)["Điểm LiDAR"]
        self.assertEqual(int(masks[4].sum()), 5)

    def test_thirds_60_frames(self):
        seq = fake_seq([(f, 800 + i, 0, 1, 1) for i, f in enumerate([0, 19, 20, 39, 40, 59])])
        masks = t3.slice_masks(seq)["Vị trí sequence"]
        self.assertEqual([np.flatnonzero(m).tolist() for m in masks], [[0, 1], [2, 3], [4, 5]])

    def test_gap_two_borders_and_endpoints(self):
        seq = fake_seq([(f, 800 + i, 0, 1, 1) for i, f in enumerate(range(26, 34))])
        near, far = t3.slice_masks(seq)["Khoảng đứt"]
        self.assertEqual(np.flatnonzero(near).tolist(), [1, 2, 3, 4, 5, 6])
        self.assertEqual(np.flatnonzero(far).tolist(), [0, 7])
        seq["gaps"] = []
        self.assertFalse(t3.slice_masks(seq)["Khoảng đứt"][0].any())

    def test_overlapping_gap_windows_still_partition(self):
        seq = fake_seq(gaps=(1, 3, 59))
        near, far = t3.slice_masks(seq)["Khoảng đứt"]
        np.testing.assert_array_equal(near.astype(int) + far, np.ones(len(near)))

    def test_all_class_slices_and_weighted_formula(self):
        result = self.result()
        self.assertEqual([r[0] for r in result["totals"]["Class nhãn"]], [2, 2, 2, 1, 1])
        self.assertEqual(result["weighted"], [10, 8, 5])
        self.assertEqual(result["sequences"][0][4:], (3, 1))

    def test_all_partition_totals(self):
        result = self.result()
        for rows in result["totals"].values():
            self.assertEqual(tuple(sum(r[k] for r in rows) for k in range(3)), (8, 6, 4))

    def test_matching_is_official_class_agnostic_before_slice(self):
        v1, v2 = self.pair()
        v2["preds"]["cls"][:] = 5
        with patch.object(t3, "match_all", wraps=t3.match_all) as matching:
            result = t3.analyze_pairs([(v1, v2)], expected=(8, 6, 4))
        self.assertEqual(matching.call_count, 2)
        self.assertTrue(all(call.kwargs == {"iou": 0.3} for call in matching.call_args_list))
        self.assertEqual(result["baseline"], (8, 6, 4))

    def test_gt_changes_rejected_before_matching(self):
        for key in ("frame", "ts", "id", "box", "cls"):
            v1, v2 = self.pair()
            v2["labels"][key].flat[0] += 1
            with self.subTest(key=key), patch.object(t3, "match_all") as matching:
                with self.assertRaises(ValueError):
                    t3.analyze_pairs([(v1, v2)], expected=(8, 6, 4))
                matching.assert_not_called()

    def test_support_and_timeline_changes_rejected(self):
        for field in ("support", "gaps", "ts"):
            v1, v2 = self.pair()
            if field == "support":
                v2[field][("label", 0, 700)] = (10, 0)
            else:
                v2[field][0] += 1
            with self.subTest(field=field), self.assertRaises(ValueError):
                t3.validate_pair(v1, v2)

    def test_unknown_class_outside_frame_duplicate_gt_rejected(self):
        for problem in ("class", "frame", "duplicate", "nan"):
            seq = fake_seq()
            if problem == "class":
                seq["labels"]["cls"][0] = 6
            elif problem == "frame":
                seq["labels"]["frame"][0] = 60
            elif problem == "nan":
                seq["labels"]["box"][0, 0] = np.nan
            else:
                seq["labels"]["frame"][1] = seq["labels"]["frame"][0]
                seq["labels"]["id"][1] = seq["labels"]["id"][0]
            with self.subTest(problem=problem), self.assertRaises(ValueError):
                t3.validate_pair(seq, copy.deepcopy(seq))

    def test_baseline_mismatch_and_duplicate_sequence_rejected(self):
        with self.assertRaises(ValueError):
            t3.analyze_pairs([self.pair()])
        with self.assertRaises(ValueError):
            t3.analyze_pairs([self.pair(), self.pair()], expected=(16, 12, 8))

    def test_nonpartition_rejected(self):
        masks = {"bad": [np.array([True, True]), np.array([True, False])]}
        with self.assertRaises(ValueError):
            t3.slice_counts(masks, np.array([True, False]), np.array([False, True]))

    def test_delta_rounds_only_at_display_and_empty_na(self):
        self.assertEqual(t3.delta(5683, 5438, 6816), "-3.5945")
        self.assertEqual(t3.delta(5683, 5438, 6816), t3.delta(5683000, 5438000, 6816000))
        self.assertIn("N/A", t3.ratio(0, 0))
        self.assertEqual(t3.delta(0, 0, 0), "N/A")

    def test_empty_gt_predictions_and_short_timeline(self):
        seq = fake_seq([], n_frames=2, gaps=())
        result = t3.analyze_pairs([(seq, copy.deepcopy(seq))], expected=(0, 0, 0))
        self.assertIn("N/A", t3.render_report(result))
        self.assertEqual(result["hist"][0][2], 2)

    def test_temporal_multitrack_errors_and_concentration(self):
        rows = [(f, 100 + track, 10 * track, 1, 20) for f in range(6) for track in range(3)]
        seq = fake_seq(rows, keep=[], n_frames=6, gaps=())
        result = t3.analyze_pairs([(seq, copy.deepcopy(seq))], expected=(18, 0, 0))
        hist = result["hist"][0]
        self.assertEqual(hist[5], 6)  # all six frames have 3–4 GT tracks in error
        self.assertEqual(hist[7:10], (3, 0, 3))
        conc = result["concentration"][0]
        self.assertEqual(conc[2:], (1, 6, 3, 18, 3, 18, 5, 15))
        self.assertEqual(sum(r[5] for r in result["time"] if r[1] == "v1"), 18)

    def test_error_types_and_deduplicated_tracks(self):
        seq = fake_seq([(0, 1, 0, 1, 20), (1, 1, 0, 1, 20), (2, 1, 0, 1, 20)], n_frames=3, gaps=())
        seq["preds"]["id"][-1] = 9000
        seq["preds"]["cls"][1] = 2
        seq["preds"]["box"][1, 6] = np.pi
        seq["preds"]["box"][1, 5] = 3  # h ignored by BEV matching
        events, erroneous, fp = t3.temporal_errors(seq, t3.match_all(seq))
        self.assertEqual({k: int(v.sum()) for k, v in events.items()},
                         dict(miss=0, fp=0, id_L=1, id_P=0, cls=1, yaw=1, size=1))
        self.assertEqual(erroneous.tolist(), [0, 1, 1])
        self.assertEqual(int(fp.sum()), 0)

    def test_pred_side_id_event_maps_to_gt_and_fp_is_separate(self):
        seq = fake_seq([(0, 1, 0, 1, 20), (1, 2, 0, 1, 20)], n_frames=2, gaps=())
        seq["preds"]["id"][:] = 500
        events, erroneous, _ = t3.temporal_errors(seq, t3.match_all(seq))
        self.assertEqual(int(events["id_P"].sum()), 1)
        self.assertEqual(erroneous.tolist(), [0, 1])
        seq["preds"]["box"][1, 0] = 100
        events, erroneous, fp = t3.temporal_errors(seq, t3.match_all(seq))
        self.assertEqual(int(events["fp"].sum()), 1)
        self.assertEqual(erroneous.tolist(), [0, 1])
        self.assertEqual(fp.tolist(), [0, 1])

    def test_utf8_template_sections_and_aggregate_output(self):
        report = t3.render_report(self.result())
        for heading in ("# Cắt lát — Nhóm NHOM47", "## Lát nào suy giảm nhiều nhất từ v1 sang v2?",
                        "## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?"):
            self.assertIn(heading, report)
        self.assertIn("ÍT MẪU", report)
        self.assertIn("Thiếu/không hợp lệ", report)
        self.assertIn("-25.0000", report)
        self.assertNotIn("predictions.csv", report)
        self.assertNotIn("L700", report)
        self.assertNotIn("[0, 5, 10", report)
        with tempfile.TemporaryDirectory(prefix="d28_synthetic_") as tmp:
            path = Path(tmp) / "report.md"
            path.write_text(report, encoding="utf-8")
            self.assertEqual(path.read_text(encoding="utf-8"), report)

    def test_main_failure_preserves_report_and_hides_input_exception(self):
        with tempfile.TemporaryDirectory(prefix="d28_synthetic_") as tmp:
            path = Path(tmp) / "slices.md"
            path.write_text("existing", encoding="utf-8")
            for failure in (ValueError("SENSITIVE_INPUT_SENTINEL"), None):
                with patch.object(t3, "SEQS", ["synthetic"]), patch.object(t3, "load_seq", side_effect=failure) as loader, contextlib.redirect_stdout(io.StringIO()) as stdout:
                    if failure is None:
                        loader.side_effect = [*self.pair()]
                    code = t3.main(["--out", str(path)])
                self.assertEqual(code, 1)
                self.assertEqual(path.read_text(encoding="utf-8"), "existing")
                self.assertNotIn("SENSITIVE_INPUT_SENTINEL", stdout.getvalue())

    def test_main_success_writes_utf8_aggregate_atomically(self):
        analyze = t3.analyze_pairs
        with tempfile.TemporaryDirectory(prefix="d28_synthetic_") as tmp:
            output = Path(tmp) / "slices.md"
            output.write_text("old", encoding="utf-8")
            with patch.object(t3, "SEQS", ["synthetic"]), patch.object(t3, "load_seq", side_effect=self.pair()) as loader, \
                    patch.object(t3, "analyze_pairs", side_effect=lambda pairs: analyze(pairs, expected=(8, 6, 4))), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(t3.main(["--pack", "SYNTHETIC_ONLY", "--out", str(output)]), 0)
            self.assertIn("# Cắt lát — Nhóm NHOM47", output.read_text(encoding="utf-8"))
            self.assertFalse(output.with_suffix(".md.tmp").exists())
            self.assertEqual([c.kwargs["v1"] for c in loader.call_args_list], [True, False])
            self.assertTrue(all(c.kwargs["pack"] == "SYNTHETIC_ONLY" for c in loader.call_args_list))

    def test_temporal_paired_recall_delta_and_sample_warning(self):
        report = t3.render_report(self.result())
        section = report.split("## Recall theo sequence và đoạn thời gian")[1].split("## Lỗi theo thời gian")[0]
        self.assertIn("Recall v1 TP/GT", section)
        self.assertIn("Recall v2 TP/GT", section)
        self.assertIn("Δ đpt", section)
        self.assertIn("100.0000% (4/4) | 50.0000% (2/4) | -50.0000 | ÍT MẪU", section)

    def test_official_loader_with_wholly_synthetic_csv_json(self):
        """Exercise actual CSV -> official load_seq -> match_all, only in temp dir."""
        with tempfile.TemporaryDirectory(prefix="d28_synthetic_") as tmp:
            root = Path(tmp)
            directory = root / "sequence_01"
            directory.mkdir()
            (directory / "ego.json").write_text(json.dumps({"timestamps_ms": [0, 100], "T": [None, [[1, 0, 0], [0, 1, 0]]]}), encoding="utf-8")
            header = ["frame", "timestamp", "track_id", "x", "y", "z", "l", "w", "h", "yaw", "cls"]
            row = [0, 0, 1, 0, 0, 0, 4, 2, 1.5, 0, 1]
            for name in ("labels.csv", "predictions.csv", "predictions_v1.csv"):
                pred = name != "labels.csv"
                columns = ["pred_id" if h == "track_id" else h for h in header] + ["score"] if pred else header
                with (directory / name).open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(columns)
                    writer.writerow(row + [0.8] if pred else row)
            (directory / "support.csv").write_text("src,frame,id,n_points,dist\nlabel,0,1,8,0\n", encoding="utf-8")
            # Never invoke find_pack's discovery logic, even in this integration test.
            with patch("evalkit.core.find_pack", return_value=root):
                v1 = t3.load_seq("sequence_01", pack=root, v1=True)
                v2 = t3.load_seq("sequence_01", pack=root, v1=False)
            result = t3.analyze_pairs([(v1, v2)], expected=(1, 1, 1))
            self.assertEqual(result["baseline"], (1, 1, 1))


if __name__ == "__main__":
    unittest.main()
