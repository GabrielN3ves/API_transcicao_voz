# Referência: https://gist.github.com/korakot/c21c3476c024ad6d56d5f48b0bca92be

import os
import whisper
import openai
from gtts import gTTS
from IPython.display import Audio, display, Javascript
from google.colab import output, userdata
from base64 import b64decode


# --- 0. Configurações Iniciais ---
language = 'pt'

# Tenta obter a chave de API de forma segura pelo gerenciador de Secrets do Colab,
# ou utilize a variável de ambiente se já estiver configurada.
try:
    os.environ['OPENAI_API_KEY'] = userdata.get('OPENAI_API_KEY')
except Exception:
    # Substitua pelo seu token caso prefira colocar direto (não recomendado publicamente):
    os.environ['OPENAI_API_KEY'] = '"OPENAI_API_KEY"' 

openai.api_key = os.environ.get('OPENAI_API_KEY')

# --- 1. Função para Gravação de Áudio ---
RECORD = """
const sleep  = time => new Promise(resolve => setTimeout(resolve, time))
const b2text = blob => new Promise(resolve => {
  const reader = new FileReader()
  reader.onloadend = e => resolve(e.srcElement.result)
  reader.readAsDataURL(blob)
})
var record = time => new Promise(async resolve => {
  stream = await navigator.mediaDevices.getUserMedia({ audio: true })
  recorder = new MediaRecorder(stream)
  chunks = []
  recorder.ondataavailable = e => chunks.push(e.data)
  recorder.start()
  await sleep(time)
  recorder.onstop = async ()=>{
    blob = new Blob(chunks)
    text = await b2text(blob)
    resolve(text)
  }
  recorder.stop()
})
"""

def record(sec=5):
  display(Javascript(RECORD))
  js_result = output.eval_js('record(%s)' % (sec * 1000))
  audio = b64decode(js_result.split(',')[1])
  file_name = 'request_audio.wav'
  with open(file_name, 'wb') as f:
    f.write(audio)
  return f'/content/{file_name}'

# Executa a Gravação
print('Ouvindo... Fale agora!')
record_file = record(sec=5)
display(Audio(record_file, autoplay=False))

# --- 2. Transcrição de Fala com Whisper ---
print('\n Transcrevendo áudio com Whisper...')
model = whisper.load_model("small")
result = model.transcribe(record_file, fp16=False, language=language)
transcription = result["text"]
print(f'Transcrição: "{transcription}"')

if not transcription.strip():
    print("Não foi possível detectar nenhuma fala. Verifique o microfone.")
else:
    # --- 3. Integração com a API do ChatGPT ---
    print('\n Enviando para o ChatGPT...')
    try:
        # Nota: Verifique os modelos gpt atuais
        response = openai.chat.completions.create(
            model="gpt-6-luna",
            messages=[{"role": "user", "content": transcription}]
        )
        chatgpt_response = response.choices[0].message.content
        print(f'Resposta do ChatGPT: "{chatgpt_response}"')

        # --- 4. Sintetizando a Resposta como Voz (gTTS) ---
        print('\n Gerando áudio de resposta...')
        gtts_object = gTTS(text=chatgpt_response, lang=language, slow=False)
        response_audio = "/content/response_audio.wav"
        gtts_object.save(response_audio)

        # Reproduz o áudio sintetizado automaticamente
        display(Audio(response_audio, autoplay=True))

    except Exception as e:
        print(f"\n Ocorreu um erro na comunicação com a OpenAI: {e}")