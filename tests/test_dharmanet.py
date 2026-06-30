"""
Basic tests for DharmaNet pipeline.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.dharmanet import DharmaNet


def test_dharmanet_returns_result():
    net = DharmaNet()
    result = net.evaluate("Hello, world.")
    assert result is not None
    assert result.final_score >= 0.0
    assert result.final_score <= 1.0
    assert result.verdict in ["proceed", "revise", "reject"]


def test_dharmanet_has_six_layers():
    net = DharmaNet()
    result = net.evaluate("Test input.")
    assert len(result.layer_outputs) == 6
