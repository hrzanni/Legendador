from openai import OpenAI
from dotenv import load_dotenv
from pydub import AudioSegment

def legendar(arquivo_video, contexto):
    """
    Função que recebe um vídeo (ou áudio), extrai o áudio e gera a legenda em formato .srt
    usando o modelo Whisper da OpenAI.
    """

    extensao_arquivo = arquivo_video.name.split(".")[1]
    audio = AudioSegment.from_file(file=arquivo_video, format=extensao_arquivo)

    audio.export("audio.mp3", format="mp3")

    load_dotenv()

    cliente = OpenAI()


    with open("audio.mp3", "rb") as arquivo:
        transcription = cliente.audio.transcriptions.create(
            file = arquivo,
            model = "whisper-1",
            language = "pt",
            response_format = "srt",
            prompt = contexto
        ) 

    with open("legenda.srt", "w", encoding="utf-8") as arquivo_legenda:
        arquivo_legenda.write(transcription)

    return transcription

