# 🏨 Grand PyHotel - AI Concierge Agent

A smart, agentic AI concierge built with **Llama-3**, **Groq**, and **Streamlit**. 

This project demonstrates an **Autonomous AI Agent** that goes beyond simple text generation. It uses **Function Calling** (Tool Use) to interact with a backend system, check real-time inventory, and perform booking transactions.

## 🚀 Key Features

* **🧠 Intelligent Tool Use:** The agent detects when to call Python functions (e.g., `check_availability`, `book_room`) based on user intent.
* **🤫 Silent Execution:** Implements a "Silent Interceptor" architecture where JSON tool calls are hidden from the user, ensuring a natural, human-like conversation flow.
* **🛡️ Strict Guardrails:** The agent is programmed to never "hallucinate" bookings. It strictly validates that it has a **Guest Name**, **Room Type**, and **Number of Nights** before proceeding.
* **⚡ Ultra-Fast Inference:** Powered by Groq's LPU engine running `llama-3.3-70b-versatile` for near-instant responses.

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* **LLM:** Meta Llama-3.3-70b (via Groq API)
* **Interface:** Streamlit
* **State Management:** Streamlit Session State (In-Memory Persistence)

## ⚙️ Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Durgaprasadpenumuru/grand-pyhotel-agent.git
    cd grand-pyhotel-agent
    ```

2.  **Install dependencies:**
    ```bash
    pip install streamlit groq python-dotenv
    ```

3.  **Set up API Keys:**
    Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=gsk_your_key_here
    ```

4.  **Run the application:**
    ```bash
    streamlit run app.py
    ```

## 💡 How to Use

**Scenario 1: Checking Availability**
> **User:** "Do you have any deluxe rooms left?"
> **Agent:** "Yes, we have 2 Deluxe rooms available at $250/night."

**Scenario 2: Booking a Room (Agent logic in action)**
> **User:** "Book a room for me."
> **Agent:** "I'd be happy to help. Could I please get your name, the type of room you'd like, and how many nights you'll be staying?"
> **User:** "My name is Durga, standard room, 3 nights."
> **Agent:** "Confirmed! Booking #a1b2 for Durga. Standard Room for 3 nights. Total: $450."

## 📂 Project Structure

├── app.py              # Main application logic (Streamlit + AI)
├── .env                # API Keys (Not uploaded to GitHub)
├── .gitignore          # Prevents sensitive files from being uploaded
└── README.md           # Project documentation

## 👨‍💻 Author
**Penumuru Durga Prasad**
* **Role:** AI Engineer / Developer
---
*Note: This project serves as a demonstration of Agentic AI workflows and LLM Tool Calling.*



