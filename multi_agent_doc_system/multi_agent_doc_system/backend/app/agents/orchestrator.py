from app.agents.repo_agent import repo_agent
from app.agents.api_agent import api_agent
from app.agents.function_agent import function_agent
from app.agents.summary_agent import summary_agent
from app.agents.chunk_agent import chunk_agent
from app.utils.progress_store import progress_data
import time
from app.agents.doc_agent import doc_agent

def run_pipeline(path):
    print("RUN PIPELINE CALLED")
    progress_data["progress"] = 20
    progress_data["message"] = "Repo scanning"
    print("ORCH:",progress_data)
    time.sleep(1)

    repo = repo_agent(path)
    files = repo["python_files"]

    progress_data["progress"] = 40
    progress_data["message"] = "API detection"
    print("ORCH:",progress_data)
    time.sleep(1)

    apis = api_agent(files)

    progress_data["progress"] = 60
    progress_data["message"] = "Function extraction"
    print("ORCH:",progress_data)
    time.sleep(1)

    functions = function_agent(files)

    progress_data["progress"] = 80
    progress_data["message"] = "Chunking"
    print("ORCH:",progress_data)
    time.sleep(1)

    chunks = chunk_agent(files)
    progress_data["progress"] = 90
    progress_data["message"] = "Generating documentation"
    print("ORCH:", progress_data)
    time.sleep(1)

    doc = doc_agent(repo, apis, functions)



    progress_data["progress"] = 100
    progress_data["message"] = "Completed"
    print("ORCH:",progress_data)
    time.sleep(1)

    summary=summary_agent(files,apis,functions)
    return{
          "repo_analysis":repo, 
          "api_detection":apis, 
          "chunking" :chunks,
          "documentation": doc,
          "summary":summary
         }