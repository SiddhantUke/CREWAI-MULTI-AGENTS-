AI Blog Automation with CrewAI & Ollama
📌 Overview

This project automates researching YouTube videos and generating blog content using CrewAI
 and Ollama
.

It creates a crew of AI agents that work together:

🎥 Blog Researcher → Extracts insights from YouTube videos.

✍️ Blog Writer → Converts insights into engaging blog content.

🤝 CrewAI Orchestration → Manages workflow between agents.

The system leverages Ollama LLMs (example: gemma3:1b) to power both agents and uses YouTube Channel Search Tools to fetch content from a target channel (currently @freeCodeCamp.org).

⚙️ Features

🔎 Automatic YouTube video research by topic.

🧑‍🔬 Research Agent trained to extract video insights.

✍️ Writer Agent creates clear, blog-ready narratives.

🤝 CrewAI orchestration for task management.

⚡ Powered by Ollama models (local LLM support).

📄 Outputs blog content as Markdown (.md files).

🗂️ Project Structure
.
├── agents.py        # Defines researcher & writer agents with Ollama LLM  
├── crew.py          # Orchestrates the crew and executes tasks  
├── tasks.py         # Research & writing task definitions  
├── tools.py         # YouTube search tool configuration  
├── requirements.txt # Dependencies  
└── new-blog-post.md # Example generated blog post  

🚀 How It Works

Agents

Blog Researcher → Fetches and analyzes YouTube video content.

Blog Writer → Writes human-like blog posts.

Tasks

research_task → Collects insights from YouTube videos.

write_task → Summarizes insights into a blog post.

Crew Execution

Orchestrated in crew.py.

Example kickoff:

result = crew.kickoff(inputs={'topic':'Latest trends in AI and Machine Learning'})
print(result)

📦 Installation

Clone the repository:

git clone https://github.com/your-username/your-repo.git
cd your-repo


Install dependencies:

pip install -r requirements.txt


Ensure you have Ollama installed and a model pulled (example: gemma3:1b):

ollama pull gemma3:1b

🔑 Environment Variables

If you want to use OpenAI instead of Ollama, create a .env file with:

OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL_NAME=gpt-4-0125-preview


(By default, this repo is set to use Ollama LLM.)

▶️ Usage

Run the project:

python crew.py


This will:

Fetch insights from YouTube videos on the given topic.

Generate a blog post in new-blog-post.md.

📊 Example Output

If the input topic is:

Latest trends in AI and Machine Learning


The output will be a 3-paragraph blog post summarizing YouTube insights, written in a clear and engaging style.

🛠️ Tech Stack

CrewAI
 – Agent orchestration

Ollama
 – Local LLM execution

LangChain
 – LLM integration

Python 3.9+

📌 Future Improvements

Multi-channel YouTube support.

Add image & markdown formatting to blogs.

Option to auto-publish to WordPress/Medium.

Support for additional LLMs beyond Ollama & OpenAI.

🤝 Contributing

Contributions are welcome!

Fork this repo

Create a feature branch

Submit a pull request

📜 License

This project is licensed under the MIT License.
