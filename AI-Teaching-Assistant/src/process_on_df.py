import joblib
import numpy as np
import requests
from sklearn.metrics.pairwise import cosine_similarity

#created a embedding doing funciton which uses 'bge-m3' model of the llama to do embeddings
def create_embedding(text_list):
    r = requests.post('http://localhost:11434/api/embed',json={
        'model':'bge-m3',
        'input':text_list
        })

    return r.json()['embeddings']

#created a function which can take responce from the llm('dolphin-llama3:8b') for the given prompt as a input.
def inferance(prompt):
    r = requests.post('http://localhost:11434/api/chat',json={
        "model": "dolphin-llama3:8b",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    })

    return r.json()['message']['content']

#loading the datafram from the joblib
df=joblib.load('data_fram.joblib')

#Taaking qn as a input from the user
question_text=input('Ask a Question: ')

#enbedding the question
question_embedding=create_embedding([question_text])[0]

#getting the cosine similarities between the qn and our chunks from the videos
cosine_sim=cosine_similarity(np.vstack(df['embedding']),[question_embedding])

#getting top 5 similar chunks to the qns asked by the user
list_=cosine_sim.argsort(axis=0)[::-1][:5].flatten()

w_df=df.loc[list_]

new_df=w_df[['number','title','start','end','text']]

#prepaing a prompt which contains similar chunks alsong with the qn asked ans the prompt
prompt= f'''
here i want you to give me the best suted videos and its time stamp for the users ask question realated to the course and you should answer based on the chunks which i will provide you and based on it you will give the best fitted video and its time stamp to the user and plz dont ask any further question to the user and if user ask any question which is you think is unrealated to the chunks which i will provide so dont answer it and tell user to ask qns realted to the video series only  
this are the chunks of the video ''{new_df}'' and the user asked this qn ''{question_text}''
'''
#saving prompt in promt.txt
with open('promt.txt','w') as f:
    f.write(prompt)

#getting reesponse form the LLM
response=inferance(prompt)

#saving the response to the 'response.txt'
with open('response.txt','w') as f:
    f.write(response)

#showing the answer in the terminal
print(response)


