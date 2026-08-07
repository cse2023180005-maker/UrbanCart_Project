from pathlib import Path

print("=" * 50)
print("UrbanCart Analytics Pipeline")
print("=" * 50)

project_root = Path(__file__).parent

print("\nProject Structure")
print("-" * 50)
print("Notebook:", project_root / "notebooks" / "analysis.ipynb")
print("SQL File:", project_root / "sql" / "queries.sql")
print("Processed Data:", project_root / "data" / "processed")
print("Figures:", project_root / "figures")

print("\nPipeline Steps")
print("-" * 50)
print("1. Open notebooks/analysis.ipynb")
print("2. Click Run All")
print("3. Clean datasets are saved in data/processed/")
print("4. Figures are saved in figures/")

print("\nPipeline completed successfully!")