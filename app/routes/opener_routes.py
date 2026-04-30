from flask import Blueprint, request, jsonify
# Pastikan nama file service kamu sudah diubah menjadi opener_service.py
from app.services.opener_service import create_openers, get_all_openers

# Ubah nama blueprint menjadi opener
opener_bp = Blueprint("opener", __name__)

@opener_bp.route("/openers/generate", methods=["POST"])
def generate():
    data = request.get_json()
    letter_type = data.get("letter_type")
    recipient = data.get("recipient")
    context = data.get("context")
    tone = data.get("tone")

    # Validasi kelengkapan 4 parameter wajib
    if not letter_type:
        return jsonify({"error": "letter_type is required"}), 400
    if not recipient:
        return jsonify({"error": "recipient is required"}), 400
    if not context:
        return jsonify({"error": "context is required"}), 400
    if not tone:
        return jsonify({"error": "tone is required"}), 400

    try:
        # Panggil fungsi dari service
        result = create_openers(letter_type, recipient, context, tone)
        
        # Kembalikan response yang rapi
        return jsonify({
            "letter_type": letter_type,
            "recipient": recipient,
            "context": context,
            "tone": tone,
            "total_generated": len(result),
            "data": result
        }), 201 # 201 Created
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@opener_bp.route("/openers", methods=["GET"])
def get_all():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    
    # Menangkap filter jenis surat dari URL (contoh: /openers?type=lamaran)
    letter_type_filter = request.args.get("type", type=str) 

    try:
        data = get_all_openers(page=page, per_page=per_page, letter_type_filter=letter_type_filter)
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500