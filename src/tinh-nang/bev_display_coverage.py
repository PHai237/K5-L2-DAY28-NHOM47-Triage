"""Check the observed extent of a BEV display, without judging source labels.

The browser decodes little-endian int16 XY into Float32Array. Displayed XY
counts must not be interpreted as point support inside the original 3D box.
These functions do not read files, render images, or change evaluation rules.
"""
import base64
import math
import numpy as np


def decode_xy_frame(encoded, scale_m=0.1):
    if not isinstance(encoded, str) or not math.isfinite(scale_m) or scale_m <= 0:
        raise ValueError('Invalid BEV encoding or scale')
    try:
        raw = base64.b64decode(encoded, validate=True)
    except (ValueError, TypeError) as error:
        raise ValueError('Invalid BEV base64') from error
    if len(raw) % 4:
        raise ValueError('Incomplete int16 XY pair')
    # Multiplication is in JS Number before assignment to Float32Array.
    return (np.frombuffer(raw, dtype='<i2').reshape(-1, 2).astype(float) * scale_m).astype(np.float32)


def box_min_radius(box):
    box = np.asarray(box, dtype=float)
    if box.shape != (7,) or not np.isfinite(box).all() or min(box[3:6]) <= 0:
        raise ValueError('Expected finite positive-size [x,y,z,l,w,h,yaw]')
    c, s = math.cos(box[6]), math.sin(box[6])
    # Rotate the sensor origin into the box coordinate system. Distance from
    # that point to the axis-aligned rectangle equals distance to the BEV box.
    local = np.array([-box[0]*c-box[1]*s, box[0]*s-box[1]*c])
    outside = np.maximum(np.abs(local)-box[3:5]/2, 0)
    return float(np.linalg.norm(outside))


def coverage_summary(points, box):
    points = np.asarray(points, dtype=float)
    if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
        raise ValueError('Expected finite N by 2 displayed XY')
    minimum = box_min_radius(box)
    maximum = float(np.linalg.norm(points, axis=1).max()) if len(points) else None
    return dict(displayed_count=len(points), box_min_radius_m=minimum,
                displayed_max_radius_m=maximum,
                outside_observed_extent=maximum is not None and minimum > maximum)
