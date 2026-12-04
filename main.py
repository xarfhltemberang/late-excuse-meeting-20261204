import os
from pathlib import Path

LINE = "Sorry I'm late — I rehearsed arriving early so convincingly in my head that I needed a minute to recover from the performance."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
