from pathlib import Path

import pandas as pd


TASK_DIR = Path("identify-zeros")
INPUT_DIR = TASK_DIR / Path("input")
OUTPUT_DIR = TASK_DIR / Path("output")


def compile_per_date_session_type_data(df: pd.DataFrame) -> pd.DataFrame:
    """Total attendance_count per (session_id, date), summed over grades."""
    dff = df.groupby(["session_id", "date"], as_index=False)["attendance_count"].sum()
    return dff


def keep_zero_days(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only session-days with a total attendance_count of 0."""
    return df[df["attendance_count"] == 0]


def attach_session_info(df: pd.DataFrame, sessions: pd.DataFrame) -> pd.DataFrame:
    """Add session_number, session_type, school_name from sessions.csv (exactly one match per session_id)."""
    missing = set(df["session_id"]) - set(sessions["session_id"])
    if missing:
        raise Exception(f"session_id not in sessions.csv: {sorted(missing)}")
    return df.merge(
        sessions[["session_id", "session_number", "session_type", "school_name"]],
        on="session_id",
        how="left",
        validate="many_to_one",
    )


def drop_grade_bands(df: pd.DataFrame) -> pd.DataFrame:
    """Strip a trailing grade band from school_name, e.g. "MLA TK-5" -> "MLA"."""
    df = df.copy()
    df["school_name"] = df["school_name"].str.replace(
        r" (TK-5|6-8|9-12)$", "", regex=True
    )
    return df


def to_output_layout(df: pd.DataFrame) -> pd.DataFrame:
    """Rename and order columns for the output CSV, sorted by session then date."""
    df = df.rename(
        columns={
            "session_id": "Session_id",
            "session_number": "Session_number",
            "date": "Date",
        }
    )
    df = df[["Session_id", "Session_number", "session_type", "school_name", "Date"]]
    return df.sort_values(["Session_id", "Date"])


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(INPUT_DIR / "attendance_by_grade.csv", dtype={"session_id": str})
    sessions = pd.read_csv(INPUT_DIR / "sessions.csv", dtype=str)

    df = compile_per_date_session_type_data(df)
    df = keep_zero_days(df)
    df = attach_session_info(df, sessions)
    df = drop_grade_bands(df)
    df = to_output_layout(df)

    df.to_csv(OUTPUT_DIR / "zero_attendance_days.csv", index=False)
    print(f"{len(df)} zero-attendance session-days written")


if __name__ == "__main__":
    main()
