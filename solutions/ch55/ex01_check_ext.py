from werkzeug.utils import secure_filename


def is_safe_csv(raw_name: str) -> tuple[bool, str]:
    clean = secure_filename(raw_name)
    return clean.lower().endswith(".csv"), clean


if __name__ == "__main__":
    print(is_safe_csv("../sales Q1.csv"))
    print(is_safe_csv("script.sh"))
