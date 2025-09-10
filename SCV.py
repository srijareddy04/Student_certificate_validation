 import base64
 from io import BytesIO
 from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
 from index import BlockChain
 import json
 app = Flask(__name__)
 app.secret_key = "alkdjfalkdjf"
 @app.route("/")
 def welcome():
 return render_template('welcome.html')
 @app.route("/home")
 def home():
 if session.get("user"):
 return render_template('home.html')
 else:
 flash("Please login to access Verifier")
 return redirect(url_for('login'))
 @app.route("/login", methods=["POST", "GET"])
 def login():
 if request.method == "POST":
 user = request.form["username"]
 pswd = request.form["password"]
 if user == "Admin" and pswd == "password":
 session["user"] = "Admin"
 return redirect(url_for("admin"))
else:
 flash("Invalid Login details")
 return redirect(url_for('login'))
 else:
 return render_template('login.html')
 @app.route("/verify/<kid>", methods=["GET"])
 def verify(kid):
 return render_template('verify.html', keyId=kid)
 def getBlockByKey(key):
 nodes = ["N1", "N2", "N3", "N4"]
 data = []
 for node in nodes:
 with open(f'./NODES/{node}/blockchain.json', 'r') as bfile:
 data.append(bfile.read())
 if all(key in d for d in data):
 with open('./NODES/N1/blockchain.json', 'r') as bfile:
 for x in bfile:
 if key in x:
 a = json.loads(x)["data"].replace("'", "\"")
 return json.loads(a)
 return None
 @app.route("/verify", methods=["POST"])
 def success():
 key = request.form["keyId"]
 block = getBlockByKey(key)
if block:
 return render_template('success.html', **block, keyId=key)
 else:
 return render_template('fraud.html')
 @app.route("/addcertificate", methods=["POST", "GET"])
 def addcertificate():
 if request.method == "POST":
 file = request.files['certfile']
 if not file.filename.endswith('.pdf'):
 flash("Only PDF files are supported")
 return redirect(url_for('certificate'))
 certfile = base64.b64encode(file.read()).decode()
 bc = BlockChain()
 bc.addCertificate(**request.form, certfile=certfile)
 flash("Certificate added successfully to the Blockchain")
 return redirect(url_for('home'))
 return redirect(url_for('home'))
 @app.route("/admin")
 def admin():
 if session.get("user") == "Admin":
 return render_template('admin.html')
 return redirect(url_for('login'))
 @app.route("/verifyNodes")
 def verifyNodes():
 bc = BlockChain()
 if bc.isBlockchainValid():
flash("All Nodes of Blockchain are valid")
 else:
 flash("Blockchain Nodes are not valid")
 return redirect(url_for('home')
 @app.route("/certificate")
 def certificate():
 return render_template('CertificatePage.html')
 @app.route("/logout")
 def logout():
 session["user"] = ""
 return redirect(url_for('login'))
 @app.route("/files/<path:keyId>", methods=["POST", "GET"])
 def files(keyId):
 block = getBlockByKey(keyId)
 if block:
 bytes_stream = BytesIO(base64.b64decode(block["certfile"]))
 return send_file(bytes_stream, download_name='certificate.pdf', as_attachment=True)
 return redirect(url_for('home'))
 if __name__ == "__main__":
 app.run(debug=True)
