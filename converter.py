import os
import subprocess
import sys
# Esta biblioteca vai achar o ffmpeg que já está no seu Python
import imageio_ffmpeg

def converter_final():
    # --- CONFIGURAÇÕES ---
    caminho_base = r""
    nome_arquivo = ""
    input_file = os.path.join(caminho_base, nome_arquivo)
    
   
    output_file = input_file + "_final.mp4"

    # 1. Localiza o executável do FFmpeg dentro do Python
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    print(f" FFmpeg localizado em: {ffmpeg_exe}")

    # 2. Tenta localizar o arquivo de entrada correto
    if not os.path.exists(input_file):
        if os.path.exists(input_file + ".mpeg"):
            input_file += ".mpeg"
        elif os.path.exists(input_file + ".mp4"):
            input_file += ".mp4"
        else:
            print(f" ARQUIVO NÃO ENCONTRADO.")
            return

    # 3. Limpeza preventiva
    if os.path.exists(output_file):
        try:
            os.remove(output_file)
            print("🗑️ Arquivo anterior removido.")
        except:
            pass

    print(f" Lendo: {os.path.basename(input_file)}")
    print(" Iniciando conversão DIRETA (Sem encher o disco)...")
    print("  Aguarde... O cursor vai ficar piscando até terminar.")

    # --- COMANDO FFMPEG OTIMIZADO ---
   
    comando = [
        ffmpeg_exe,          # <--- caminho direto
        '-y',                # Sobrescrever sem perguntar
        '-i', input_file,    # Arquivo de entrada
        '-c:v', 'libx264',   # Codec de vídeo
        '-crf', '28',        # Compressão alta para arquivo PEQUENO (economiza disco)
        '-preset', 'veryfast', # Processamento rápido
        '-c:a', 'aac',       # Codec de áudio
        '-b:a', '128k',      # Qualidade de áudio padrão
        output_file          # Arquivo de saída
    ]

    try:
        # Check=True avisa se der erro
        subprocess.run(comando, check=True)
        print(f"\n SUCESSO! Conversão finalizada.")
        print(f" Arquivo salvo em: {output_file}")
    
    except subprocess.CalledProcessError as e:
        print(f"\n O FFmpeg encontrou um erro: {e}")
    except Exception as e:
        print(f"\n Erro inesperado: {e}")

if __name__ == "__main__":
    converter_final()