from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, Optional

@dataclass
class ChargePoint:
    id: str
    vendor: Optional[str] = None
    model: Optional[str] = None
    last_seen: datetime = field(default_factory=datetime.utcnow)
    status: str = "Unknown"

    def to_dict(self):
        return {
            "id": self.id,
            "vendor": self.vendor,
            "model": self.model,
            "last_seen": self.last_seen.isoformat(),
            "status": self.status
        }

charge_points: Dict[str, ChargePoint] = {}
