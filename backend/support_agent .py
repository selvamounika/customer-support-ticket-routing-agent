from tools.classify import classify_departments;
from tools.assign_priority import assign_priority;
from tools.extract_entities import extract_entities;
from tools.sentiment_analysis import analyze_sentiment;
from tools.search_faq import search_faq;
from tools.response_generation import generate_response;      
def process_ticket(ticket):
    text = ticket["Ticket Description"]
    department = classify_department(text)
    priority = assess_priority(text)
    sentiment = analyze_sentiment(text)
    entities = extract_entities(text)
    faq = search_faq(text)
    escalation = True if sentiment=="Frustrated" and priority=="High" else False
    reasoning = f"{department} issue detected. Priority={priority}. Sentiment={sentiment}"
    log_decision(reasoning)
    response = generate_response(department, faq)
    return {
        "ticket_id": ticket["Ticket ID"],
        "department": department,
        "priority": priority,
        "sentiment": sentiment,
        "entities": entities,
        "suggested_response": response,
        "escalation_required": escalation,
        "reasoning": reasoning
    }
