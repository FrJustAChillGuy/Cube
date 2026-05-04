from flask import Flask, request, jsonify
import kociemba

app = Flask(__name__)

@app.route("/")
def home():
    return "Rubik's Cube Solver API is running!"

@app.route("/solve", methods=["POST"])
def solve():
    data = request.get_json()

    # Expecting cube string
    cube_string = data.get("cube")

    if not cube_string:
        return jsonify({"error": "Missing cube string"}), 400

    try:
        solution = kociemba.solve(cube_string)
        return jsonify({
            "solution": solution,
            "moves": solution.split()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
