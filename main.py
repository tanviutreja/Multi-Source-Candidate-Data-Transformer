import os
import typer
import orjson

from extractors.ats_extractor import extract_ats
from extractors.resume_extractor import extract_resume
from merger.merge import merge_candidates
from projection.projector import project_candidate
from validator.validator import validate_candidate

app = typer.Typer(help="Candidate Data Transformation Pipeline")


@app.command()
def run(
    ats: str = typer.Option(..., help="Path to ATS JSON"),
    resume: str = typer.Option(..., help="Path to Resume TXT"),
    config: str = typer.Option(..., help="Projection configuration"),
    output: str = typer.Option(
        "output/result.json",
        help="Output JSON file"
    ),
):
    print("=" * 60)
    print("Candidate Data Transformation Pipeline")
    print("=" * 60)

    # Extract
    print("\n[1] Reading ATS...")
    ats_candidate = extract_ats(ats)
    print("✓ ATS Loaded")

    print("\n[2] Reading Resume...")
    resume_candidate = extract_resume(resume)
    print("✓ Resume Loaded")

    # Merge
    print("\n[3] Merging Candidate Profiles...")
    candidate = merge_candidates(
        ats_candidate,
        resume_candidate
    )
    print("✓ Merge Complete")

    # Validate
    print("\n[4] Validating Candidate...")

    errors = validate_candidate(candidate)

    if errors:
        print("\nValidation Errors")

        for error in errors:
            print(f"- {error}")

        raise typer.Exit(code=1)

    print("✓ Validation Successful")

    # Projection
    print("\n[5] Applying Projection...")

    projected = project_candidate(
        candidate,
        config
    )

    print("✓ Projection Complete")

    os.makedirs(os.path.dirname(output), exist_ok=True)

    with open(output, "wb") as f:
        f.write(
            orjson.dumps(
                projected,
                option=orjson.OPT_INDENT_2
            )
        )

    print(f"\n✓ Output saved to {output}")

    print("\nPipeline Completed Successfully!")


if __name__ == "__main__":
    app()