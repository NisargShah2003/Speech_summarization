from pydub import AudioSegment

def convert_mp3_to_wav(mp3_path, wav_path):
    # Load the MP3 file
    audio = AudioSegment.from_mp3(mp3_path)

    # Convert the audio to WAV
    audio.export(wav_path, format="wav")

# Replace "input.mp3" with the path to your MP3 file
# Replace "output.wav" with the desired path for the output WAV file
convert_mp3_to_wav("D:\\minor project\\extractive-text-summarizer-main\\src\\utils\\m.mp3", 
                   "D:\\minor project\\extractive-text-summarizer-main\\src\\utils\\output.wav")
