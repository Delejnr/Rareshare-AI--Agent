#By Bamidele Eribo
# RareShare Agentic Prototype (Human-in-the-Loop AI)

This project is a Python prototype for an "agentic agent" designed to assist the rare disease community on platforms like RareShare. Due to the sensitive nature of patient data, this agent operates as a **Human-in-the-Loop (HITL)** system.

## 🌟 Core Purpose

The agent's primary function is **safety-focused triage and knowledge retrieval**:

1.  **Triage:** Immediately detect posts containing critical medical emergencies (e.g., "can't breathe," "severe pain") and escalate them to human clinicians.
2.  **Knowledge Retrieval:** For non-urgent posts, match keywords to a verified medical knowledge base and draft a resource-backed response for a human moderator to approve.

## 🏗 Architecture

The agent runs in a continuous loop:

1.  **Observation (Mock):** Receives the latest post from the simulated platform.
2.  **Triage:** Uses the `SeverityDetector` to classify the post.
3.  **Branching Action:**
    * **CRITICAL:** Triggers emergency protocol (alerts, hides post).
    * **WARNING:** Flags the post for human nurse review (e.g., medical side effects).
    * **NORMAL:** Executes the `standard_engagement` (knowledge search and drafting).

## 🚀 How to Run

1.  **Clone the Repository (or copy the code):**
    ```bash
    git clone [Your Repository URL]
    cd RareShare-Agent-Prototype
    ```
2.  **Execute the Script:**
    ```bash
    python rareshare_agent.py
    ```

The script will run through three simulated user scenarios, demonstrating each of the agent's core functionalities (Critical Alert, Warning Flag, and Standard Engagement).