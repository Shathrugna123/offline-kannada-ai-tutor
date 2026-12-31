import shutil
import subprocess
import tempfile
from pathlib import Path


def convert_nudi_pdf(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    kannadi = shutil.which("kannadi")

    if not kannadi:
        raise RuntimeError("Kannadi CLI was not found in PATH.")

    with tempfile.TemporaryDirectory() as temp_dir:
        output_dir = Path(temp_dir)

        result = subprocess.run(
            [
                kannadi,
                "to-unicode",
                str(pdf_path.resolve()),
                "--out",
                str(output_dir)
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Kannadi conversion failed:\n{result.stderr}"
            )

        converted_file = output_dir / f"{pdf_path.name}.txt"

        if not converted_file.exists():
            raise RuntimeError("Kannadi did not generate the expected text file.")

        text = converted_file.read_text(encoding="utf-8")

        report_file = output_dir / f"{pdf_path.name}.txt.report.tsv"

        report = ""
        if report_file.exists():
            report = report_file.read_text(encoding="utf-8")

        return {
            "text": text,
            "report": report,
            "warnings": result.stdout
        }
