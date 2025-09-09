import speech_recognition as sr
import os
import webbrowser
from datetime import datetime


def ouvir_comando():
    reconhecedor = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nCalibrando o microfone, aguarde...")
        reconhecedor.adjust_for_ambient_noise(source)
        
        print("Pode falar, estou ouvindo...")
        try:
            audio = reconhecedor.listen(source, timeout=5, phrase_time_limit=5)
            
            print("Reconhecendo o comando...")
            comando = reconhecedor.recognize_google(audio, language='pt-BR')
            
            print(f"Você disse: {comando}")
            return comando.lower()
            
        except sr.UnknownValueError:
            print("Não entendi o que você disse. Tente novamente.")
            return None
        except sr.RequestError:
            print("Não consigo me conectar ao serviço de reconhecimento. Verifique sua internet.")
            return None
        except sr.WaitTimeoutError:
            print("Não detectei nenhuma fala. Silêncio... aguardando novo comando.")
            return None

def executar_comandos():
    print("Assistente de Comandos por Voz iniciado.")
    print("Diga um comando ou 'desligar' para encerrar.")
    
    while True:
        comando = ouvir_comando()
        
        if comando:
            if "abrir o google" in comando or "abrir google" in comando:
                print("Ok, abrindo o Google...")
                webbrowser.open("https://www.google.com")

            elif "abrir o youtube" in comando or "abrir youtube" in comando:
                print("Ok, abrindo o YouTube...")
                webbrowser.open("https://www.youtube.com")

            elif "abrir o vscode" in comando or "abrir vscode" in comando:
                print("Ok, abrindo o Visual Studio Code...")
                os.system("code")
            
            elif "que horas são" in comando:
                agora = datetime.now().strftime("%H horas e %M minutos")
                print(f"Agora são {agora}.")
            
            elif "desligar" in comando or "encerrar" in comando:
                print("Desligando o assistente. Até mais!")
                break
            
            else:
                print(f"Comando '{comando}' não reconhecido.")

if __name__ == "__main__":
    executar_comandos()