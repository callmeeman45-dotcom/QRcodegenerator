from flask import Flask,render_template,request
import shutil
app = Flask(__name__)
import qrcode
@app.route("/")
def home():
  return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    value = request.form["User_input"]
    # return f"You entered: {value}"
    img=qrcode.make(value)
    img.save("user_inputQR.png")
    # source_path = "user_inputQR.png"   # original location
    # dest_path = os.path.join(STATIC_FOLDER, "photo.png")
    shutil.move("user_inputQR.png", "static/uploads/user_inputQR.png")
    # shutil.copy(source_path, dest_path)  # copy
# OR
    # shutil.move(source_path, dest_path)  # move

    return render_template("image.html")
    # return "your QR code is on the way"
if __name__ == "__main__":
    app.run(debug=True)
