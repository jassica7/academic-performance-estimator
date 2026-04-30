import joblib
import os
import pandas as pd

class Predictor:
    def __init__(self, model_path="artifacts/model.pkl", transformer_path="artifacts/transformer.pkl"):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at: {model_path}")
        if not os.path.exists(transformer_path):
            raise FileNotFoundError(f"Transformer not found at: {transformer_path}")

        self.model = joblib.load(model_path)
        self.transformer = joblib.load(transformer_path)

    def predict(self, input_data: dict) -> float:
        try:
            # Convert values to correct types
            df = pd.DataFrame([{
                'study_hours': float(input_data['study_hours']),
                'attendance_percent': float(input_data['attendance_percent']),
                'grasping_power': str(input_data['grasping_power']),
                'motivation_level': str(input_data['motivation_level']),
                'sleep_hours': float(input_data['sleep_hours']),
                'screen_time': float(input_data['screen_time']),
                'extra_curricular_load': str(input_data['extra_curricular_load']),
                'internet_access': str(input_data['internet_access'])
            }])

            # Now safe to transform
            transformed = self.transformer.transform(df)
            prediction = self.model.predict(transformed)[0]
            return round(prediction, 2)

        except Exception as e:
            raise ValueError(f"Prediction failed: {e}")

    def generate_feedback(self, input_data: dict, predicted_score: float) -> str:
        feedback = []

        if float(input_data["study_hours"]) >= 6:
            feedback.append("✅ Great job spending enough time studying!")
        else:
            feedback.append("📚 Try to increase your study time to at least 6 hours/day.")

        if float(input_data["attendance_percent"]) >= 85:
            feedback.append("📝 Excellent attendance!")
        else:
            feedback.append("🎯 Aim for at least 85% attendance to stay consistent.")

        if input_data["grasping_power"] == 'strong':
            feedback.append("🧠 Your grasping power is strong!")
        else:
            feedback.append("🧩 Consider doing concept revision exercises to improve understanding.")

        if input_data["motivation_level"] == 'high':
            feedback.append("🚀 Good motivation level!")
        else:
            feedback.append("🌱 Try setting goals or rewards to boost your motivation.")

        if float(input_data["sleep_hours"]) < 6:
            feedback.append("😴 Try to get at least 6–8 hours of sleep for better focus.")
        elif float(input_data["sleep_hours"]) > 9:
            feedback.append("⏰ Oversleeping can affect productivity—aim for 6–8 hours.")

        if float(input_data["screen_time"]) > 4:
            feedback.append("📵 Reduce screen time spent on distractions like social media or gaming.")

        if input_data["extra_curricular_load"] == 'yes':
            feedback.append("⚖ Try balancing extra-curricular activities with your studies.")

        if input_data["internet_access"] == 'no':
            feedback.append("🌐 Reliable internet access is essential for online resources and learning.")

        if predicted_score >= 85:
            feedback.append(f"🏆 You're predicted to score {predicted_score}. Keep up the fantastic work!")
        elif predicted_score >= 70:
            feedback.append(f"📈 You're predicted to score {predicted_score}. You're doing well, aim a bit higher!")
        else:
            feedback.append(f"📉 Your predicted score is {predicted_score}. Focus on key areas to improve!")

        return "\n".join(feedback)