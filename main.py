"""A tiny robot baker, dusted in flour, presenting its lopsided loaf.

The picture lives beside this file as robot.png (1024 by 1024).
This program's whole job is to hand that exact picture to the
judge, byte for byte, identically on every run.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "robot.png"


def present_the_loaf() -> None:
    stage = Path("/output")
    stage.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, stage / "entry.png")


if __name__ == "__main__":
    present_the_loaf()
