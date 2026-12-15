"""Invented geometry/encodings only; no point files or real sample reads."""
import base64
import importlib.util
from pathlib import Path
import math
import unittest
import numpy as np

spec=importlib.util.spec_from_file_location('coverage',Path(__file__).resolve().parents[1]/'src/tinh-nang/bev_display_coverage.py')
coverage=importlib.util.module_from_spec(spec)
spec.loader.exec_module(coverage)


class DisplayCoverageTests(unittest.TestCase):
    def test_decode_little_endian_negative_and_scale(self):
        encoded=base64.b64encode(np.array([[12,-23],[100,200]],dtype='<i2').tobytes()).decode()
        np.testing.assert_array_equal(coverage.decode_xy_frame(encoded),np.array([[1.2,-2.3],[10,20]],dtype=np.float32))

    def test_decode_matches_browser_number_then_float32(self):
        encoded=base64.b64encode(np.array([[32767,-32768]],dtype='<i2').tobytes()).decode()
        expected=np.array([[32767*0.1234567,-32768*0.1234567]],dtype=np.float32)
        np.testing.assert_array_equal(coverage.decode_xy_frame(encoded,0.1234567),expected)

    def test_reject_invalid_base64(self):
        with self.assertRaises(ValueError):coverage.decode_xy_frame('not base64!')

    def test_reject_partial_xy(self):
        with self.assertRaises(ValueError):coverage.decode_xy_frame(base64.b64encode(b'\x01\x00').decode())

    def test_reject_invalid_scale(self):
        for scale in (0,-1,float('nan'),float('inf')):
            with self.subTest(scale=scale),self.assertRaises(ValueError):coverage.decode_xy_frame('',scale)

    def test_origin_inside_box(self):
        self.assertEqual(coverage.box_min_radius([0,0,0,2,4,1,.3]),0)

    def test_axis_aligned_distance_includes_edges_not_just_corners(self):
        self.assertAlmostEqual(coverage.box_min_radius([10,0,0,4,2,1,0]),8)

    def test_rotation_changes_distance_as_expected(self):
        self.assertAlmostEqual(coverage.box_min_radius([0,-58,0,10,2,1,math.pi/2]),53)

    def test_outside_observed_extent_is_not_a_missing_object_claim(self):
        result=coverage.coverage_summary([[0,0],[30,40]],[0,-58,0,10,2,1,math.pi/2])
        self.assertTrue(result['outside_observed_extent'])
        self.assertEqual(result['displayed_max_radius_m'],50)
        self.assertNotIn('root_cause',result)

    def test_empty_display_does_not_prove_a_coverage_radius(self):
        result=coverage.coverage_summary(np.empty((0,2)),[10,0,0,4,2,1,0])
        self.assertIsNone(result['displayed_max_radius_m'])
        self.assertFalse(result['outside_observed_extent'])

    def test_exact_boundary_not_outside(self):
        self.assertFalse(coverage.coverage_summary([[3,4]],[6,0,0,2,2,1,0])['outside_observed_extent'])

    def test_reject_invalid_geometry(self):
        for box in ([0]*7,[0,0,0,1,1,1,float('nan')],[1,2]):
            with self.subTest(box=box),self.assertRaises(ValueError):coverage.box_min_radius(box)
        with self.assertRaises(ValueError):coverage.coverage_summary([[float('inf'),0]],[1,2,0,1,1,1,0])


if __name__=='__main__':unittest.main()
