# app/utils.py
from pathlib import Path
from datetime import datetime
import json

LOG_PATH = Path("logs/activity.log")
SECURITY_SCORE_PATH = Path("logs/security_scores.json")

def init_log():
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.touch(exist_ok=True)
    SECURITY_SCORE_PATH.touch(exist_ok=True)

def log(msg: str):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} {msg}\n")

class SecurityScorer:
    """Track signature mismatches and compute security scores per user"""
    
    def __init__(self, score_file: Path = SECURITY_SCORE_PATH):
        self.score_file = Path(score_file)
        self.scores = self._load_scores()
    
    def _load_scores(self) -> dict:
        if self.score_file.exists():
            try:
                return json.loads(self.score_file.read_text())
            except:
                return {}
        return {}
    
    def _save_scores(self):
        self.score_file.write_text(json.dumps(self.scores, indent=2))
    
    def record_mismatch(self, username: str):
        """Record a signature mismatch for a user"""
        if username not in self.scores:
            self.scores[username] = {"mismatches": 0, "total_messages": 0}
        self.scores[username]["mismatches"] += 1
        self.scores[username]["total_messages"] += 1
        self._save_scores()
    
    def record_valid(self, username: str):
        """Record a valid signature for a user"""
        if username not in self.scores:
            self.scores[username] = {"mismatches": 0, "total_messages": 0}
        self.scores[username]["total_messages"] += 1
        self._save_scores()
    
    def get_score(self, username: str) -> float:
        """Get security score (0-100, higher is better)"""
        if username not in self.scores or self.scores[username]["total_messages"] == 0:
            return 100.0
        user_data = self.scores[username]
        valid = user_data["total_messages"] - user_data["mismatches"]
        return (valid / user_data["total_messages"]) * 100
    
    def get_all_scores(self) -> dict:
        """Get scores for all tracked users"""
        result = {}
        for username in self.scores:
            result[username] = {
                "score": self.get_score(username),
                "mismatches": self.scores[username]["mismatches"],
                "total_messages": self.scores[username]["total_messages"]
            }
        return result