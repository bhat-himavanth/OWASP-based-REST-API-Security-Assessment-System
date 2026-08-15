# import requests
#
#
# class BrokenAuthScanner:
#
#     def __init__(
#         self,
#         base_url: str,
#         login_endpoint: str,
#         protected_endpoint: str,
#         credentials: dict,
#         token_key: str = "token",
#         auth_type: str = "Bearer",
#         method: str = "GET"
#     ):
#         self.base_url = base_url.rstrip("/")
#         self.login_endpoint = login_endpoint
#         self.protected_endpoint = protected_endpoint
#         self.credentials = credentials
#         self.token_key = token_key
#         self.auth_type = auth_type
#         self.method = method.upper()
#         self.token = None
#
#     # -----------------------------
#     # Authenticate
#     # -----------------------------
#     def authenticate(self) -> bool:
#         try:
#             login_url = f"{self.base_url}{self.login_endpoint}"
#
#             response = requests.post(login_url, json=self.credentials, timeout=5)
#
#             if response.status_code != 200:
#                 print("[-] Login failed")
#                 return False
#
#             self.token = response.json().get(self.token_key)
#
#             if not self.token:
#                 print("[-] Token not found in response")
#                 return False
#
#             print("[+] Token successfully retrieved")
#             return True
#
#         except Exception as e:
#             print(f"[ERROR] Authentication failed: {e}")
#             return False
#
#     # -----------------------------
#     # Send Protected Request
#     # -----------------------------
#     def send_protected_request(self, token: str = None):
#
#         url = f"{self.base_url}{self.protected_endpoint}"
#
#         headers = {}
#
#         if token:
#             headers["Authorization"] = f"{self.auth_type} {token}"
#
#         if self.method == "GET":
#             return requests.get(url, headers=headers, timeout=5)
#         else:
#             return requests.post(url, headers=headers, timeout=5)
#
#     # -----------------------------
#     # Run Broken Auth Tests
#     # -----------------------------
#     def run_scan(self):
#
#         if not self.authenticate():
#             return {
#                 "vulnerability": "Broken Authentication",
#                 "status": "Error",
#                 "message": "Authentication failed"
#             }
#
#         results = {}
#
#         #  Valid Token Test
#         valid_response = self.send_protected_request(self.token)
#         results["Valid_Token_Status"] = valid_response.status_code
#
#         #  Missing Token Test
#         missing_response = self.send_protected_request(None)
#         results["Missing_Token_Status"] = missing_response.status_code
#
#         #  Random Token Test
#         random_response = self.send_protected_request("invalid.random.token")
#         results["Random_Token_Status"] = random_response.status_code
#
#         #  Tampered Token Test
#         tampered_token = self.token[:-5] + "abcde"
#         tampered_response = self.send_protected_request(tampered_token)
#         results["Tampered_Token_Status"] = tampered_response.status_code
#
#         # -----------------------------
#         # Vulnerability Logic
#         # -----------------------------
#         vulnerable = False
#         reasons = []
#
#         if results["Random_Token_Status"] == 200:
#             vulnerable = True
#             reasons.append("Random token accepted")
#
#         if results["Tampered_Token_Status"] == 200:
#             vulnerable = True
#             reasons.append("Tampered token accepted")
#
#         if results["Missing_Token_Status"] == 200:
#             vulnerable = True
#             reasons.append("Endpoint accessible without token")
#
#         return {
#             "vulnerability": "Broken Authentication",
#             #"owasp_category": "Broken Authentication",
#             "vulnerable": vulnerable,
#             "details": results,
#             "reasons": reasons
#         }


import requests


class BrokenAuthScanner:

    def __init__(
        self,
        base_url: str,
        login_endpoint: str,
        protected_endpoint: str,
        credentials: dict,
        token_key: str = "token",
        auth_type: str = "Bearer",
        method: str = "GET"
    ):
        self.base_url = base_url.rstrip("/")
        self.login_endpoint = login_endpoint
        self.protected_endpoint = protected_endpoint
        self.credentials = credentials
        self.token_key = token_key
        self.auth_type = auth_type
        self.method = method.upper()
        self.token = None

    # -----------------------------
    # Extract Token (Supports Nested)
    # -----------------------------
    def extract_token(self, data: dict):

        # Case 1: Direct token
        if self.token_key in data:
            return data[self.token_key]

        # Case 2: Common nested structure (Juice Shop)
        if "authentication" in data and isinstance(data["authentication"], dict):
            return data["authentication"].get("token")

        # Case 3: Try common keys
        for key in ["token", "access_token", "jwt"]:
            if key in data:
                return data[key]

        return None

    # -----------------------------
    # Authenticate
    # -----------------------------
    def authenticate(self) -> bool:
        try:
            login_url = f"{self.base_url}{self.login_endpoint}"

            print(f"[INFO] Sending login request to {login_url}")
            print(f"[Debug] Credentials: -> {self.credentials}")

            response = requests.post(login_url, json=self.credentials, timeout=5)

            print("[DEBUG] Login Status Code:", response.status_code)
            print("[DEBUG] Login Response JSON:", response.json())

            if response.status_code != 200:
                print(f"[-] Login failed: {response.status_code}")
                return False

            data = response.json()

            self.token = self.extract_token(data)

            print("[DEBUG] Extracted Token",self.token)

            if not self.token:
                print("[-] Token not found in response")
                print("[DEBUG] Response:", data)
                return False

            print("[+] Token successfully retrieved")
            return True

        except Exception as e:
            print(f"[ERROR] Authentication failed: {e}")
            return False

    # -----------------------------
    # Send Protected Request
    # -----------------------------
    # def send_protected_request(self, token: str = None):
    #
    #     url = f"{self.base_url}{self.protected_endpoint}"
    #
    #     headers = {
    #         "Connection": "close"
    #     }
    #     headers["Authorization"] = "" if token is None else f"{self.auth_type} {token}"
    #
    #     cookies = {}
    #
    #     # if token:
    #     #     headers["Authorization"] = f"{self.auth_type} {token}"
    #
    #     # print(f"[INFO] Sending request → {url}")
    #     # print(f"[INFO] Token Used → {token[:20] + '...' if token else 'None'}")
    #     data = {
    #         "currentPassword": "admin123",
    #         "newPassword": "admin1234",
    #         "newPasswordRepeat": "admin1234"
    #     }
    #
    #     print("\n[DEBUG] Sending Request")
    #     print("[DEBUG] URL:", url)
    #     print("[DEBUG] Token:", token)
    #     print("[DEBUG] Headers:", headers)
    #
    #     if self.method == "GET":
    #         return requests.get(url, headers=headers, cookies=cookies, timeout=5)
    #     else:
    #         return requests.post(url, headers=headers,json=data, cookies=cookies, timeout=5)
    #
    #     print("[DEBUG] Response Status:", response.status_code)
    #
    #     return response
    def send_protected_request(self, token: str = None):

        url = f"{self.base_url}{self.protected_endpoint}"

        headers = {
            "Connection": "close"
        }
        cookies = {}
        # ✅ Only add Authorization if token exists
        if token:
            headers["Authorization"] = f"Bearer {token}"
            cookies["token"] = token
        print("\n[DEBUG] Sending Request")
        print("[DEBUG] URL:", url)
        print("[DEBUG] Token:", token)
        print("[DEBUG] Headers:", headers)

        try:
            if self.method == "GET":
                response = requests.get(url, headers=headers, cookies=cookies, timeout=5)

            elif self.method == "POST":
                # ✅ Only send body for change-password endpoint
                data = {}

                if "change-password" in self.protected_endpoint:
                    data = {
                        "currentPassword": "admin123",
                        "newPassword": "admin1234",
                        "newPasswordRepeat": "admin1234"
                    }

                response = requests.post(url, headers=headers, json=data, cookies=cookies, timeout=5)

            else:
                return None

            print("[DEBUG] Response Status:", response.status_code)
            return response

        except Exception as e:
            print("[ERROR] Request failed:", e)
            return None

    # -----------------------------
    # Run Broken Auth Tests
    # -----------------------------
    def run_scan(self):

        print("\n[+] Starting Broken Authentication Scan...\n")

        if not self.authenticate():
            return {
                "vulnerability": "Broken Authentication",
                "status": "Error",
                "message": "Authentication failed"
            }

        results = {}

        #  Valid Token
        valid_response = self.send_protected_request(self.token)
        results["Valid_Token_Status"] = valid_response.status_code

        #  Missing Token
        missing_response = self.send_protected_request(None)
        results["Missing_Token_Status"] = missing_response.status_code

        #  Random Token
        random_response = self.send_protected_request("invalid.random.token")
        results["Random_Token_Status"] = random_response.status_code

        #  Tampered Token
        tampered_token = self.token[:-5] + "abcde"
        tampered_response = self.send_protected_request(tampered_token)
        results["Tampered_Token_Status"] = tampered_response.status_code

        # -----------------------------
        # Vulnerability Logic
        # -----------------------------
        vulnerable = False
        reasons = []

        if results["Random_Token_Status"] == 200:
            vulnerable = True
            reasons.append("Random token accepted")

        if results["Tampered_Token_Status"] == 200:
            vulnerable = True
            reasons.append("Tampered token accepted")

        if results["Missing_Token_Status"] == 200:
            vulnerable = True
            reasons.append("Endpoint accessible without token")

        print("\n[+] Scan Completed\n")
        print("\n[DEBUG] Final Results:", results)
        return {
            "vulnerability": "Broken Authentication",
            "vulnerable": vulnerable,
            "details": results,
            "reasons": reasons
        }
