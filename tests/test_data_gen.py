
from pathlib import Path

from src.matcher.data_gen import generate_data, save_jsonl


def test_seed_reproducibility(tmp_path):
    # Generate data twice using the same seed
    data1 = generate_data(seed=42)
    data2 = generate_data(seed=42)

    # Save both results into separate folders
    folder1 = tmp_path / "run1"
    folder2 = tmp_path / "run2"

    folder1.mkdir()
    folder2.mkdir()

    filenames = [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl"
    ]

    for index, records in enumerate(data1):
        save_jsonl(records, folder1 / filenames[index])

    for index, records in enumerate(data2):
        save_jsonl(records, folder2 / filenames[index])

    # Compare the actual file contents byte by byte
    for filename in filenames:
        file1 = (folder1 / filename).read_bytes()
        file2 = (folder2 / filename).read_bytes()

        assert file1 == file2


def test_dataset_counts():
    candidates, jobs, applications = generate_data(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200
