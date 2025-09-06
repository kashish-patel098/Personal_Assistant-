# Personal Assistant 🎙️📅

A Python-based Google Calendar Personal Assistant that uses voice commands from an audio file to schedule, cancel, and list events.

---


## ✨ Features  
This assistant can:  
- 📅 **Schedule events** in your Google Calendar.  
- ❌ **Cancel events** that you no longer need.  
- 🔍 **List upcoming events** so you can stay organized.  
- 🎤 **Accept voice commands** from an `audio.wav` file (placed inside the `Data/` folder).  

---


## ⚙️ Setup Instructions  


### 1. Clone the Repository  

```bash
git clone https://github.com/kashish-patel098/Personal_Assistant.git
cd Personal_Assistant
```

### 2. Install Dependencies

Make sure you have Python 3.8+ installed. Then run:
```bash
pip install -r requirements.txt
```

### 3. Get Google Calendar API Credentials

1) Go to the Google Cloud Console.
2) Create a new project (or use an existing one).
3) Navigate to APIs & Services > Credentials.
4) Click + Create Credentials → OAuth client ID.
5) Select Desktop app as the application type.
6) Download the credentials.json file.


## 4. Place Credentials File

- Create a folder named credentials/ inside the project root.
- Put the downloaded credentials.json file into this folder.

Your folder structure should look like this:
```bash
Personal_Assistant/
│── Agents/
│── Data/
│   └── audio.wav
│── credentials/
│   └── credentials.json
│── Personal_Assistent.py
│── requirements.txt
```


## 🎤 Preparing the Audio File

- Place your audio.wav file inside the Data/ folder.
- The file should contain clear voice commands in English.

Examples of supported commands:
| Example Voice Command                                                   | Action Performed                                                                             |
| ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| “Schedule event with Tom at 1 Sep 2025 time 10am to 12am about project” | Creates a calendar event for Tom on 1st Sep 2025 from 10 AM to 12 AM with subject *project*. |
| “Delete meeting with Tom event”                                         | Cancels the event with Tom.                                                                  |
| “List incoming events”                                                  | Shows your upcoming scheduled events.                                                        |



## 🚀 Usage

Run the main script:
```bash
python Personal_Assistent.py
```

The assistant will:
1) Read the audio.wav file from the Data/ folder.
2) Convert your speech into text.
3) Identify whether you want to schedule, cancel, or list events.
4) Perform the corresponding Google Calendar operation.



## 📌 Notes

- On the first run, a browser will open asking you to log in with your Google account and grant Calendar access.
- This will create a token.json file automatically for future use.
- Ensure your audio.wav contains clear instructions similar to the examples above.



## 🛠️ Tech Stack

- Python 3.8+
- Google Calendar API
- Speech Recognition (Speech-to-Text)
- OAuth 2.0 Authentication
