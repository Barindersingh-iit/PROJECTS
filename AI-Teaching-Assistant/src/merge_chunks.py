import json
import os
import math

files=os.listdir('jsons')

n=3
os.makedirs('new_jsons', exist_ok=True)

for json_file in files:
    if json_file.endswith('.json'):
        with open(f'jsons/{json_file}','r',encoding='utf-8') as f:
            data=json.load(f)
            new_chunks=[]
            num_chunks=len(data['chunks'])
            num_new_chunks=math.ceil(num_chunks/n)

            for i in range(num_new_chunks):
                start_index=i*n
                end_index=min((i+1)*n,num_chunks)

                chunk_grp=data['chunks'][start_index:end_index]

                new_chunks.append({
                    'number':chunk_grp[0]['number'],
                    'title': chunk_grp[0]['title'],
                    'start': chunk_grp[0]['start'],
                    'end':chunk_grp[-1]['end'],
                    'text':" ".join(c['text'] for c in chunk_grp)
                })
            with open(f'new_jsons/{json_file}','w') as  f:
                json.dump({'chunks':new_chunks,'text':data['text']},f)  

