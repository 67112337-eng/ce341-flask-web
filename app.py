from flask import Flask, render_template, url_for

app = Flask(__name__)

# ----------------------
# หน้า Home "/"
# ----------------------
@app.route("/")
def home():
    student_name = "Pawarit Pachpikart"
    display_id = "67XX2337"
    github_url = "https://github.com/your-username/your-repo"
    dockerhub_url = "https://hub.docker.com/r/your-dockerhub-account/your-image"

    return render_template(
        "home.html",
        student_name=student_name,
        display_id=display_id,
        github_url=github_url,
        dockerhub_url=dockerhub_url,
    )

# ----------------------
# หน้า Git "/git"
# ----------------------
@app.route("/git")
def git_page():
    return render_template("git.html")

# ----------------------
# หน้า Docker "/docker"
# ----------------------
@app.route("/docker")
def docker_page():
    return render_template("docker.html")

# ----------------------
# จุดเริ่มรันแอป
# ----------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
