from dataclasses import dataclass
from typing import Any, Dict, List, Optional

@dataclass
class DocChunk:
    embed: Optional[List[float]]
    doc_id: str
    chunk_id: str
    text: str
    metadata: Dict[str, Any]

