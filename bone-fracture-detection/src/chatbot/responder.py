class ChatbotResponder:
    def __init__(self, knowledge_base):
        self.knowledge_base = knowledge_base

    def get_response(self, query):
        # Process the query and return an appropriate response
        if "fracture" in query.lower():
            return self.knowledge_base.get_fracture_info()
        elif "symptoms" in query.lower():
            return self.knowledge_base.get_symptoms_info()
        elif "treatment" in query.lower():
            return self.knowledge_base.get_treatment_info()
        else:
            return "I'm sorry, I don't have information on that topic. Please ask about fractures, symptoms, or treatments."