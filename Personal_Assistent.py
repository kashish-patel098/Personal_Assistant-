from Agents.calendar_ import Calendar
from Agents.text_extracter import TextExtracter
from Agents.voice_tt import VTT
from Agents.text_to_voice import TTVoice
from dotenv import load_dotenv
import datetime as dt
import os
import json as JSON

load_dotenv()
GeminiAPI = os.getenv('GeminiAPI')
RapidAPI = os.getenv('RapidAPI')
created_event_id = []

class PersonalAssistant:
    def __init__(self):
        self.calendar = Calendar()
        self.text_extracter = TextExtracter(api_key=GeminiAPI)
        self.voice_to_text = VTT()
        self.text_to_voice = TTVoice()

    def process_audio(self, audio_file):
        text = self.voice_to_text.convert(audio_file)
        intent_data = self.text_extracter.extract_intent(text)
        start = intent_data.text.find('```')
        end = intent_data.text.find('}\n```')
        data_ = intent_data.text[start + 7:end + 1]
        data = JSON.loads(data_)
        return data
    
    def handle_intent(self, intent_data):
        intent = intent_data.get('intent')
        print(f"\n\n\t\t\t\tHandling intent: {intent}\n\n")
        slots = intent_data.get('slots', {})

        if intent == 'create_calendar_event':
            subject = slots.get('subject', 'No Subject')
            description = slots.get('description', '')
            date = int(slots.get('date', dt.datetime.now().day))
            month = int(slots.get('month', dt.datetime.now().month))
            start_time = int(slots.get('start_time',  dt.datetime.now().hour))
            end = [int(slots.get('end_time')) if slots.get('end_time') else start_time + 1]
            end_time = end[0]
            reminders = slots.get('reminder', False)
            year = int(slots.get('year', 2025))
            color_id = 7

            event = self.calendar.create_event(subject, description, date, month, start_time, end_time, reminders, year, color_id)
            
            if event is None:
                return "\n\nFailed to create the event. Please check the error message above."
                
            created_event_id.append({
                "event_id": event['event_id'],
                "summary": event['summary'],
            })
            return f"\n\nEvent '{subject}' created successfully."
    
        elif intent == 'cancel_event':
            subject = slots.get('subject')
            for event in created_event_id:
                if event['summary'] == subject:
                    event_id = event['event_id']
                    self.calendar.delete_event(event_id)
                    created_event_id.remove(event)
                    return f"\n\n'{event['summary']}' event cancelled successfully.\n\n"
            
        elif intent == 'check_events':
            results = int(slots.get('results', 10))
            print("\nFetching upcoming events...\n------------------------------\n")
            list_event =  self.calendar.list_events(results=results)
            return f"Here are the upcoming events: {list_event}"
        else:
            return f"\n\nIntent '{intent}' not handled yet.\n\n"
        

    def response(self, response_data):
        self.text_to_voice.speak(response_data)
        return response_data
        




"""Example usage of the assistant"""

# ps = PersonalAssistant()
# al = ps.process_audio("Data/Schedule_event_1_1_2026.wav")
# kl = ps.handle_intent(al)
# ap = ps.response(kl)

# ll = ps.process_audio("Data/Audio-9_5_2025 (4).wav")
# pp = ps.handle_intent(ll)
# pl = ps.response(pp)

# print(ap)
# print(pl)
# print(created_event_id)
   