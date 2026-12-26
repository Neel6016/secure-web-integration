# Secure Web Integration Laboratory

## 1. Executive Summary
This project demonstrates a security-by-design Python web application built using the Flask Application Factory pattern. Rather than treating security as an afterthought, defensive controls are embedded directly into the request/response lifecycle to mitigate common web vulnerabilities:
* **Cross-Site Scripting (XSS):** Mitigated via a strict `Content-Security-Policy` (`default-src 'self'`) that blocks unauthorized inline and third-party scripts.
* **Clickjacking:** Prevented by enforcing `X-Frame-Options: DENY`, stopping malicious sites from embedding the application inside hidden `<iframe>` elements.
* **Protocol Downgrade & MITM Attacks:** Mitigated using `Strict-Transport-Security` (HSTS) to enforce encrypted HTTPS transport.
* **MIME-Type Sniffing:** Blocked via `X-Content-Type-Options: nosniff`.
* **Malformed Payload Injection:** Mitigated at the application entry boundary through decorator-based `Content-Type` validation (`@validate_input`).

---

## 2. Architectural Diagram (Hardened OSI Layers)
Security controls are enforced across both the Transport/Session boundary and the Application layer before any request reaches core business logic:

```text
+-------------------------------------------------------------------+
|                        CLIENT (Web Browser)                       |
+-------------------------------------------------------------------+
                 |                                 ^
   1. HTTP POST  |                                 | 4. Response +
      (JSON)     |                                 |    Hardened Headers
                 v                                 |
+-------------------------------------------------------------------+
|  OSI LAYER 6/7: TRANSPORT & PRESENTATION HARDENING                |
|  - Strict-Transport-Security (Enforces HTTPS)                     |
|  - Content-Security-Policy: default-src 'self' (Blocks XSS)       |
|  - X-Frame-Options: DENY (Blocks Clickjacking)                    |
|  - X-Content-Type-Options: nosniff (Blocks MIME Sniffing)         |
+-------------------------------------------------------------------+
                 |                                 ^
                 v                                 |
+-------------------------------------------------------------------+
|  OSI LAYER 7: APPLICATION BOUNDARY (app/security.py)              |
|  - @validate_input decorator inspects Content-Type header         |
|  - Rejects non-JSON payloads immediately with HTTP 400            |
+-------------------------------------------------------------------+
                 |                                 ^
   2. Validated  |                                 | 3. Processed
      Request    |                                 |    Response
                 v                                 |
+-------------------------------------------------------------------+
|  CORE APPLICATION LOGIC (app/routes.py & app/__init__.py)         |
|  - Isolated Flask Application Factory (create_app)                |
|  - Environment secrets managed via python-dotenv (.env)           |
+-------------------------------------------------------------------+
