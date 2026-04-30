from flask import Flask, render_template, request
from src.inference import Predictor

app = Flask(__name__)
predictor = Predictor()

def is_valid_number(value, min_val=None, max_val=None):
    try:
        num = float(value)
        if min_val is not None and num < min_val:
            return False
        if max_val is not None and num > max_val:
            return False
        return True
    except ValueError:
        return False

@app.route("/", methods=["GET", "POST"])
def predict():
    result = None
    feedback = None
    error_message = None
    user_input = {}

    if request.method == "POST":
        try:
            print("🔥 Raw form input:", request.form)

            user_input = {
                "study_hours": request.form.get("study_hours"),
                "attendance_percent": request.form.get("attendance_percent"),
                "grasping_power": request.form.get("grasping_power"),
                "motivation_level": request.form.get("motivation_level"),
                "sleep_hours": request.form.get("sleep_hours"),
                "screen_time": request.form.get("screen_time", ""),
                "extra_curricular_load": request.form.get("extra_curricular_load"),
                "internet_access": request.form.get("internet_access")
            }

            # Check if any value is missing
            if "" in user_input.values():
                raise ValueError("⚠ Please fill in all the fields.")

            # Validate numeric fields
            if not all([
                is_valid_number(user_input["study_hours"], 0, 12),
                is_valid_number(user_input["attendance_percent"], 0, 100),
                is_valid_number(user_input["sleep_hours"], 0, 12),
                is_valid_number(user_input["screen_time"], 0, 12)
            ]):
                raise ValueError("⚠ Please enter realistic values for all numeric inputs.")

            # Map input to model-friendly values
            input_data = {
                "study_hours": float(user_input["study_hours"]),
                "attendance_percent": float(user_input["attendance_percent"]),
                "grasping_power": {"slow": 4, "moderate": 6, "strong": 9}[user_input["grasping_power"]],
                "motivation_level": {"low": 3, "medium": 6, "high": 9}[user_input["motivation_level"]],
                "sleep_hours": float(user_input["sleep_hours"]),
                "screen_time": float(user_input["screen_time"]),
                "extra_curricular_load": 1 if user_input["extra_curricular_load"] == "yes" else 0,
                "internet_access": 1 if user_input["internet_access"] == "yes" else 0
            }

            print("✅ Cleaned Input for Model:", input_data)

            result = predictor.predict(input_data)
            feedback = predictor.generate_feedback(input_data, result)

        except Exception as e:
            print("❌ Exception occurred:", e)
            error_message = str(e) if "Please" in str(e) else "An error occurred during prediction. Please try again."

    return render_template("index.html", prediction=result, feedback=feedback, error=error_message, user_input=user_input)

if __name__ == "__main__":
    app.run(debug=True)