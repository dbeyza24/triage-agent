from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator

class TriageState(TypedDict):
    # Mesaj geçmişi
    chat_history: Annotated[Sequence[BaseMessage], operator.add]
    
    # Hastanın ana şikayeti ve konuşmalar
    patient_complaint: str
    
    # Şikayetin yeterince netleşip netleşmediğini belirten bayrak
    is_clarified: bool
    
    # İstenebilecek ek soruların geçici olarak tutulduğu yer
    clarification_question: str
    
    # RAG'den gelen tıbbi literatür / vaka örneği
    medical_context: str
    
    # Son karar (Poliklinik yönlendirmesi)
    final_decision: str
    
    # Bir sonraki çalışacak düğümü yönlendirmek için
    next_node: str
