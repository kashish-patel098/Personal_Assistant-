import os
import datetime as dt

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError  

SCOPE = ['https://www.googleapis.com/auth/calendar']

class Calendar:
    def __init__(self):
        self.cred = None

        if os.path.exists("./Credential/token.json"):
            self.cred = Credentials.from_authorized_user_file("./Credential/token.json", SCOPE)

        if not self.cred :
            if self.cred and self.cred.expired and self.cred.refresh_token:
                self.cred.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    "./Credential/credentials.json", SCOPE)
                self.cred = flow.run_local_server(port=0)

            with open("./Credential/token.json", "w") as token:
                token.write(self.cred.to_json())


    def create_event(self,subject, description, date, month, start_time, end_time, reminders=False, year=2025, color_id=5):
        try:
            service = build("calendar", "v3", credentials=self.cred)

            events = {
                    'summary': subject,
                    'location': 'Gujarat, India',
                    'colorId': color_id,
                    'description': description,
                    'start': {
                        'dateTime': (f'{year}-{month:02d}-{date:02d}T{start_time:02d}:00:00+05:30'),
                        'timeZone': 'Asia/Kolkata',
                    },
                    'end': {
                        'dateTime': (f'{year}-{month:02d}-{date:02d}T{end_time:02d}:00:00+05:30'),
                        'timeZone': 'Asia/Kolkata',
                    },
                    'recurrence': [
                        'RRULE:FREQ=DAILY;COUNT=1'
                    ],
                    'attendees': [
                        {'email': 'patelkashish098@gmail.com'}
                    ],
                    'reminders': {
                        'useDefault': False,
                        'overrides': [
                            {'method': 'email', 'minutes': 24 * 60},  # 1 day before
                            {'method': 'popup', 'minutes': 10}  # 10 minutes before
                        ] if reminders else []
                    }
                }
            event = service.events().insert(calendarId='primary', body=events).execute()
            
            return {
                "event_id": event['id'],
                "summary": event['summary'],
                }
    
        except HttpError as error:
            print(f'An error occurred: {error}')
            return None



    def delete_event(self, event_id):
        try:
            service = build("calendar", "v3", credentials=self.cred)
            service.events().delete(calendarId='primary', eventId=event_id).execute()
        except HttpError as error:
            print(f'An error occurred: {error}')



    def list_events(self, results=10):
        try:
            service = build("calendar", "v3", credentials=self.cred)
            now = dt.datetime.now().isoformat() + 'Z'  
            events_result = service.events().list(calendarId='primary', timeMin=now, maxResults=results, singleEvents=True, orderBy='startTime').execute()

            events = events_result.get('items', [])

            if not events:
                print('\n\nNo upcoming events found.\n\n')
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                start = start.replace('T', ' ')
                start = start.replace('+05:30', '')
                if 'summary' in event:
                    print(f"\nEvent: {event['summary']} at {start}")
                else:
                    print(f"\nEvent at {start} has no summary.")
                
                if 'reminders' in event and 'useDefault' in event['reminders'] and not event['reminders']['useDefault'] and 'overrides' in event['reminders']:
                    for reminder in event['reminders']['overrides']:
                        print(f"    Reminder: {reminder['method']} {reminder['minutes']} minutes before")
                elif 'reminders' in event and event['reminders'].get('useDefault') == True:
                    print("    Using default calendar reminders.")
                else:
                    print("    No specific reminders set for this event.")
        except HttpError as error:
            print(f'An error occurred: {error}')


