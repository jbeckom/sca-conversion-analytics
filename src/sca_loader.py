import pandas as pd
from pathlib import Path


def load_sca_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Load SCA export CSV and return a normalized DataFrame.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"SCA file not found: {file_path}")
    
    df = pd.read_csv(file_path, header=1)

    df.columns = [col.strip() for col in df.columns]

    return df


def inspect_sca_file(file_path: str | Path) -> None:
    """
    Print basic information about SCA export.
    """
    df = load_sca_csv(file_path)

    print(f"Loaded {len(df):,} SCA records")
    print("\nColumns:")
    for col in df.columns:
        print(f"- {col}")

    print("\nSample rows:")
    print(df.head())