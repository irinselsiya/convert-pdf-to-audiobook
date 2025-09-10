import PyPDF2
import pyttsx3

def pdf_to_speech(pdf_path, output_audio="audiobook.mp3"):
    # Initialize text-to-speech engine
    engine = pyttsx3.init()
    engine.setProperty("rate", 160)  # Speed
    engine.setProperty("volume", 1.0)  # Volume

    # Open and read PDF
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page_num in range(len(reader.pages)):
            text += reader.pages[page_num].extract_text() + "\n"

    # Save as audio
    engine.save_to_file(text, output_audio)
    engine.runAndWait()
    print(f"✅ Audiobook saved as {output_audio}")

# Example usage
pdf_to_speech("/Users/irin/day91/IrinResume.pdf")

