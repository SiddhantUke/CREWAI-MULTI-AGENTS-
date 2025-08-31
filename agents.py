from crewai import Agent
from tools import yt_tool   
from langchain_community.llms import Ollama  # <-- Add this

# Initialize Ollama model (example with llama2)
ollama_llm = Ollama(model="gemma3:1b") 


# from dotenv import load_dotenv
# load_dotenv()

# import os 
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
# os.environ["OPENAI_MODEL_NAME"]="gpt-4-0125-preview"



## Create a senior blog content researcher

blog researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for the topic {topic} from the provided Yt channel',
    verboe=True,
    memory=True,
    backstory=(
       "Expert in understanding videos in AI Data Science , MAchine Learning And GEN AI and providing suggestion" 
    ),
    tools=[yt_tool],  ## Empty tools list for now
    allow_delegation=True
    llm=ollama_llm 
)

    
    
    
## Creating a senior blog writer agent with YT tool

blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from YT video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],  ## Empty tools list for now
    allow_delegation=False ## No delegation for the writer agent meaning it will not call other agents.
    llm=ollama_llm 
)

