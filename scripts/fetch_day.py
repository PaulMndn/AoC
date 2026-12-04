from pathlib import Path
from datetime import datetime

YEAR = datetime.now().year
# YEAR = 2026
ROOT_FOLDER = Path(__file__).parent.parent
TEMPLATE_FOLDER = Path(__file__).parent / "templates"


def init_year(year_dir):
    year_dir.mkdir()
    (year_dir / "shared").mkdir(exist_ok=True)


def main():
    year_dir = ROOT_FOLDER / str(YEAR)
    if not year_dir.exists():
        init_year(year_dir)
    
    day_dir = year_dir / f'day{datetime.now().day:02}'
    if not day_dir.exists():
        TEMPLATE_FOLDER.copy(day_dir)


if __name__ == "__main__":
    main()
