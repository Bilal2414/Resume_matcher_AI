
import json
import random
from pathlib import Path
from datetime import datetime, timedelta, timezone


def generate_data(seed=42):
    rng = random.Random(seed)

    cities = ["Peshawar", "Islamabad", "Lahore", "Karachi", "Swabi"]
    skills = [
        "Python", "python ", "PYTHON",
        "Machine Learning", "SQL",
        "React", "Node.js", "NodeJS",
        "FastAPI", "Java", "Excel", "NLP"
    ]

    job_titles = [
        "Python Developer",
        "Machine Learning Engineer",
        "Frontend Developer",
        "Backend Developer",
        "Data Analyst",
        "AI Engineer"
    ]

    candidates = []

    for i in range(300):
        years = rng.choices(
            [0, 1, 2, 3, 4, 5],
            weights=[30, 20, 18, 14, 10, 8]
        )[0]

        candidate_skills = rng.sample(
            skills, rng.randint(1, 6)
        )

        candidates.append({
            "candidate_id": f"C{i + 1:03}",
            "city": rng.choice(cities),
            "years_exp": years,
            "raw_skills": candidate_skills,
            "resume_text": (
                f"Candidate with {years} years of experience. "
                f"Skills: {', '.join(candidate_skills)}"
            )
        })

    jobs = []

    for i in range(60):
        required = rng.sample(skills, 3)
        preferred = rng.sample(
            [s for s in skills if s not in required],
            2
        )

        jobs.append({
            "job_id": f"J{i + 1:03}",
            "title": rng.choice(job_titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                datetime(2026, 6, 1, tzinfo=timezone.utc)
                + timedelta(days=rng.randint(0, 179))
            ).isoformat()
        })

    applications = []
    start_date = datetime(2026, 6, 1, tzinfo=timezone.utc)

    pairs = [
        (candidate["candidate_id"], job["job_id"])
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(pairs, 1200)

    for candidate_id, job_id in selected_pairs:
        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": (
                start_date + timedelta(
                    days=rng.randint(0, 179)
                )
            ).isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    return candidates, jobs, applications


def save_jsonl(records, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for record in records:
            file.write(
                json.dumps(record, ensure_ascii=False) + "\n"
            )


if __name__ == "__main__":
    output_dir = Path("data/synthetic")
    output_dir.mkdir(parents=True, exist_ok=True)

    candidates, jobs, applications = generate_data(seed=42)

    save_jsonl(candidates, output_dir / "candidates.jsonl")
    save_jsonl(jobs, output_dir / "jobs.jsonl")
    save_jsonl(applications, output_dir / "applications.jsonl")

    print("Synthetic data generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")
