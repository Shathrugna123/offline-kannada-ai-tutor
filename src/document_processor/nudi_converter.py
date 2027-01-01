import shutil
import subprocess
import tempfile

from pathlib import Path


def convert_nudi_pdf(pdf_path, report_output_path=None):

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
            raise RuntimeError(
                "Kannadi did not generate the expected text file."
            )

        text = converted_file.read_text(encoding="utf-8")

        report_file = output_dir / f"{pdf_path.name}.txt.report.tsv"

        report = ""

        if report_file.exists():
            report = report_file.read_text(encoding="utf-8")

        saved_report_path = None

        if report.strip():

            if report_output_path is None:
                report_output_path = (
                    Path("data/processed/reports")
                    / f"{pdf_path.stem}_conversion_report.tsv"
                )

            saved_report_path = Path(report_output_path)

            saved_report_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            saved_report_path.write_text(
                report,
                encoding="utf-8"
            )

            print("Kannadi conversion report saved:", saved_report_path)

        return {
            "text": text,
            "report": report,
            "report_path": (
                str(saved_report_path)
                if saved_report_path else None
            ),
            "warnings": result.stdout
        }
