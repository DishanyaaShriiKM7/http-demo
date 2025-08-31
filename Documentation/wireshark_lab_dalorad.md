# Wireshark Beginner Lab – Packet Capture & Analysis (Dalorad Case Study)

## Objective
Learn the basics of Wireshark, inspect TLS/HTTPS traffic, certificates, and POST requests, and observe plaintext HTTP requests in a safe lab environment.

---

## 1. Packet Capture

- Captured traffic on main Kali interface while browsing various sites.
- Observed packet details in the **Packet List**, **Packet Details**, and **Packet Bytes** panes.

---

## 2. TLS / HTTPS Observations

### 2.1 Server Name Indication (SNI)

Example captured packet:
```
4521  57.047439315  172.16.164.163  142.251.67.174  TLSv1.3  729  Client Hello (SNI=www.youtube.com)
```
- Wireshark can show which domain the client attempted to connect to, even with encryption.

---

### 2.2 Certificates

- Observed a certificate issued by **dalorad**.  
- Details:
```
Subject CN: dalorad
Issuer CN: dalorad
Extensions:
  SubjectKeyIdentifier: d4514b0fee89ce858443440cfeb364445503be4e
  SubjectAltName: dNSName=dalorad
```
- Tried checking if the certificate is trusted in Kali:
```bash
ls /etc/ssl/certs/ | grep -i dalorad
```
✅ Result: **No results** → `dalorad` is not trusted by the OS.
- Meaning: Certificate was seen during TLS handshake, but not in the system trust store.

---

## 3. TCP Stream Analysis

- Picked HTTPS packets → followed TCP streams.  
- Observed TLS encrypted traffic: `Cipher Suite: TLS_AES_128_GCM_SHA256`  
- Observed OCSP POST requests:
```
POST /wr2 HTTP/1.1
Host: o.pki.goog
Content-Type: application/ocsp-request
Content-Length: 83
...
HTTP/1.1 200 OK
Content-Type: application/ocsp-response
```
- Content was encrypted/encoded. This is **browser checking certificate validity**, not sensitive user data.

---

## 4. Local Plaintext POST Experiment

### 4.1 Flask Server Setup

```python
from flask import Flask, request

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    print(f"[+] Received login -> username: {username}, password: {password}")
    return f"<h1>Login received for {username}</h1>"

@app.route("/login.html")
def form():
    return '''
    <form method="POST" action="/login">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
```

### 4.2 Observed POST Request

Captured in Wireshark:
```
POST /login HTTP/1.1
Host: 127.0.0.1:8080
Content-Type: application/x-www-form-urlencoded
Content-Length: 29

username=root&password=123456
```
- Successfully observed **plaintext credentials**.  
- Demonstrates how HTTP traffic is easily intercepted by a pentester.

---

## 5. Key Learnings

1. **Wireshark basics:** Capture packets, inspect list/details/bytes panes.  
2. **TLS inspection:** SNI, certificates, cipher suites, OCSP.  
3. **TCP stream analysis:** Follow conversations to see request/response.  
4. **HTTP vulnerabilities:** Plaintext POST requests leak sensitive data.  
5. **Pentesting relevance:** Even encrypted traffic can reveal **metadata**; HTTP traffic exposes actual user input.

---

## 6. Conclusion

- Successfully captured and analyzed live traffic.  
- Observed **dalorad certificate** and its trust status.  
- Practiced following TCP streams and reading POST requests.  
- Built a **safe local lab** to understand credential capture in HTTP.  

✅ Document ready to push as **`Wireshark_Lab_Dalorad.md`** to GitHub.

