import os
import json
import numpy as np
import pyttsx3
import speech_recognition as sr
import tkinter as tk
from tkinter import Text, filedialog, Button, Label
from PIL import Image, ImageTk
from transformers import T5Tokenizer, T5ForConditionalGeneration
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# -----------------------------
# TTS Engine
# -----------------------------
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# -----------------------------
# Speech Recognition
# -----------------------------
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        display_message("Recognizing...", "Assistant")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        if "over" in query.lower():
            return "over"
        return query.lower()
    except sr.RequestError as e:
        print(f"Couldn't request results; {e}")
        speak("Couldn't reach recognition services, check your internet connection...")
        return "None"
    except sr.UnknownValueError as e:
        print(f"Couldn't understand; {e}")
        speak("Couldn't understand that, Please type...")
        return "None"

# -----------------------------
# MobileNet Model (Keras)
# -----------------------------
model_image = tf.keras.models.load_model('models/model_20240815-153554.h5')

# Load class names
with open('app/class_names.json', 'r') as f:
    class_names = json.load(f)

def predict_crop(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    predictions = model_image.predict(img_array)
    predicted_class_index = np.argmax(predictions[0])
    return class_names[predicted_class_index]

# -----------------------------
# T5 QA Model
# -----------------------------
t5_model_path = 't5-agroqa-model'
tokenizer = T5Tokenizer.from_pretrained(t5_model_path)
model = T5ForConditionalGeneration.from_pretrained(t5_model_path)

def answer_question(question):
    input_text = f"question: {question}"
    inputs = tokenizer(input_text, return_tensors='pt', max_length=512, truncation=True, padding="max_length")
    output = model.generate(inputs['input_ids'], max_length=128, num_beams=4, early_stopping=True)
    answer = tokenizer.decode(output[0], skip_special_tokens=True)
    return answer

# -----------------------------
# GUI Functions
# -----------------------------
def display_message(message, sender):
    if sender == "User":
        entry_answer.insert(tk.END, f"{message}\n\n", "user")
    else:
        entry_answer.insert(tk.END, f"{message}\n\n", "assistant")

def handle_query(query):
    if query != "None":
        entry_answer.config(state=tk.NORMAL)
        model_answer = answer_question(query)
        display_message(f"Assistant: {model_answer}", "Assistant")
        entry_answer.config(state=tk.DISABLED)

def on_type():
    entry_answer.config(state=tk.NORMAL)
    query = entry_query.get("1.0", tk.END).strip().lower()
    if query:
        display_message(f"User: {query}", "User")
        handle_query(query)
        entry_query.delete("1.0", tk.END)
    entry_answer.config(state=tk.DISABLED)

def on_speak():
    entry_answer.config(state=tk.NORMAL)
    display_message("Listening...", "Assistant")
    query = takeCommand().lower()
    if query != "over":
        display_message(f"User: {query}", "User")
        handle_query(query)
    entry_answer.config(state=tk.DISABLED)

def clear_screen():
    entry_answer.config(state=tk.NORMAL)
    entry_answer.delete("1.0", tk.END)
    entry_answer.config(state=tk.DISABLED)

def select_image():
    img_path = filedialog.askopenfilename(title="Select an image", filetypes=[("Image files", ".jpg;.jpeg;*.png")])
    if img_path:
        crop_name = predict_crop(img_path)
        img = Image.open(img_path).resize((120,120), Image.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        result_label.config(text=f'The crop is: {crop_name}', image=photo, compound='right')
        result_label.image = photo

# -----------------------------
# Main GUI
# -----------------------------
root = tk.Tk()
root.title("Smart Farmer Assistant")
root.configure(bg='#1e1e1e')

frame_main = tk.Frame(root, bg='#1e1e1e')
frame_main.pack(pady=10, fill=tk.BOTH, expand=True)

entry_answer = Text(frame_main, height=20, width=80, state=tk.DISABLED, wrap=tk.WORD, bg='white', fg='#000000', insertbackground='#000000')
entry_answer.pack(pady=10, fill=tk.BOTH, expand=True)
entry_answer.tag_config("user", foreground="blue", justify='right', font=("Helvetica", 14))
entry_answer.tag_config("assistant", foreground="green", justify='left', font=("Helvetica", 14))

frame_query = tk.Frame(frame_main, bg='#1e1e1e')
frame_query.pack()

entry_query = Text(frame_query, height=2, width=50, bg='#2e2e2e', fg='#ffffff', insertbackground='#ffffff')
entry_query.pack(side=tk.LEFT, padx=5, pady=10, fill=tk.X, expand=True)

btn_enter = tk.Button(frame_query, text="Enter", command=on_type, bg='#4caf50', fg='white', bd=0, padx=10, pady=5)
btn_enter.pack(side=tk.LEFT, padx=5)

btn_speak = tk.Button(frame_query, text="Speak", command=on_speak, bg='#2196f3', fg='white', bd=0, padx=10, pady=5)
btn_speak.pack(side=tk.LEFT, padx=5)

upload_button = Button(root, text="Upload Image", command=select_image, bg='#ff9800', fg='white', bd=0, padx=10, pady=5)
upload_button.pack(pady=20)

result_label = Label(root, text="", font=("Helvetica", 16), bg='#1e1e1e', fg='lightgreen')
result_label.pack(pady=20, fill=tk.BOTH, expand=True)

root.mainloop()
