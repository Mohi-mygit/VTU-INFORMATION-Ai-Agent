# 🎓 VTU Information AI Agent

An AI-powered assistant designed to help engineering students access **Visvesvaraya Technological University (VTU)** information through natural-language conversations.

The project combines **Google Gemini, LangChain, Streamlit, and specialized tools** to provide students with VTU-related information and perform academic calculations such as **SGPA and CGPA**.

---

## 📌 Project Overview

Finding accurate and relevant information about university regulations, examinations, academic calendars, syllabi, and other academic requirements can often be time-consuming.

The **VTU Information AI Agent** aims to simplify this process by providing a conversational interface where students can ask questions naturally and receive relevant responses.

The agent can also perform academic calculations through dedicated tools, reducing the need for manual calculations.

---

## ✨ Key Features

### 🎓 VTU Information

The agent can assist with information related to:

* Academic calendars
* VTU regulations
* Examination information
* Revaluation
* Results
* Syllabus and schemes
* Circulars and notifications
* Internship information
* Project guidelines
* Other VTU-related queries

### 🧮 SGPA Calculator

The agent includes a dedicated tool for calculating **Semester Grade Point Average (SGPA)** using subject credits and grade points.

### 📊 CGPA Calculator

The agent also provides a dedicated **CGPA calculation tool** based on semester SGPA values and credits.

### 🌐 Information Retrieval

The agent is designed to use VTU-related information sources and prioritizes official VTU information when available.

### 💬 Conversational Interface

Users can interact with the system using natural-language questions through a **Streamlit-based chat interface**.

### 🧠 AI Agent

The application uses a **Google Gemini language model integrated with LangChain** to reason about user queries and select the appropriate tool when required.

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │       User           │
                    │  Natural-Language    │
                    │       Query          │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Streamlit UI       │
                    │     app.py           │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   LangChain Agent    │
                    │                      │
                    │   Google Gemini      │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
      ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
      │ VTU          │ │ SGPA         │ │ CGPA         │
      │ Information  │ │ Calculator   │ │ Calculator   │
      │ Tool         │ │              │ │              │
      └──────────────┘ └──────────────┘ └──────────────┘
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    ┌──────────────────────┐
                    │   AI-Generated       │
                    │      Response        │
                    └──────────────────────┘
```

---

## 🛠️ Technologies Used

| Technology        | Purpose                         |
| ----------------- | ------------------------------- |
| **Python**        | Core programming language       |
| **Google Gemini** | Large Language Model            |
| **LangChain**     | AI agent and tool integration   |
| **LangGraph**     | Agent execution framework       |
| **Streamlit**     | Interactive web interface       |
| **Google Search** | Information retrieval           |
| **python-dotenv** | Environment variable management |

The repository includes the required dependencies for the application in `requirements.txt`.

---

## 🔧 Tools Available to the Agent

The project currently provides three primary tools:

### 1. `vtu_information`

Provides curated VTU-related information, including academic calendars and other university information.

The tool also directs users to the **official VTU website** when the required information is not available in its knowledge base.

### 2. `calculate_sgpa`

Calculates SGPA using:

* Subject credits
* Grade points

The calculation is performed by a dedicated LangChain tool rather than by relying on the language model to perform the calculation itself.

### 3. `calculate_cgpa`

Calculates CGPA using:

* Semester SGPA
* Semester credits

This calculation is also handled through a dedicated tool.

---

## 🖥️ User Interface

The application is built using **Streamlit** and provides:

* Conversational chat interface
* Persistent chat history during the session
* VTU information assistance
* SGPA calculation
* CGPA calculation
* Student-friendly responses
* Capability sidebar

The application is configured with the title **"VTU Information AI Agent"** and provides an interactive chat experience.

---

## 📂 Project Structure

```text
VTU-INFORMATION-Ai-Agent/
│
├── src/
│   ├── agent.py
│   └── tools.py
│
├── app.py
├── check_env.py
├── check_models.py
├── requirements.txt
│
├── test.gemini.py
├── test_fr_key.py
├── test_langchain_search.py
├── test_search.py
└── test_tools.py
```

The repository also contains dedicated scripts for checking the environment, models, API configuration, search functionality, and tools.

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Mohi-mygit/VTU-INFORMATION-Ai-Agent.git
```

Navigate into the project directory:

```bash
cd VTU-INFORMATION-Ai-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Configuration

The application requires a **Google Gemini API key**.

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

The project uses `python-dotenv` to load the API key from the environment.

> **Security:** Never commit your `.env` file or expose your API key publicly.

---

## ▶️ Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will launch in your browser.

You can then ask questions such as:

```text
What are the current VTU academic dates?
```

```text
Calculate my SGPA for these subjects.
```

```text
How do I calculate my CGPA?
```

```text
What is the current VTU examination information?
```

---

## 🧠 Agent Design

The project uses **Google Gemini as the reasoning model** and integrates it with LangChain's agent framework.

The agent is provided with specialized tools and instructions that determine when each tool should be used.

For example:

```text
User Query
     ↓
Gemini + LangChain Agent
     ↓
Determine Required Action
     ↓
┌──────────────┬──────────────┬──────────────┐
│ VTU Info     │ SGPA         │ CGPA         │
│ Tool         │ Tool         │ Tool         │
└──────────────┴──────────────┴──────────────┘
     ↓
Final Response
```

The system prompt also instructs the agent not to invent VTU rules, dates, fees, or regulations and to prefer official VTU sources where possible.

---

## 🧪 Testing

The repository contains several testing and verification scripts, including:

* `test.gemini.py`
* `test_fr_key.py`
* `test_langchain_search.py`
* `test_search.py`
* `test_tools.py`
* `check_env.py`
* `check_models.py`

These files are used to verify different components such as API configuration, model connectivity, search functionality, and agent tools.

---

## 💡 Key Learning Outcomes

Through this project, we gained practical experience in:

* Building AI-powered applications
* Working with Large Language Models
* Creating tool-using AI agents
* Integrating Google Gemini with LangChain
* Developing conversational interfaces with Streamlit
* Designing specialized tools for AI agents
* API integration and environment configuration
* Information retrieval
* Building academic calculation tools
* Testing and debugging AI applications
* Collaborative software development

---

## 🤝 Team Project

This project was developed as a **collaborative team project (Group 10)**, with different aspects of the application developed and integrated as part of the team's overall effort.

---

## 🔮 Future Improvements

Potential future enhancements include:

* Expanding the VTU knowledge base
* Improving retrieval of the latest official VTU notifications
* Adding more academic calculators
* Supporting personalized student queries
* Adding semester-wise academic planning
* Improving conversation memory
* Adding authentication and user profiles
* Deploying the application as a publicly accessible web application
* Adding automated evaluation for agent responses

---

## ⚠️ Important Note

The information provided by the AI agent should be verified against **official VTU sources**, particularly for time-sensitive information such as examination schedules, regulations, notifications, and academic calendars.

The project is intended as an **educational AI application** and should not be treated as an authoritative replacement for official VTU communications.

---

## 👨‍💻 Author

**Mohith**

AI & ML Engineering Student

GitHub:
https://github.com/Mohi-mygit

---

## ⭐ Project

If you find this project interesting, feel free to explore the repository, try the application, and share your feedback.

**Repository:**
https://github.com/Mohi-mygit/VTU-INFORMATION-Ai-Agent
