import os
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from ultralytics import YOLO  # <--- NEW: Import YOLO
import cv2

app = Flask(__name__)

# CONFIGURATION
# Define where to save uploaded images
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Allowed file extensions (security)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

#Load the model
model = YOLO('models/yolo26n.pt')

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 1. Run YOLO
        results = model(filepath)
        result = results[0]
        
        # 2. Draw the boxes (This creates a new image in memory)
        # result.plot() returns a numpy array (BGR format, like OpenCV uses)
        annotated_frame = result.plot()
        
        # 3. Save the annotated image
        # We'll save it as "filename_yolo.jpg" to keep the original safe
        output_filename = 'yolo_' + filename
        output_filepath = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        cv2.imwrite(output_filepath, annotated_frame)
        
        # 4. Process textual data (same as before)
        detections = []
        for box in result.boxes:
            class_id = int(box.cls[0])
            detections.append({
                'class': model.names[class_id],
                'confidence': round(float(box.conf[0]), 2),
                'bbox': box.xyxy[0].tolist()
            })
        
        # 5. Return JSON with the link to the NEW image
        return jsonify({
            'message': 'Detection successful',
            'original_image': f"/static/uploads/{filename}",
            'result_image': f"/static/uploads/{output_filename}",  # <--- The Frontend will need this!
            'predictions': detections
        }), 200
        
    return jsonify({'error': 'File type not allowed'}), 400
        


if __name__ == '__main__':
    app.run(debug=True)