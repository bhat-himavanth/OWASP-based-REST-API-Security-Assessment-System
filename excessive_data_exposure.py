import requests

class ExcessiveDataExposureScanner:

    def __init__(self, base_url):
        self.base_url = base_url

        # Define sensitive keywords
        self.sensitive_keywords = [
            "password", "token", "secret", "key",
            "email", "ssn", "credit", "card",
            "internal", "auth"
        ]

        # Expected fields (customize based on endpoint)
        self.expected_fields = ["id", "name", "price"]

    #AUTO TOKEN EXTRACTION
    def get_auth_token(self, email, password):

        login_url = self.base_url + "/rest/user/login"

        payload = {
            "email": email,
            "password": password
        }

        try:
            res = requests.post(login_url, json=payload)
            data = res.json()

            token = data.get("authentication", {}).get("token")

            if token:
                print(f"[+] Token extracted for {email}")
                return token
            else:
                print(f"[!] Token not found for {email}")
                return None

        except Exception as e:
            print(f"[!] Login error: {e}")
            return None

    #  Extract all keys recursively
    def extract_keys(self, obj, parent=""):
        keys = []

        if isinstance(obj, dict):
            for k, v in obj.items():
                full_key = f"{parent}.{k}" if parent else k
                keys.append(full_key)
                keys.extend(self.extract_keys(v, full_key))

        elif isinstance(obj, list):
            for item in obj:
                keys.extend(self.extract_keys(item, parent))

        return keys

    #  Scan with token
    # def scan_endpoint(self, endpoint, token):
    #
    #     url = self.base_url + endpoint
    #
    #     headers = {
    #         "Authorization": f"Bearer {token}"
    #     }
    #
    #     print(f"\n[+] Scanning Endpoint: {url}")
    #
    #     try:
    #         response = requests.get(url, headers=headers)
    #         data = response.json()
    #     except Exception as e:
    #         print(f"[!] Error: {e}")
    #         return None
    #
    #     # Handle list response
    #     if isinstance(data, list) and len(data) > 0:
    #         data = data[0]
    #
    #     # Extract all fields
    #     all_fields = self.extract_keys(data)
    #
    #     # Identify sensitive fields
    #     sensitive_fields = []
    #     for field in all_fields:
    #         for keyword in self.sensitive_keywords:
    #             if keyword.lower() in field.lower():
    #                 sensitive_fields.append(field)
    #
    #     # Identify excessive fields
    #     excessive_fields = [
    #         field for field in all_fields
    #         if field not in self.expected_fields
    #     ]
    #
    #     # Final vulnerable fields
    #     vulnerable_fields = [
    #         field for field in excessive_fields
    #         if field in sensitive_fields
    #     ]
    #
    #     #  Result
    #     if vulnerable_fields:
    #         print("[!] Excessive Data Exposure Detected")
    #     else:
    #         print("[+] No Excessive Data Exposure")
    #
    #     print("→ Total Fields:", all_fields)
    #     print("→ Sensitive Fields:", sensitive_fields)
    #     print("→ Exposed Fields:", vulnerable_fields)
    #
    #     return {
    #         "endpoint": endpoint,
    #         "status": "Vulnerable" if vulnerable_fields else "Safe",
    #         "exposed_fields": vulnerable_fields
    #     }
    def scan_endpoint(self, endpoint, token, method="GET", payload=None):

        url = self.base_url + endpoint

        headers = {
            "Authorization": f"Bearer {token}"
        }

        print(f"\n[+] Scanning Endpoint: {url}")

        try:
            if method == "GET":
                response = requests.get(url, headers=headers)

            elif method == "POST":
                response = requests.post(url, headers=headers, json=payload)

            elif method == "PUT":
                response = requests.put(url, headers=headers, json=payload)

            elif method == "DELETE":
                response = requests.delete(url, headers=headers)

            else:
                print("[!] Unsupported method")
                return None

            #  FIX: Handle non-JSON response safely
            try:
                data = response.json()
            except:
                print("[!] Response is not JSON")
                return None

        except Exception as e:
            print(f"[!] Error: {e}")
            return None

        if isinstance(data, list) and len(data) > 0:
            data = data[0]

        all_fields = self.extract_keys(data)

        sensitive_fields = [
            field for field in all_fields
            if any(k in field.lower() for k in self.sensitive_keywords)
        ]

        excessive_fields = [
            field for field in all_fields
            if field not in self.expected_fields
        ]

        vulnerable_fields = [
            field for field in excessive_fields
            if field in sensitive_fields
        ]

        if vulnerable_fields:
            print("[!] Excessive Data Exposure Detected")
        else:
            print("[+] No Excessive Data Exposure")

        return {
            "endpoint": endpoint,
            "status": "Vulnerable" if vulnerable_fields else "Safe",
            "exposed_fields": vulnerable_fields
        }