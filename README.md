# LING3800-anaphor-agreement
LING 3800 Final Project: An Investigation into Qwen3.5-0.8B’s Ability to Implement Anaphor-Antecedent Agreement

This repository contains the dataset and code used for the experiments in "An Investigation into Qwen3.5-0.8B’s Ability to Implement Anaphor-Antecedent Agreement."

The only dependencies this code has are PyTorch's `torch` library and HuggingFace's `transformers` and `accelerate` libraries. None are needed to run `generate_pairs.py`, and all three are installed using the first cell in `evaluate_pairs.ipynb`.

Run `generate_pairs.py` using `python generate_pairs.py`, and run `evaluate_pairs.ipynb` by running all cells in order in Google Colab on a T4 GPU.