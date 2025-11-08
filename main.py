import pyttsx3
from PyPDF2 import PdfReader
from tkinter.filedialog import askopenfilename

# Ask user to choose a PDF file
book = askopenfilename(title="Select a PDF file", filetypes=[("PDF files", "*.pdf")])

# Create a PDF reader object
pdfreader = PdfReader(book)

# Initialize the text-to-speech engine
player = pyttsx3.init()

# Loop through all pages and read aloud
for page in pdfreader.pages:
    text = page.extract_text()
    if text:  # avoid empty pages
        player.say(text)
        player.runAndWait()

