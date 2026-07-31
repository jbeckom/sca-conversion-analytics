import pandas as pd
from pathlib import Path
from src.models import Agreement


def load_sca_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Load SCA export CSV and return a normalized DataFrame.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"SCA file not found: {file_path}")
    
    df = pd.read_csv(file_path, header=1)
    df.columns = df.columns.str.strip().str.replace("\n", " ", regex=False)

    return df


def load_agreements(file_path: str | Path) -> list[Agreement]:
    df = load_sca_csv(file_path)

    agreements = []
    invalid_rows = []
    skipped_canceled = 0

    for index, row in df.iterrows():
        agreement = Agreement.from_csv(row.to_dict())

        if agreement.is_canceled:
            skipped_canceled += 1
            continue

        errors = agreement.validate()

        if errors:
            invalid_rows.append({
                "row_number": index + 3,
                "agreement_id": agreement.agreement_id,
                "customer_id": agreement.customer_id,
                "status": agreement.status,
                "errors": "; ".join(errors)
            })
            continue

        agreements.append(agreement)

    if skipped_canceled:
        print(f"Skipped {skipped_canceled:,} canceled agreement rows")

    if invalid_rows:
        print(f"Skipped {len(invalid_rows):,} invalid agreement rows")

    return agreements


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