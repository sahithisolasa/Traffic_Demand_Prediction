from flask import Flask, render_template, request
from predictor import predict_traffic

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = {
            "holiday": request.form["holiday"],
            "temp": float(request.form["temp"]),
            "rain_1h": float(request.form["rain"]),
            "snow_1h": float(request.form["snow"]),
            "clouds_all": int(request.form["clouds"]),
            "weather_main": request.form["weather"],
            "date_time": request.form["datetime"]
        }

        prediction = predict_traffic(data)

        return render_template(
            "result.html",
            prediction=round(prediction, 2)
        )

    except Exception as e:

        return render_template(
            "error.html",
            error=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)