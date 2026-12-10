"""Generate fictitious multispectral recordings for the CPU demonstration."""

from pathlib import Path

import numpy as np
import pandas as pd


CHANNELS = (
    "LED_450_PD_445",
    "LED_470_PD_480",
    "LED_633_PD_630",
    "LED_660_PD_680",
    "LED_1050_PD_1050",
)


def create_inputs(run_dir: Path) -> None:
    raw_dir = run_dir / "Data" / "00-RAW" / "withIR"
    raw_dir.mkdir(parents=True)
    calibration_dir = run_dir / "BoardIncidentLight"
    calibration_dir.mkdir()
    pd.DataFrame([{name: 4.0 for name in CHANNELS}]).to_csv(
        calibration_dir / "17E.csv", index=False
    )

    rng = np.random.default_rng(2024)
    samples = np.arange(112)
    for subject in range(4):
        for visit in range(2):
            optical_signal = 1.2 + 0.18 * np.sin(samples / 12 + subject / 3)
            optical_signal += 0.01 * samples / len(samples)
            readings = {}
            for band, name in enumerate(CHANNELS):
                readings[name] = optical_signal * (1 + band * 0.17)
                readings[name] += 0.05 * np.cos(samples / (3 + band) + visit)
                readings[name] += rng.normal(0, 0.007, len(samples))
            relative_vo2 = 7 + 10 * optical_signal + 0.3 * visit
            relative_vo2 += rng.normal(0, 0.1, len(samples))
            pd.DataFrame(
                {
                    "TimeStamp": samples,
                    **readings,
                    "VO2 Abs": relative_vo2 * 0.07,
                    "VO2 Rel": relative_vo2,
                }
            ).to_csv(raw_dir / f"SYN{subject:02d}_V{visit + 1}.csv", index=False)
