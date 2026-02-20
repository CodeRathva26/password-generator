from flask import Flask, render_template_string, request
import random
import string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Chikabhai Password Generator</title>
<style>
body { font-family: Arial; text-align: center; margin-top: 50px; }
input { padding: 10px; margin: 10px; }
button { padding: 10px 20px; }
</style>
</head>
<body>
<h1>Chikabhai Password Generator</h1>

<form method="post">
<input type="number" name="length" placeholder="Password length" required>
<br>
<input type="number" name="count" placeholder="How many passwords?" required>
<br>
<button type="submit">Generate</button>
</form>

{% if passwords %}
<h2>Generated Passwords:</h2>
{% for p in passwords %}
<p>{{ p }}</p>
{% endfor %}
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    passwords = []
    if request.method == "POST":
        length = int(request.form["length"])
        count = int(request.form["count"])
        characters = string.ascii_letters + string.digits + string.punctuation
        for _ in range(count):
            password = ''.join(random.choice(characters) for _ in range(length))
            passwords.append(password)
    return render_template_string(HTML, passwords=passwords)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
