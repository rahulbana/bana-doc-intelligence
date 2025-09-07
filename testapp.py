import os
from dotenv import load_dotenv
load_dotenv(os.path.join(os.getcwd(), '.env'))

from vectorstore.chroma_store import ChromaStore

cs = ChromaStore()
cs.get_All()
#cs.delete_collection()