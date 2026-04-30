from app.extensions import SessionLocal
from app.models.opener import Opener, OpenerRequest
from app.services.llm_service import generate_from_llm # Nama harus matching!
from app.utils.parser import parse_llm_response

def create_openers(letter_type: str, recipient: str, context: str, tone: str):
    session = SessionLocal()
    try:
        prompt = f"""
        Dalam format JSON, buatlah 3 hingga 5 pilihan kalimat pembuka profesional untuk surat/email.
        Detail:
        - Jenis Surat: {letter_type}
        - Nama Penerima: {recipient}
        - Konteks: {context}
        - Gaya Bahasa: {tone}

        Format Output: {{"data": ["kalimat 1", "kalimat 2"]}}
        """

        # Memanggil fungsi yang sudah kita perbaiki di llm_service
        result = generate_from_llm(prompt)
        openers_list = parse_llm_response(result)

        req_log = OpenerRequest(
            letter_type=letter_type,
            recipient=recipient,
            context=context,
            tone=tone
        )
        session.add(req_log)
        session.commit()

        saved = []
        for text in openers_list:
            m = Opener(content=text, request_id=req_log.id)
            session.add(m)
            saved.append(text)

        session.commit()
        return saved
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

# Jangan lupa tambahkan fungsi get_all juga jika belum ada
def get_all_openers(page: int = 1, per_page: int = 10, letter_type_filter: str = None):
    session = SessionLocal()
    try:
        query = session.query(Opener).join(OpenerRequest)
        if letter_type_filter:
            query = query.filter(OpenerRequest.letter_type == letter_type_filter)
        
        data = query.order_by(Opener.id.desc()).offset((page-1)*per_page).limit(per_page).all()
        
        return {
            "page": page,
            "per_page": per_page,
            "data": [
                {
                    "id": o.id,
                    "content": o.content,
                    "letter_type": o.request_info.letter_type,
                    "recipient": o.request_info.recipient,
                    "created_at": o.created_at.isoformat()
                } for o in data
            ]
        }
    finally:
        session.close()