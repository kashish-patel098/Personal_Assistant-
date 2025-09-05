from google import genai

class TextExtracter:
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.client = genai.Client(api_key=self.api_key)

    def extract_intent(self, user_text):
        response = self.client.models.generate_content(
        model="gemini-2.5-flash", contents=''' 
        You are an AI assistant for a Smart Virtual Personal Assistant. 
        Your job is to:
        1. Identify the user's intent from the predefined list.
        2. Extract important structured information (slots) from the user input.

        ## Intents:
        1. set_reminder - Create a reminder or to-do.
        2. check_events - Check upcoming events.
        3. create_calendar_event - Schedule an event in the calendar.
        4. cancel_event - Cancel an existing event.
        
        ## For create_calendar_event (and similar):
        Extract:
        - start_time: Event start time in 24-hour HH format
        - end_time: Event end time in 24-hour HH format (if not provided, leave empty)
        - date: Day of the month in DD format
        - month: Month name in number formate MM (e.g., 01 for January, 02 for February, etc.)
        - year: YYYY format
        - subject: Event title or subject
        - description: Event details or notes
        - reminder: true or false (if user explicitly wants a reminder)
        - results: Number of results to print list of upcoming events 

        ## Important Notes:

        1. If the user does not specify certain details, use the current date and time as defaults.

          Every time use current year 2025 if year is not mentioned in input.
          Every time use current month if month is not mentioned in input.
          Every time use current date if date is not mentioned in input.
          if tomorrow mentioned in input as a day then use tomorrow date.

        2. If the input does not provide some details, leave them as an empty string ("").

        ## Output format:
        Respond **only** in valid JSON with these keys:
        - intent: string (one of the above)
        - slots: object with the extracted fields as keys (see above for create_calendar_event)  
          If the intent is not create_calendar_event, slots can be empty or only contain relevant fields.

        ## Examples:

        User Input: "Schedule meeting with Sarah on Friday at 2pm until 3pm. Remind me 10 minutes before."
        {
          "intent": "create_calendar_event",
          "slots": {
            "start_time": "14",
            "end_time": "15",
            "date": "15",
            "month": "08",
            "year": "2025",
            "subject": "Meeting with Sarah",
            "description": "Meeting with Sarah on Friday",
            "reminder": true,
            "results": None
          }
        }

        User Input: "Remind me to call John tomorrow at 3pm"
        {
          "intent": "set_reminder",
          "confidence": 0.95,
          "slots": {
            "start_time": "15",
            "date": "13",
            "month": "08",
            "year": "2025",
            "subject": "Call John",
            "description": "Reminder to call John tomorrow",
            "reminder": true,
            "results": None
          }
        }

        User Input: "Give list of 10 upcoming events"
        {
          "intent": "check_events",
          "slots": {'results': "10"}
        }

        User Input: "Give list of 5 upcoming events"
        {
          "intent": "check_events",
          "slots": {'results': "5"}
        }

        User Input: "Give list of upcoming events"
        {
          "intent": "check_events",
          "slots": {'results': "10"}
        }

        ## Classify this input:
        User Input: '''f'{user_text}'
        )
        
        return response
    


# t = TextExtracter('AIzaSyAiTmz1FLkq6hium3UckZQ6nK4ud_na0Dw')
# print(t.extract_intent("schedule a meeting with kk tomorrow at ten am to discuss the project"))
