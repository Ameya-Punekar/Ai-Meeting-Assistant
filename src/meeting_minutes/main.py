from pydantic import BaseModel
from crewai.flow.flow import Flow, listen, start
from google import genai
from dotenv import load_dotenv
from pathlib import Path
from pydub import AudioSegment
from pydub.utils import make_chunks
from pathlib import Path
from crews.meeting_minutes_crew.meeting_minutes_crew import MeetingDocumentationCrew
from crews.gmailcrew.gmailcrew import EmailDraftingCrew
load_dotenv()

gemini_api_client = genai.Client()

class AudioTranscriptionWorkflowState(BaseModel):
    audio_transcription_text: str =""
    generated_meeting_documentation: str = ""


class AudioMeetingAnalysisWorkflow(Flow[AudioTranscriptionWorkflowState]):

    @start()
    def execute_audio_to_text_transcription(self):
        print("[WORKFLOW INITIATED] Starting audio transcription process using Gemini AI model")

        current_script_directory = Path(__file__).parent
        earnings_call_audio_filepath = str(current_script_directory / "EarningsCall.wav")
        
        # Load the audio file
        loaded_audio_segment = AudioSegment.from_file(earnings_call_audio_filepath, format="wav")
        
        # Define chunk length in milliseconds (e.g., 1 minute = 60,000 ms)
        audio_chunk_duration_milliseconds = 60000
        audio_chunks_list = make_chunks(loaded_audio_segment, audio_chunk_duration_milliseconds)

        # Transcribe each chunk
        complete_transcription_text = ""
        for chunk_index, audio_chunk in enumerate(audio_chunks_list):
            print(f"[TRANSCRIPTION IN PROGRESS] Processing audio chunk {chunk_index+1} of {len(audio_chunks_list)} using Gemini Flash model")
            temporary_chunk_filepath = f"audio_chunk_{chunk_index}.wav"
            audio_chunk.export(temporary_chunk_filepath, format="wav")
            
            # Upload chunk to Gemini
            uploaded_audio_file = gemini_api_client.files.upload(file=temporary_chunk_filepath)
            
            # Generate transcript for this chunk
            transcription_generation_prompt = 'Generate a detailed transcript of the speech in this audio file.'
            gemini_transcription_response = gemini_api_client.models.generate_content(
                model='gemini-2.5-flash-lite',
                contents=[transcription_generation_prompt, uploaded_audio_file]
            )
            
            complete_transcription_text += gemini_transcription_response.text + " "

        self.state.audio_transcription_text = complete_transcription_text
        print(f"[TRANSCRIPTION COMPLETED] Full audio transcription generated successfully: {self.state.audio_transcription_text[:200]}...")
        

    @listen(execute_audio_to_text_transcription)
    def orchestrate_meeting_documentation_generation(self):
        print("[DOCUMENTATION PHASE] Initiating AI crew for comprehensive meeting documentation generation")
        
        meeting_documentation_crew_instance = MeetingDocumentationCrew()

        transcription_data_inputs = {
            "transcript": self.state.audio_transcription_text
        }
        generated_documentation_output = meeting_documentation_crew_instance.crew().kickoff(inputs=transcription_data_inputs)
        self.state.generated_meeting_documentation = generated_documentation_output

    @listen(orchestrate_meeting_documentation_generation)
    def dispatch_email_with_meeting_summary(self):
        print("[EMAIL DISPATCH PHASE] Preparing to send meeting documentation via Gmail using AI email drafting crew")

        email_drafting_crew_instance = EmailDraftingCrew()

        email_content_inputs = {
            "body": self.state.generated_meeting_documentation
        }
        
        email_dispatch_result = email_drafting_crew_instance.crew().kickoff(inputs=email_content_inputs)
        print(f"[EMAIL DISPATCH COMPLETED] Email drafting crew execution result: {email_dispatch_result}")
def initialize_and_execute_workflow():
    audio_meeting_analysis_workflow = AudioMeetingAnalysisWorkflow()
    audio_meeting_analysis_workflow.plot()
    audio_meeting_analysis_workflow.kickoff()


if __name__ == "__main__":
    initialize_and_execute_workflow()
