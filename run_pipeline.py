from pathlib import Path
import subprocess
import sys
from datetime import datetime


# ============================================================
# UrbanCart Project
# Phase 5 – Reusable Pipeline
# ============================================================
#
# Purpose:
#   Run the complete Phase 1–4 analysis with one command,
#   then validate that the expected outputs were produced.
#
# Run:
#   python run_pipeline.py
#
# ============================================================


# ------------------------------------------------------------
# 1. Project paths
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

NOTEBOOK = PROJECT_ROOT / "notebooks" / "analysis.ipynb"

OUTPUT_NOTEBOOK = (
    PROJECT_ROOT
    / "notebooks"
    / "analysis_executed.ipynb"
)

RAW_DATA = PROJECT_ROOT / "data" / "raw"

PROCESSED_DATA = (
    PROJECT_ROOT
    / "data"
    / "processed"
)

FIGURES = (
    PROJECT_ROOT
    / "figures"
)


# ------------------------------------------------------------
# 2. Expected input files
# ------------------------------------------------------------

EXPECTED_RAW_FILES = [
    "ecommerce.db",
    "legacy_customers_export.csv",
    "product_catalog_2024.csv",
]


# ------------------------------------------------------------
# 3. Expected processed files
# ------------------------------------------------------------

EXPECTED_PROCESSED_FILES = [
    "clean_legacy_customers.csv",
    "clean_order_items.csv",
    "clean_orders.csv",
    "clean_products.csv",
]


# ------------------------------------------------------------
# 4. Expected figures
# ------------------------------------------------------------

EXPECTED_FIGURES = [
    "conversion_rate_device_country.png",
    "effective_margin_by_category.png",
    "effective_revenue_by_category.png",
    "monthly_revenue_trend.png",
    "projected_revenue_next_two_months.png",
    "purchase_frequency_by_rating.png",
    "revenue_by_rfm_segment.png",
    "top_5_stockout_risk.png",
    "top_customer_countries.png",
]


# ------------------------------------------------------------
# Utility functions
# ------------------------------------------------------------

def print_header(title):
    """Print a formatted section header."""

    print()
    print("=" * 70)
    print(title)
    print("=" * 70)


def check_required_path(path, description):
    """Check that a required file or folder exists."""

    if not path.exists():
        raise FileNotFoundError(
            f"{description} not found:\n{path}"
        )

    print(f"[OK] {description}: {path}")


def check_project_structure():
    """
    Verify that the project contains the files and folders
    required to run the reusable pipeline.
    """

    print_header(
        "PHASE 5 – REUSABLE PIPELINE"
    )

    print(
        "UrbanCart Analytics Pipeline"
    )

    print(
        f"Project root:\n{PROJECT_ROOT}"
    )

    print_header(
        "1. Checking Project Structure"
    )

    # Main folders/files
    check_required_path(
        NOTEBOOK,
        "Analysis notebook"
    )

    check_required_path(
        RAW_DATA,
        "Raw data folder"
    )

    check_required_path(
        PROCESSED_DATA,
        "Processed data folder"
    )

    check_required_path(
        FIGURES,
        "Figures folder"
    )

    # Raw input files
    print()
    print("Checking raw input files...")

    for filename in EXPECTED_RAW_FILES:

        path = RAW_DATA / filename

        check_required_path(
            path,
            f"Raw input: {filename}"
        )


def run_analysis_notebook():
    """
    Execute the complete Phase 1–4 analysis notebook.

    The notebook is executed from start to finish using
    Jupyter nbconvert. The executed copy is saved separately.
    """

    print_header(
        "2. Running Phases 1–4"
    )

    print(
        "Executing analysis.ipynb..."
    )

    print(
        "This step performs the complete analysis pipeline."
    )

    command = [
        sys.executable,
        "-m",
        "jupyter",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        str(NOTEBOOK),
        "--output",
        str(OUTPUT_NOTEBOOK),
        "--ExecutePreprocessor.timeout=-1",
    ]

    print()
    print("Command:")
    print(" ".join(command))

    start_time = datetime.now()

    result = subprocess.run(
        command,
        cwd=PROJECT_ROOT
    )

    end_time = datetime.now()

    duration = end_time - start_time

    print()
    print(
        f"Execution time: {duration}"
    )

    if result.returncode != 0:

        raise RuntimeError(
            "The analysis notebook failed to execute.\n"
            "Check the notebook traceback above."
        )

    print(
        "[OK] analysis.ipynb executed successfully"
    )


def validate_executed_notebook():
    """
    Confirm that the executed notebook was created.
    """

    print_header(
        "3. Validating Executed Notebook"
    )

    check_required_path(
        OUTPUT_NOTEBOOK,
        "Executed notebook"
    )

    size = OUTPUT_NOTEBOOK.stat().st_size

    if size == 0:

        raise RuntimeError(
            "The executed notebook exists but is empty."
        )

    print(
        f"[OK] Executed notebook size: "
        f"{size:,} bytes"
    )


def validate_processed_data():
    """
    Confirm that all expected processed CSV files
    were generated.
    """

    print_header(
        "4. Validating Processed Data"
    )

    missing_files = []

    for filename in EXPECTED_PROCESSED_FILES:

        path = PROCESSED_DATA / filename

        if path.exists():

            size = path.stat().st_size

            print(
                f"[OK] {filename} "
                f"({size:,} bytes)"
            )

        else:

            missing_files.append(filename)

            print(
                f"[MISSING] {filename}"
            )

    if missing_files:

        raise RuntimeError(
            "The following processed files were not generated:\n"
            + "\n".join(
                f"  - {filename}"
                for filename in missing_files
            )
        )

    print()
    print(
        f"[OK] {len(EXPECTED_PROCESSED_FILES)} "
        "processed data files verified."
    )


def validate_figures():
    """
    Confirm that all expected analysis figures
    were generated.
    """

    print_header(
        "5. Validating Figures"
    )

    missing_figures = []

    for filename in EXPECTED_FIGURES:

        path = FIGURES / filename

        if path.exists():

            size = path.stat().st_size

            print(
                f"[OK] {filename} "
                f"({size:,} bytes)"
            )

        else:

            missing_figures.append(filename)

            print(
                f"[MISSING] {filename}"
            )

    if missing_figures:

        raise RuntimeError(
            "The following figures were not generated:\n"
            + "\n".join(
                f"  - {filename}"
                for filename in missing_figures
            )
        )

    print()
    print(
        f"[OK] {len(EXPECTED_FIGURES)} "
        "figures verified."
    )


def show_final_results():
    """
    Display a concise summary of all pipeline outputs.
    """

    print_header(
        "6. Pipeline Results"
    )

    print(
        "Project root:"
    )
    print(
        f"  {PROJECT_ROOT}"
    )

    print()

    print(
        "Raw data:"
    )
    print(
        f"  {RAW_DATA}"
    )

    print()

    print(
        "Processed data:"
    )
    print(
        f"  {PROCESSED_DATA}"
    )

    print()

    print(
        "Figures:"
    )
    print(
        f"  {FIGURES}"
    )

    print()

    print(
        "Executed notebook:"
    )
    print(
        f"  {OUTPUT_NOTEBOOK}"
    )

    print()

    print(
        "Processed files verified:"
    )
    print(
        f"  {len(EXPECTED_PROCESSED_FILES)}"
    )

    print()

    print(
        "Figures verified:"
    )
    print(
        f"  {len(EXPECTED_FIGURES)}"
    )


# ------------------------------------------------------------
# Main pipeline
# ------------------------------------------------------------

def main():

    pipeline_start = datetime.now()

    try:

        # Phase 5 – Step 1
        check_project_structure()

        # Phase 5 – Step 2
        run_analysis_notebook()

        # Phase 5 – Step 3
        validate_executed_notebook()

        # Phase 5 – Step 4
        validate_processed_data()

        # Phase 5 – Step 5
        validate_figures()

        # Phase 5 – Step 6
        show_final_results()

        pipeline_end = datetime.now()

        duration = pipeline_end - pipeline_start

        print_header(
            "PHASE 5 COMPLETED SUCCESSFULLY"
        )

        print(
            "All Phase 1–4 analysis steps were executed."
        )

        print(
            "All expected processed data files were verified."
        )

        print(
            "All expected figures were verified."
        )

        print(
            "The executed notebook was successfully created."
        )

        print()
        print(
            f"Total pipeline runtime: {duration}"
        )

        print()
        print(
            "PIPELINE COMPLETED SUCCESSFULLY"
        )

    except Exception as error:

        print_header(
            "PIPELINE FAILED"
        )

        print(
            "The reusable pipeline stopped because:"
        )

        print()
        print(
            str(error)
        )

        print()
        print(
            "No success status was reported because "
            "one or more pipeline checks failed."
        )

        sys.exit(1)


# ------------------------------------------------------------
# Entry point
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
    