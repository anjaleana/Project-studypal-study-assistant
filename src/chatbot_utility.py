import os
from pathlib import Path
from langfuse import get_client
from dotenv import load_dotenv
from langfuse.langchain import CallbackHandler

print("Langfuse integration successful")
# load credential from /src/.env

env_path = Path(__file__).with_name(".env")

load_dotenv(dotenv_path=env_path)

#initialize langfuse client
langfuse_client = get_client()

#create a callback handler for each RAG Request

# why do we need a callback handler?
# this creates langfuse callback handler that langchain can use to record the execution of the RAG chain

def get_langfuse_handler():
    return CallbackHandler()

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)

def get_chapter_list(selected_subject):

    if selected_subject == "Biology":
        subject_name = selected_subject.lower()
        chapters_dir = f"{parent_dir}/data/class_12/{subject_name}"
        chapters_list = os.listdir(chapters_dir)
        chapters_list = [x[:-4] for x in chapters_list]
        chapters_list.sort(key=lambda x: int(x.split('.')[0]))
        return chapters_list

chapters_list = get_chapter_list("Biology")
print(chapters_list)