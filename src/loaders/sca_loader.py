import pandas as pd
from pathlib import Path
from src.models import Agreement, ValidationIssue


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


def load_agreements(
    file_path: str | Path,
    validation_issues: list[ValidationIssue] | None = None,
) -> list[Agreement]:
    df = load_sca_csv(file_path)

    agreements: list[Agreement] = []
    collected_validation_issues: list[ValidationIssue] = []
    seen_agreement_ids: set[int] = set()
    skipped_canceled = 0

    for index, row in df.iterrows():
        agreement = Agreement.from_csv(row.to_dict())
        row_number = index + 3

        if agreement.is_canceled:
            skipped_canceled += 1
            continue

        errors = agreement.validate()

        if errors:
            collected_validation_issues.append(
                ValidationIssue(
                    source_file=Path(file_path).name,
                    row_number=row_number,
                    agreement_id=agreement.agreement_id,
                    customer_id=agreement.customer_id,
                    errors=errors,
                    issue_code="INVALID AGREEMENT",
                )
            )
            continue

        if agreement.agreement_id in seen_agreement_ids:
            collected_validation_issues.append(
                ValidationIssue(
                    source_file=Path(file_path).name,
                    row_number=row_number,
                    agreement_id=agreement.agreement_id,
                    customer_id=agreement.customer_id,
                    errors=["Duplicate agreement ID in source file"],
                    issue_code="DUPLICATE_AGREEMENT_ID",
                )
            )
            continue

        seen_agreement_ids.add(agreement.agreement_id)
        agreements.append(agreement)

    if validation_issues is not None:
        validation_issues.extend(collected_validation_issues)

    if skipped_canceled:
        print(f"Skipped {skipped_canceled:,} canceled agreement rows")

    if collected_validation_issues:
        print(f"Skipped {len(collected_validation_issues):,} invalid or duplicate agreement rows")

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