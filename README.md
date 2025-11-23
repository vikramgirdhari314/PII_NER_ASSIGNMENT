This repository contains my submission for the PII Named Entity Recognition assignment. The project includes data generation, training, prediction, evaluation, and latency measurement.

Repository Structure

data/
→ Training, dev, and test jsonl files

out/
→ DistilBERT model (high accuracy version)

out_tiny/
→ Tiny model (used for latency requirement)

src/
→ Training, prediction, evaluation, and helper scripts

venv/
→ Virtual environment (not required for submission)

generate_data.py
→ Script that creates the synthetic STT-style dataset

requirements.txt
→ List of Python dependencies

README.md
→ Project documentation

Setup Instructions

Create a virtual environment:
python -m venv venv

Activate it:
.\venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt

Data Generation

To generate the train and dev files:
python generate_data.py
The files will be created inside the data/ folder.

Training

Tiny model (used for latency testing):
python src/train.py --model_name prajjwal1/bert-tiny --train data/train.jsonl --dev data/dev.jsonl --out_dir out_tiny

Larger model (for accuracy):
python src/train.py --model_name distilbert-base-uncased --train data/train.jsonl --dev data/dev.jsonl --out_dir out

Running Predictions

Example (dev set):
python src/predict.py --model_dir out_tiny --input data/dev.jsonl --output out_tiny/dev_pred.json

Evaluation

python src/eval_span_f1.py --gold data/dev.jsonl --pred out_tiny/dev_pred.json

This prints span-level precision, recall, and F1 scores.

Latency Test

python src/measure_latency.py --model_dir out_tiny --input data/dev.jsonl --runs 50

The tiny model achieves around 3–5 ms p95 latency.
