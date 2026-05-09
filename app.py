import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

# إعداد السيرفر
app = Flask(__name__)
CORS(app) # ضروري للسماح للمتصفح بالاتصال بالبايثون

# إعداد الذكاء الاصطناعي (ضع مفتاحك هنا)
API_KEY = "AIzaSy...DbJc" 
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

@app.route('/get_ai_advice', methods=['POST'])
def get_ai_advice():
    try:
        data = request.json
        weight = data.get('weight', 70)
        height = data.get('height', 170)
        age = data.get('age', 17)
        goal = data.get('goal', "تحسين اللياقة")

        # صياغة الطلب للذكاء الاصطناعي بأسلوب احترافي
        prompt = f"""
        أنت مدرب رياضي ذكي وخبير تغذية. 
        المستخدم: بشير، طالب علمي، يزن {weight}kg وطوله {height}cm.
        هدفه الحالي: {goal}.
        أعطه نصيحة واحدة قوية ومختصرة جداً باللغة العربية (لهجة بيضاء مفهومة) 
        تتعلق بكيفية تحقيق هدفه بناءً على وزنه، واجعلها تبدو كأنك تعرفه شخصياً.
        """

        response = model.generate_content(prompt)
        
        # حساب السعرات والماكروز برمجياً لإرسالها مع النصيحة
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
        calories = int(bmr * 1.55)
        
        return jsonify({
            "status": "success",
            "advice": response.text,
            "calories": calories,
            "protein": weight * 2,
            "carbs": int((calories * 0.5) / 4),
            "fats": int((calories * 0.25) / 9)
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == '__main__':
    print("🚀 VitalForce AI Server is running on http://127.0.0.1:5000")
    app.run(port=5000)