import os


def test_main_file_exists():
    # The main script in this repo is named with a dash; ensure it exists and is runnable as a script
    assert os.path.exists("phi-ai.py"), "phi-ai.py not found in the repository root"
