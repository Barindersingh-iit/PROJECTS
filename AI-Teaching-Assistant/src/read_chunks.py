import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib

#created a embedding doing funciton which uses 'bge-m3' model of the llama to do embeddings
def create_embedding(text_list):
    r = requests.post('http://localhost:11434/api/embed',json={
        'model':'bge-m3',
        'input':text_list
        })

    return r.json()['embeddings']

#importing jsons (chunks) from jsons file
jsons=[j for j in os.listdir('new_jsons') if j.endswith('.json')]

embedding_list=[]
chunk_id=0
for json_file in jsons:
#creating the embeddings for all the chunks in one json file at a time.
    with open(f'new_jsons/{json_file}') as f:
        contant=json.load(f)
    embeddings=create_embedding([chunk['text'] for chunk in contant['chunks']]) 

#adding embedding of each chunk in its json file
    for i,chunk in enumerate(contant['chunks']):
        chunk['chunk_id']=chunk_id
        chunk['embedding']= embeddings[i]
        chunk_id+=1
        embedding_list.append(chunk)

#converting the chunks(json) in the pandas Datafram 
df = pd.DataFrame.from_records(embedding_list)

#dumping the datafram in joblib format for further processing
joblib.dump(df,'data_fram.joblib')

