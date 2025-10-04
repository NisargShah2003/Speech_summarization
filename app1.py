import streamlit as st
from api_02 import *
# from textblob import TextBlob
from summarization import *
from audioplot import *
import main2

def process_audio_file(filename,algo):
    audio_url = upload(filename)
    print(audio_url)

    st.write("Your File got processed successfully!")

    save_transcript(audio_url, 'D:\\minor project\\extractive-text-summarizer-main\\src\\data\\input\\french_revolution')
    main2.main(algo)    

    with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\output\\summary.txt', 'r') as file:
        summary_file_read = file.read()

    with st.expander("Summary:"):
        st.write(summary_file_read)
        
    #Empty the summary file for next process
    # with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\output\\summary.txt', 'w') as file:
    #     file.write("")    
    
    # #Empty the input file for next process
    # with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\input\\french_revolution.txt', 'w') as file:
    #     file.write("")

def main():
    st.title("Meeting Summarization App")
    st.write("This app allows you to upload a WAV file and give summary of the meetings.")
    
    option = st.radio("Choose an option:", ("TF-IDF", "Original TextRank","LCS","BM25+","Integration of textRank and BM25+"))
    
    if option is not None:
        if option == "TF-IDF":
            algo = "TF-IDF-COSINE"
            
        elif option == "Original TextRank":
            algo = "TEXT-RANK"
            
        elif option == "LCS":
            algo = "LCS"
            
        elif option == "BM25+":
            algo = "BM25"

        elif option == "Integration of textRank and BM25+":
            algo = "INTEGRATED"

    uploaded_file = st.file_uploader("Choose a WAV file", type=["wav","mp4","mp3"])
    if uploaded_file is not None:
        with open("uploaded.wav", "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success("File uploaded successfully!")
        if st.button("Process File"):
            process_audio_file("uploaded.wav",algo)

if __name__ == "__main__":
    main()
# import streamlit as st
# from api_02 import *
# from textblob import TextBlob
# from summarization import *
# from audioplot import *
# import main2

# def process_audio_file(filename):
#     audio_url = upload(filename)
#     print(audio_url)

#     st.write("Your File got processed successfully!")

#     save_transcript(audio_url, 'D:\\minor project\\extractive-text-summarizer-main\\src\\data\\input\\french_revolution')
#     main2.main()    

#     with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\output\\summary.txt', 'r') as file:
#         summary_file_read = file.read()

#     with st.expander("Summary:"):
#         st.write(summary_file_read)
        
#     #Empty the summary file for next process
#     with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\output\\summary.txt', 'w') as file:
#         file.write("")    
    
#     #Empty the input file for next process
#     with open('D:\\minor project\\extractive-text-summarizer-main\\src\\data\\input\\french_revolution.txt', 'w') as file:
#         file.write()

# def main():
#     st.title("Meeting Summarization App")
#     st.write("This app allows you to upload a WAV file and give summary of the meetings.")

#     uploaded_file = st.file_uploader("Choose a WAV file", type=["wav","mp4","mp3"])
#     if uploaded_file is not None:
#         with open("uploaded.wav", "wb") as f:
#             f.write(uploaded_file.getbuffer())
#         st.success("File uploaded successfully!")
#         if st.button("Process File"):
#             process_audio_file("uploaded.wav")

# if __name__ == "__main__":
#     main()