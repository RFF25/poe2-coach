"""Which character the Advisor follows. Shared by the dashboard and the live planner."""
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DATA = Path(os.getenv('ADVISOR_DATA', ROOT / '.advisor'))
# PoE2 character names are letters, digits and underscores. Anything else is ignored,
# so the name is always safe to use as a file name and an environment value.
NAME = re.compile(r'[A-Za-z0-9_]{1,40}')

def character():
    """ADVISOR_CHARACTER, then the first line of .advisor/character.txt. Empty when neither is set."""
    name = os.getenv('ADVISOR_CHARACTER', '').strip()
    if not name:
        try:
            name = (DATA / 'character.txt').read_text(encoding='utf-8-sig').strip().splitlines()[0].strip()
        except (OSError, IndexError):
            name = ''
    return name if NAME.fullmatch(name) else ''
