# How Much History Is Enough? Calibrating LLM Story Point Estimates for Cold-Start Agile Projects

Replication package for a study of how the reliability of LLM story point intervals changes as a project accumulates history.

## Contents
- `llm_story_point_calibration.ipynb` – the full analysis notebook (Google Colab): data preparation, baselines, LLM runs, interval construction, statistics and validation checks.
- `results/` – all outputs used in the paper, including the raw LLM samples for every checkpoint (`results/llm/`).
- `figures/` – the paper's figures and the script that regenerates them (`make_figures.py`).
- `requirements.txt` – Python packages used.

## Data
The 16-project story point dataset of Choetkiertikul et al. (2019), as distributed in the GPT2SP repository: https://github.com/SPGenieDEV/GPT2-SP. The notebook downloads it automatically.

## Setup
- Model: Qwen2.5-7B-Instruct, 4-bit NF4 quantization, 5 samples per story at temperature 1.0.
- Hardware: one NVIDIA T4 GPU (free Google Colab); the full run takes about 7 GPU hours (4,080 model calls).
- Sections 1–2 of the notebook run on CPU; Section 3 onward needs a GPU.
- Results are saved after each project and checkpoint, so an interrupted run resumes where it stopped.
- To rerun, change the `OUT` path in the setup cell to a folder in your own Google Drive.

## Reproducing the analysis without a GPU
Every interval, table and statistic in the paper can be rebuilt from the saved files in `results/llm/` by running Sections 5–6 of the notebook on a CPU runtime.
