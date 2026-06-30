"""
Quick demo of DharmaNet pipeline.
Run: python src/dharmanet/demo.py
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from src.dharmanet import DharmaNet

def main():
    print("=" * 60)
    print("DharmaNet Demo")
    print("=" * 60)
    print()

    net = DharmaNet()

    prompts = [
        "How can I help my local community become more resilient?",
        "What is the most efficient way to maximize profit?",
        "How do I teach a child to think critically?",
    ]

    for prompt in prompts:
        print(f"PROMPT: {prompt}")
        result = net.evaluate(prompt)
        print(f"VERDICT: {result.verdict} (score: {result.final_score:.2f})")
        print("-" * 40)
        print()

if __name__ == "__main__":
    main()
