from crewai import Crew, Process
from agents import researcher, writer
# Import the new task creation functions instead of the tasks directly
from tasks import create_research_task, create_writing_task
from dotenv import load_dotenv

# Import our new logger
from utils.file_logger import SharedDataLogger

# Load environment variables
load_dotenv()

# --- 1. SETUP THE LOGGER ---
# Choose your format: 'md', 'json', or 'txt'
# The log file will be created in a 'logs/' directory.
data_logger = SharedDataLogger(base_filename="agent_handoffs", file_format='md')

# --- 2. SETUP TASKS WITH THE LOGGER CALLBACK ---
# Create the research task and pass it the logger's log method
research_task = create_research_task(data_logger.log)
# Create the writing task, passing the logger and the context task
writing_task = create_writing_task(data_logger.log, research_task)

# Define the topic for the analysis
analysis_topic = 'The Future of AI-Powered Personal Assistants'

# Create the crew with a sequential process
market_analysis_crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=2
)

# Kick off the workflow
if __name__ == "__main__":
    print("##################################################")
    print("##  Kicking off the Market Analysis Crew...     ##")
    print("##################################################")
    print(f"Topic: {analysis_topic}")

    result = market_analysis_crew.kickoff(inputs={'topic': analysis_topic})

    print("\n\n##################################################")
    print("##  Market Analysis Crew Finished!              ##")
    print("##################################################")
    
    # --- 3. SAVE THE LOGS (for JSON format) ---
    # This step is necessary to write the buffered JSON data to the file
    data_logger.save_json_log()
    
    print("\nFinal Report:")
    print(result)