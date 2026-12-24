import whisper
import json
import os

#importing audio
audios= [a for a in os.listdir('audioss') if a.endswith('.mp3')]
os.makedirs('jsons', exist_ok=True)
#using whisper 'larger-v2' model
model = whisper.load_model("large-v2")
#transcribing the audio
for audio in audios:
    result = model.transcribe(
        audio= f"audioss/{audio}",
        language="hi",
        task="translate",
        word_timestamps=False
    )
    chunks = []
    number,title=os.path.splitext(audio)[0].split('_',1)
    #making chunks based on result(result['segments']) of the whisper model
    for segment in result["segments"]:
        
        chunks.append({'number':number ,'title':title ,"start": segment["start"], "end": segment["end"], "text": segment["text"]})
    #adding meta data
    chunks_with_metadata={'chunks':chunks,'text':result['text']}
    print(f'done for {number}')
    with open(f'jsons/{audio}.json','w') as f:
        json.dump(chunks_with_metadata,f)  #dumping in json format in jsons file in jsons file
