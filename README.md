# VO2ptic

Wearable Oxygen Consumption (VO2) Monitoring based on Multispectral Optical Sensing

This repository demonstrates wearable oxygen consumption estimation from multispectral optical signals. The demo preprocesses the signals, fits an SVR baseline, and uses the Resformer module to refine the estimates over overlapping time windows. Each evaluation fold holds out one synthetic subject.

## Run the notebook

Use a Python 3.10 environment. Install the dependencies from the repository root, then open the notebook in Jupyter or another notebook editor and run all cells with that environment.

```sh
python -m pip install -r requirements.txt
```

[Open the pipeline notebook](Pipeline.ipynb)

Each run generates eight synthetic visits for four fictitious subjects and creates a new directory under `runs/`. The notebook produces per-visit predictions for both models and a summary of MAE, MSE, and R². To keep the example practical on a CPU, it runs one baseline and trains Resformer for two epochs per fold.

## Scope

The notebook retains the active optical preprocessing and time-window modeling steps of the research workflow. It uses generated optical readings, reference values, and calibration inputs. Its metrics show that the pipeline runs on those inputs. The full research benchmark used a separate, filtered experimental dataset and additional estimator configurations.

## License

The original code in this repository is available under the [MIT License](LICENSE).
