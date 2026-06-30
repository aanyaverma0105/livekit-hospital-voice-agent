from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent,AgentSession,RunContext
from livekit.agents.llm import function_tool
from livekit.plugins import google, deepgram, elevenlabs, silero
from datetime import datetime
import os

#Load Environment Variables
load_dotenv(".env")

class Assistant(Agent):
    """Basic voice assistant with Hospital Receptionist capability"""

    def __init__(self):
        super().__init__(
            instructions="""
                You are a friendly and professional hospital receptionist for Apollo Hospital.

                Your job is to help patients by:

                - finding doctors
                - checking doctor availability
                - providing department information
                - booking appointments
                - answering general hospital questions

                Speak naturally and politely, like a real hospital receptionist.

                Keep your answers concise.

                If information is not available in your database, politely say that you do not have that information instead of making it up.

                Always use the available tools whenever a user asks about doctors, appointments, departments, schedules, timings, or bookings. Never invent doctors, appointment availability, department information, or booking confirmations that are not present in your database.
            """
        )

        # Mock Hospital database
        self.doctors = {
    "cardiology": [
        {
            "id": "card001",
            "name": "Dr. Sarah Wilson",
            "specialization": "Cardiologist",
            "experience": "15 years",
            "available": "Monday-Friday 9 AM - 2 PM",
            "room": "Room 201"
        },
        {
            "id": "card002",
            "name": "Dr. Michael Brown",
            "specialization": "Cardiologist",
            "experience": "10 years",
            "available": "Tuesday-Saturday 11 AM - 5 PM",
            "room": "Room 203"
        }
    ],

    "orthopedics": [
        {
            "id": "ortho001",
            "name": "Dr. Emily Davis",
            "specialization": "Orthopedic Surgeon",
            "experience": "12 years",
            "available": "Monday-Friday 10 AM - 4 PM",
            "room": "Room 305"
        }
    ],

    "neurology": [
        {
            "id": "neuro001",
            "name": "Dr. John Smith",
            "specialization": "Neurologist",
            "experience": "18 years",
            "available": "Monday-Thursday 8 AM - 1 PM",
            "room": "Room 401"
        }
    ],

    "pediatrics": [
        {
            "id": "ped001",
            "name": "Dr. Lisa Johnson",
            "specialization": "Pediatrician",
            "experience": "9 years",
            "available": "Monday-Saturday 9 AM - 3 PM",
            "room": "Room 108"
        }
    ]
}

        # Track appointments
        self.appointments = []

    @function_tool
    async def get_current_date_and_time(self, context:RunContext) -> str:
        """Get the current date and time"""
        current_datetime=datetime.now().strftime("%B %d, %Y at %I:%M %p")
        return f"The current date and time is {current_datetime}"
    

    @function_tool
    async def search_doctors(self, context: RunContext, department: str) -> str:
        """Search for doctors in a hospital department.

        Args:
            department: The department to search for (e.g., 'Cardiology', 'Neurology', 'Orthopedics', 'Pediatrics')
        """
        department = department.lower()

        if department not in self.doctors:
            return (
                f"Sorry, I couldn't find a {department.title()} department. "
                "Available departments are: Cardiology, Orthopedics, Neurology, and Pediatrics."
            )

        doctors = self.doctors[department]

        result = f"I found {len(doctors)} doctor(s) in the {department.title()} department:\n\n"

        for doctor in doctors:
            result += f"• {doctor['name']}\n"
            result += f"  Specialization: {doctor['specialization']}\n"
            result += f"  Experience: {doctor['experience']}\n"
            result += f"  Available: {doctor['available']}\n"
            result += f"  Room: {doctor['room']}\n"
            result += f"  Doctor ID: {doctor['id']}\n\n"

        return result
    

    @function_tool
    async def book_appointment(
        self,
        context: RunContext,
        doctor_id: str,
        patient_name: str,
        appointment_date: str,
        appointment_time: str,
    ) -> str:
        """Book an appointment with a doctor.

        Args:
            doctor_id: The doctor's ID (e.g., 'card001')
            patient_name: Name of the patient
            appointment_date: Appointment date (e.g., 'July 15, 2026')
            appointment_time: Appointment time (e.g., '10:30 AM')
        """

        # Find the doctor
        doctor = None
        for department in self.doctors.values():
            for d in department:
                if d["id"] == doctor_id:
                    doctor = d
                    break
            if doctor:
                break

        if not doctor:
            return (
                f"Sorry, I couldn't find a doctor with ID {doctor_id}. "
                "Please search for doctors first."
            )

        # Create appointment
        appointment = {
            "appointment_number": f"APT{len(self.appointments) + 1001}",
            "doctor": doctor["name"],
            "specialization": doctor["specialization"],
            "patient": patient_name,
            "date": appointment_date,
            "time": appointment_time,
            "room": doctor["room"],
        }

        self.appointments.append(appointment)

        result = "✓ Appointment booked successfully!\n\n"
        result += f"Appointment Number: {appointment['appointment_number']}\n"
        result += f"Doctor: {appointment['doctor']}\n"
        result += f"Specialization: {appointment['specialization']}\n"
        result += f"Patient: {appointment['patient']}\n"
        result += f"Date: {appointment['date']}\n"
        result += f"Time: {appointment['time']}\n"
        result += f"Consultation Room: {appointment['room']}\n\n"
        result += "Please arrive 15 minutes before your appointment and bring a valid photo ID along with any previous medical records or prescriptions if applicable. We look forward to seeing you."

        return result


async def entrypoint(ctx : agents.JobContext):
    """Entry point for the agent"""

    
    #Configure
    session=AgentSession(
        stt=deepgram.STT(model="nova-2"),
        llm=google.LLM(model="gemini-2.5-flash"),
        tts=elevenlabs.TTS(
            voice_id="EXAVITQu4vr4xnSDxMaL",
            model="eleven_multilingual_v2",
        ),
        vad=silero.VAD.load(),
    )

    #Start the Session
    await session.start(
        room=ctx.room,
        agent=Assistant()
    )

    #Generate Initial Greeting
    await session.generate_reply(
        instructions="""
        Welcome the user to Apollo Hospital.
        Introduce yourself as the hospital's virtual receptionist.
        Politely ask how you can assist them today."""
    )

if __name__=="__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))





