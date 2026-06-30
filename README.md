# LiveKit Hospital Voice Agent

A real-time AI-powered hospital receptionist built using **LiveKit Agents**, **Google Gemini 2.5 Flash**, **Deepgram Speech-to-Text**, and **ElevenLabs Text-to-Speech**.

The assistant simulates a hospital receptionist capable of helping patients search for doctors, check availability, book appointments, and answer general hospital-related questions using LiveKit's native function-calling framework.

---

## Features

- Real-time voice conversations
- Natural speech recognition using Deepgram
- Google Gemini 2.5 Flash as the reasoning engine
- High-quality voice responses using ElevenLabs
- Search doctors by department
- View doctor availability
- Book appointments
- Retrieve the current date and time
- Maintains conversational context
- Uses function calling to access structured hospital information
- Designed to avoid hallucinations by retrieving information only from the hospital database

---

## Tech Stack

- Python 3.10
- LiveKit Agents
- Google Gemini 2.5 Flash
- Deepgram Speech-to-Text
- ElevenLabs Text-to-Speech
- Silero Voice Activity Detection (VAD)
- Python Dotenv

---

## Project Structure

```
.
├── livekit_basic_agent.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## Hospital Database

The project currently uses a mock hospital database containing multiple departments and doctors.

### Supported Departments

- Cardiology
- Orthopedics
- Neurology
- Pediatrics

Each doctor record contains:

- Doctor ID
- Name
- Specialization
- Years of Experience
- Consultation Timings
- Consultation Room

Appointments are stored in memory during runtime and include:

- Appointment Number
- Patient Name
- Doctor
- Department
- Appointment Date
- Appointment Time
- Consultation Room

---

## Supported Capabilities

The voice assistant can:

### Search for Doctors

Search for doctors by department.

Example:

```
Find a cardiologist.
```

```
Show me doctors in Neurology.
```

```
Who is available in Pediatrics?
```

---

### Book an Appointment

Book appointments using a doctor's ID.

Example:

```
Book an appointment with doctor card001.
```

```
Book Dr. Sarah Wilson for July 20 at 11 AM.
```

The assistant generates a confirmation including:

- Appointment Number
- Doctor Name
- Specialization
- Patient Name
- Appointment Date
- Appointment Time
- Consultation Room

---

### Current Date and Time

Example:

```
What time is it?
```

```
What's today's date?
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/aanyaverma0105/livekit-hospital-voice-agent.git
```

Navigate to the project directory:

```bash
cd livekit-hospital-voice-agent
```

(Optional) Create a virtual environment.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

Example:

```env
GOOGLE_API_KEY=your_google_api_key
DEEPGRAM_API_KEY=your_deepgram_api_key
ELEVEN_API_KEY=your_elevenlabs_api_key

LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```

The `.env` file is ignored through `.gitignore` and should never be committed.

---

## Running the Agent

Download the required LiveKit model files (only required once):

```bash
py -3.10 livekit_basic_agent.py download-files
```

Start the voice assistant:

```bash
py -3.10 livekit_basic_agent.py console
```

The assistant will introduce itself as Apollo Hospital's virtual receptionist and begin accepting voice input.

---

## Example Conversations

### Searching for a Doctor

**User**

```
I need a cardiologist.
```

**Assistant**

```
I found two cardiologists.

Dr. Sarah Wilson
• Experience: 15 years
• Available: Monday–Friday, 9 AM–2 PM
• Room 201

Dr. Michael Brown
• Experience: 10 years
• Available: Tuesday–Saturday, 11 AM–5 PM
• Room 203
```

---

### Booking an Appointment

**User**

```
Book doctor card001 for John Smith on July 20 at 11 AM.
```

**Assistant**

```
Your appointment has been successfully booked.

Appointment Number: APT1001
Doctor: Dr. Sarah Wilson
Date: July 20
Time: 11:00 AM
Room: 201

Please arrive 15 minutes early with a valid photo ID and any previous medical records if applicable.
```

---

### Asking for the Time

**User**

```
What time is it?
```

**Assistant**

```
The current date and time is...
```

---

## Function Calling

This project demonstrates LiveKit's native function-calling capabilities.

The assistant exposes three tools:

- `search_doctors()`
- `book_appointment()`
- `get_current_date_and_time()`

Google Gemini automatically determines when these functions should be invoked during the conversation.

---

## Current Limitations

This project uses an in-memory mock database.

Currently it does not:

- Connect to a real Hospital Management System (HMS)
- Persist appointments after the application closes
- Support appointment cancellation
- Support appointment rescheduling
- Authenticate patients
- Maintain doctor schedules dynamically
- Integrate with Electronic Health Records (EHR)

These capabilities can be added by replacing the mock database with a production backend.

---

## Future Improvements

Potential enhancements include:

- Hospital Management System (HMS) integration
- Electronic Health Record (EHR) integration
- Real-time doctor availability
- Appointment cancellation and rescheduling
- Department navigation assistance
- Multi-language support
- Voice authentication
- SMS and email appointment confirmations
- Calendar integration
- Patient registration and medical history retrieval

---

## License

This project is intended for educational and demonstration purposes.

---

## Author

**Aanya Verma**

AI | Machine Learning | Voice AI | Large Language Models | Retrieval-Augmented Generation (RAG)

GitHub: https://github.com/aanyaverma0105

LinkedIn: https://www.linkedin.com/in/aanyav1/