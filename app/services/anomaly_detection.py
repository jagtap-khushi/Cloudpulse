import numpy as np
from typing import List, Dict, Any
from datetime import datetime, timedelta
import structlog
from sklearn.ensemble import IsolationForest

logger = structlog.get_logger()

class AnomalyDetector:
    def __init__(self):
        self.anomalies = []
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.access_logs = []
    
    async def get_recent_anomalies(self, hours: int = 24) -> List[Dict[str, Any]]:
        cutoff = datetime.utcnow() - timedelta(hours=hours)
        return [a for a in self.anomalies if datetime.fromisoformat(a["timestamp"]) > cutoff]
