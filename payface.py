from flask import Flask, request, jsonify, render_template, send_from_directory
import face_recognition
import numpy as np
import base64
import cv2
import os
import json
from datetime import datetime

app = Flask(__name__)
app.static_folder = 'static'

USER_PIN = "7777"  

KNOWN_FACES_DIR = 'C:/Users/USER/PycharmProjects/PythonProject1/Captured_Images/image_me'

known_encodings = []
known_names = []

for filename in os.listdir(KNOWN_FACES_DIR):
    if filename.lower().endswith(('.jpg', '.png', '.jpeg')):
        image_path = os.path.join(KNOWN_FACES_DIR, filename)
        image = face_recognition.load_image_file(image_path)
        encodings = face_recognition.face_encodings(image)
        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(os.path.splitext(filename)[0])
        else:
            print(f"No face detected in the image: {filename}")

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/offers')
def offers():
    return render_template('offers.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/pay')
def pay():
    return render_template('pay.html', time='12:00', transaction='TX123', amount='20.00')

@app.route('/index2')
def index2():
    return render_template('index2.html')

@app.route('/verify-pin', methods=['POST'])
def verify_pin():
    data = request.get_json()
    entered_pin = data.get('pin', '')
    
    if entered_pin == USER_PIN:
        return jsonify({'valid': True, 'message': 'PIN verified successfully'})
    else:
        return jsonify({'valid': False, 'message': 'Invalid PIN'})

@app.route('/process-payment', methods=['POST'])
def process_payment():
    data = request.get_json()
    amount = float(data.get('amount', 0))
    transaction = data.get('transaction', '')
    time = data.get('time', '')
    items = data.get('items', [])
    
    try:
        payment_record = {
            'transaction': transaction,
            'amount': amount,
            'time': time,
            'items': items,
            'timestamp': datetime.now().isoformat()
        }
        
        with open(f'payment_{transaction}.json', 'w', encoding='utf-8') as f:
            json.dump(payment_record, f, ensure_ascii=False, indent=2)
        
        return jsonify({
            'success': True, 
            'message': 'Payment processed successfully',
            'transaction_id': transaction
        })
        
    except Exception as e:
        return jsonify({
            'success': False, 
            'message': f'Payment processing failed: {str(e)}'
        })

@app.route('/payment-success')
def payment_success():
    transaction = request.args.get('transaction', '')
    amount = request.args.get('amount', '')
    time = request.args.get('time', '')
    return render_template('pay.html', transaction=transaction, amount=amount, time=time)

@app.route('/verify-face', methods=['POST'])
def verify_face():
    data = request.get_json()
    img_data = data['image']

    img_str = img_data.split(",")[1]

    img_bytes = base64.b64decode(img_str)

    nparr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_img)
    if len(face_locations) == 0:
        return jsonify({'match': False, 'message': 'No face was found in the image'})

    face_encodings = face_recognition.face_encodings(rgb_img, face_locations)

    for face_encoding in face_encodings:
        results = face_recognition.compare_faces(known_encodings, face_encoding)
        if True in results:
            index = results.index(True)
            name = known_names[index]
            return jsonify({'match': True, 'message': f'Identity verified: {name}'})

    return jsonify({'match': False, 'message': 'Face not recognized. Please try again'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)