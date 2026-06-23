# ML Core Architecture

This project provides a modular, config-driven machine learning pipeline to iterate fast and swap models easily.

## Structure

- `config/`: Contains YAML configuration files.
- `src/data/`: Modules for reading and splitting data.
- `src/features/`: Modules for feature engineering.
- `src/model/`: Model definition pipelines.
- `src/evaluate/`: Evaluation metrics.
- `src/harness.py`: The main entrypoint that wires everything together.

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the pipeline:
   ```bash
   python src/harness.py --config config/config.yaml
   ```

## Adding a New Model (Model B)

To add a new model without modifying the existing architecture:
1. Update `config/config.yaml` to change `baseline_type` or add a new config file.
2. In `src/model/baseline.py` (or a new module like `src/model/model_b.py`), add the initialization of your new model and wire it into the `Pipeline`.
3. If using a new module, update the import in `src/harness.py` to point to `get_model_pipeline` from `src.model.model_b`.
4. Run `src/harness.py` with your config. The evaluation, feature engineering, and data splits will remain completely consistent!
