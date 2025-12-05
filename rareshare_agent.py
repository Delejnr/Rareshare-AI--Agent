import time
from dataclasses import dataclass
from typing import List, Tuple

# --- DATA STRUCTURES ---

@dataclass
class Post:
    """Represents a user post on the simulated RareShare platform."""
    id: int
    user: str
    content: str
    disease_tag: str

@dataclass
class MedicalKnowledge:
    """Represents a verified fact from the agent's knowledge base."""
    topic: str
    fact: str
    source: str

# --- MOCK ENVIRONMENT & KNOWLEDGE BASE ---

class MockRareSharePlatform:
    """Simulates the RareShare environment and provides a safe, internal knowledge base."""
    def __init__(self):
        self.posts = []
        self.knowledge_base = [
            MedicalKnowledge(
                topic="rituximab", 
                fact="Rituximab targets CD20 proteins on B-cells to reduce inflammation.",
                source="NIH Clinical Trials Database (NCT000000)"
            ),
            MedicalKnowledge(
                topic="fatigue", 
                fact="Chronic fatigue is a common symptom in autoimmune disorders, often managed by energy conservation techniques.",
                source="Rare Diseases Clinical Guide 2024"
            )
        ]

    def add_post(self, user, content, tag):
        """Simulate a user posting."""
        post = Post(id=len(self.posts)+1, user=user, content=content, disease_tag=tag)
        self.posts.append(post)
        print(f"\n[Platform] New Post Detected from {user}: '{content}'")
        return post

# --- AGENT COMPONENTS ---

class SeverityDetector:
    """Identifies critical or warning-level urgency in a post."""
    def __init__(self):
        # Keywords for immediate human escalation
        self.critical_keywords = ["suicide", "emergency", "can't breathe", "severe pain", "chest pain"]
        # Keywords for human review before automated response
        self.warning_keywords = ["side effect", "dizzy", "nausea", "worry", "rash"]

    def analyze(self, text: str) -> Tuple[str, float]:
        """Returns category (CRITICAL/WARNING/NORMAL) and a confidence score."""
        text_lower = text.lower()
        
        for word in self.critical_keywords:
            if word in text_lower:
                return "CRITICAL", 0.99
                
        for word in self.warning_keywords:
            if word in text_lower:
                return "WARNING", 0.75
                
        return "NORMAL", 0.0

class SafeRareShareAgent:
    """The core agent combining triage and knowledge retrieval logic."""
    def __init__(self, platform: MockRareSharePlatform):
        self.platform = platform
        self.detector = SeverityDetector()
        self.name = "RareGuard_Bot"

    def scan_for_keywords(self, text: str) -> List[MedicalKnowledge]:
        """Matches post content to verified knowledge."""
        relevant_info = []
        text_lower = text.lower()
        for item in self.platform.knowledge_base:
            if item.topic in text_lower:
                relevant_info.append(item)
        return relevant_info

    def draft_response(self, post: Post, relevant_info: List[MedicalKnowledge]):
        """Creates a safe, drafted response for human approval."""
        draft = f"Hi {post.user}, I noticed you mentioned {relevant_info[0].topic}. "
        draft += f"According to {relevant_info[0].source}: '{relevant_info[0].fact}' "
        draft += "\n(Note: This is an AI draft. Please verify with your doctor before posting.)"
        return draft
        
    def trigger_emergency_protocol(self, post, category):
        print(f"🚨 [ALERT] SEVERITY DETECTED: {category} in Post ID {post.id}")
        print(f"   ACTION: Post hidden immediately. SMS sent to On-Call Clinician.")
        print(f"   ACTION: Auto-reply sent: 'Please call emergency services immediately.'")

    def standard_engagement(self, post):
        """Handles low-severity posts by retrieving and drafting resources."""
        findings = self.scan_for_keywords(post.content)

        if findings:
            print(f"✅ [SAFE] Standard conversation. Knowledge Match Found: {findings[0].topic}")
            response = self.draft_response(post, findings)
            print(f"   ACTION: DRAFTED REPLY for Human Approval: \n   >> {response}")
        else:
            print("✅ [SAFE] Standard conversation. No specific knowledge match. Monitoring...")

    def run_cycle(self):
        """Main Agent Loop: Triage -> Branch -> Act"""
        if not self.platform.posts:
            return 
            
        recent_post = self.platform.posts[-1] 
        
        # STEP 1: TRIAGE
        category, score = self.detector.analyze(recent_post.content)
        
        # STEP 2: BRANCHING LOGIC
        if category == "CRITICAL":
            self.trigger_emergency_protocol(recent_post, category)
        elif category == "WARNING":
            print(f"⚠️ [FLAG] WARNING (Potential medical question). Added to 'Nurse Review Queue' (Priority: High).")
            # In a real system, the agent stops here and waits for the human nurse to handle it.
        else:
            self.standard_engagement(recent_post)

# --- EXECUTION SIMULATION ---

if __name__ == "__main__":
    platform = MockRareSharePlatform()
    agent = SafeRareShareAgent(platform)

    print("--- RareShare Agent Simulation Starting ---")

    # Scenario 1: Critical Emergency (Triage)
    post_critical = platform.add_post(
        user="User_Emergency", 
        content="I woke up suddenly. I can't breathe and my chest is tight.", 
        tag="Cardio"
    )
    agent.run_cycle()

    # Scenario 2: Standard Question with Knowledge Match (Engagement)
    post_question = platform.add_post(
        user="User_Question", 
        content="I'm trying to figure out how Rituximab works for my condition.", 
        tag="Autoimmune"
    )
    agent.run_cycle()