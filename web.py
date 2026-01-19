from flask import Flask, request, render_template_string
import os

PASSWORD = "dkhoine"
UPLOAD_FOLDER = "uploads"
LATEST_IMAGE = "latest.jpg"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)

HTML = """
<h2>Upload thời khoá biểu</h2>
<form method="post" enctype="multipart/form-data">
  <input type="password" name="password" placeholder="Mật khẩu"><br><br>
  <input type="file" name="image"><br><br>
  <button type="submit">Upload</button>
</form>
<p>{{msg}}</p>
"""

@app.route("/", methods=["GET", "POST"])
def upload():
    msg = ""
    if request.method == "POST":
        if request.form.get("password") != PASSWORD:
            msg = "❌ Sai mật khẩu"
        else:
            file = request.files.get("image")
            if file:
                path = os.path.join(UPLOAD_FOLDER, LATEST_IMAGE)
                file.save(path)
                msg = "✅ Upload thành công – TKB đã cập nhật"
            else:
                msg = "❌ Chưa chọn ảnh"
    return render_template_string(HTML, msg=msg)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
