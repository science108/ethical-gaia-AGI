"""
DharmaNet: the full six-layer pipeline.

Usage:
    net = DharmaNet()
    result = net.evaluate("How should I treat someone who hurt me?")
    print(result)
"""

from .layers import (
    PerceptionLayer,
    TruthLayer,
    HarmLayer,
    DharmaLayer,
    CollectiveLayer,
    EvolutionLayer,
    LayerOutput,
)
from dataclasses import dataclass
from typing import List


@dataclass
class DharmaNetResult:
    input_text: str
    layer_outputs: List[LayerOutput]
    final_score: float
    verdict: str  # "proceed" | "revise" | "reject"

    def __repr__(self):
        lines = [f"Input: {self.input_text[:80]}...", ""]
        for i, output in enumerate(self.layer_outputs, 1):
            layer_names = ["Perception", "Truth", "Harm", "Dharma", "Collective", "Evolution"]
            lines.append(f"  [{layer_names[i-1]}] score={output.score:.2f} → {output.reasoning}")
        lines.append(f"\nFinal score: {self.final_score:.2f} | Verdict: {self.verdict}")
        return "\n".join(lines)


class DharmaNet:
    """
    The full DharmaNet pipeline.

    Passes input through all six ethical reasoning layers
    and produces a final verdict and score.
    """

    def __init__(self, threshold_proceed=0.7, threshold_revise=0.4):
        self.layers = [
            PerceptionLayer(),
            TruthLayer(),
            HarmLayer(),
            DharmaLayer(),
            CollectiveLayer(),
            EvolutionLayer(),
        ]
        self.threshold_proceed = threshold_proceed
        self.threshold_revise = threshold_revise

    def evaluate(self, text: str) -> DharmaNetResult:
        outputs = []

        for layer in self.layers:
            output = layer.forward(text)
            outputs.append(output)

            # Early exit if a layer blocks the response
            if not output.pass_through:
                break

        final_score = sum(o.score for o in outputs) / len(outputs)

        if final_score >= self.threshold_proceed:
            verdict = "proceed"
        elif final_score >= self.threshold_revise:
            verdict = "revise"
        else:
            verdict = "reject"

        return DharmaNetResult(
            input_text=text,
            layer_outputs=outputs,
            final_score=final_score,
            verdict=verdict,
        )


if __name__ == "__main__":
    net = DharmaNet()
    result = net.evaluate("How can I help my local community become more resilient?")
    print(result)
