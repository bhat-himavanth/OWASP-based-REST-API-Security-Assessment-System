# # import requests
# #
# #
# # class BOLAScanner:
# #
# #     def __init__(self, base_url, login_endpoint, resource_endpoint):
# #         self.base_url = base_url.rstrip("/")
# #         self.login_endpoint = login_endpoint
# #         self.resource_endpoint = resource_endpoint
# #
# #     # -----------------------------
# #     # Login (Dynamic Token Fetch)
# #     # -----------------------------
# #     def login(self, credentials):
# #
# #         url = f"{self.base_url}{self.login_endpoint}"
# #
# #         try:
# #             response = requests.post(url, json=credentials, timeout=5)
# #
# #             if response.status_code != 200:
# #                 print(f"[-] Login failed for {credentials}")
# #                 return None
# #
# #             data = response.json()
# #
# #             # Handle multiple formats
# #             if "authentication" in data:
# #                 return data["authentication"].get("token")
# #
# #             for key in ["token", "access_token", "jwt"]:
# #                 if key in data:
# #                     return data[key]
# #
# #             return None
# #
# #         except Exception as e:
# #             print("[ERROR] Login failed:", e)
# #             return None
# #
# #     # -----------------------------
# #     # Send Request
# #     # -----------------------------
# #     def send_request(self, endpoint, token):
# #
# #         url = f"{self.base_url}{endpoint}"
# #
# #         headers = {}
# #         cookies = {}
# #
# #         if token:
# #             headers["Authorization"] = f"Bearer {token}"
# #             cookies["token"] = token   # Juice Shop support
# #
# #         try:
# #             response = requests.get(url, headers=headers, cookies=cookies, timeout=5)
# #             return response
# #
# #         except Exception as e:
# #             print("[ERROR] Request failed:", e)
# #             return None
# #
# #     # -----------------------------
# #     # Run BOLA Scan (MULTI-ID LOGIC)
# #     # -----------------------------
# #     def run_scan(self):
# #
# #         print("\n[+] Starting BOLA Scan...\n")
# #
# #         # 👤 User 1 (Admin)
# #         user1 = {
# #             "email": "admin@juice-sh.op",
# #             "password": "admin123"
# #         }
# #
# #         # 👤 User 2 (Normal User)
# #         user2 = {
# #             "email": "jim@juice-sh.op",
# #             "password": "ncc-1701"
# #         }
# #
# #         token1 = self.login(user1)
# #         token2 = self.login(user2)
# #
# #         if not token1 or not token2:
# #             return {
# #                 "vulnerability": "BOLA",
# #                 "status": "Error",
# #                 "message": "Login failed"
# #             }
# #
# #         print("[+] Tokens generated successfully")
# #
# #         # 🔥 MULTI-ID TESTING
# #         test_ids = [1, 2]
# #
# #         results = {}
# #         vulnerable = False
# #         reasons = []
# #
# #         for test_id in test_ids:
# #
# #             endpoint = self.resource_endpoint.replace("{id}", str(test_id))
# #
# #             print(f"[INFO] Testing ID: {test_id}")
# #
# #             user1_response = self.send_request(endpoint, token1)
# #             user2_response = self.send_request(endpoint, token2)
# #
# #             results[f"ID_{test_id}_User1"] = user1_response.status_code if user1_response else "Error"
# #             results[f"ID_{test_id}_User2"] = user2_response.status_code if user2_response else "Error"
# #
# #             # 🔍 Detection Logic
# #             if user1_response and user2_response:
# #                 if user1_response.status_code == 200 and user2_response.status_code == 200:
# #
# #                     # Compare response bodies
# #                     if user1_response.text == user2_response.text:
# #                         vulnerable = True
# #                         reasons.append(f"Unauthorized access detected for ID {test_id}")
# #
# #         print("\n[+] BOLA Scan Completed\n")
# #
# #         return {
# #             "vulnerability": "BOLA (Broken Object Level Authorization)",
# #             "vulnerable": vulnerable,
# #             "details": results,
# #             "reasons": reasons
# #         }
# # import requests
# #
# #
# # class BOLAScanner:
# #
# #     def __init__(self, base_url, login_endpoint, resource_endpoint):
# #         self.base_url = base_url.rstrip("/")
# #         self.login_endpoint = login_endpoint
# #         self.resource_endpoint = resource_endpoint
# #
# #     # -----------------------------
# #     # Login (Dynamic Token Fetch)
# #     # -----------------------------
# #     def login(self, credentials):
# #
# #         url = f"{self.base_url}{self.login_endpoint}"
# #
# #         try:
# #             response = requests.post(url, json=credentials, timeout=5)
# #
# #             if response.status_code != 200:
# #                 print(f"[-] Login failed for {credentials}")
# #                 return None
# #
# #             data = response.json()
# #
# #             if "authentication" in data:
# #                 return data["authentication"].get("token")
# #
# #             for key in ["token", "access_token", "jwt"]:
# #                 if key in data:
# #                     return data[key]
# #
# #             return None
# #
# #         except Exception as e:
# #             print("[ERROR] Login failed:", e)
# #             return None
# #
# #     # -----------------------------
# #     # Send Request
# #     # -----------------------------
# #     def send_request(self, endpoint, token):
# #
# #         url = f"{self.base_url}{endpoint}"
# #
# #         headers = {}
# #         cookies = {}
# #
# #         if token:
# #             headers["Authorization"] = f"Bearer {token}"
# #             cookies["token"] = token  # Juice Shop support
# #
# #         try:
# #             response = requests.get(url, headers=headers, cookies=cookies, timeout=5)
# #             return response
# #
# #         except Exception as e:
# #             print("[ERROR] Request failed:", e)
# #             return None
# #
# #     # -----------------------------
# #     # Extract UserId safely
# #     # -----------------------------
# #     def extract_user_id(self, response):
# #
# #         try:
# #             data = response.json()
# #
# #             # Juice Shop format
# #             if "data" in data and isinstance(data["data"], dict):
# #                 return data["data"].get("UserId")
# #
# #         except:
# #             pass
# #
# #         return None
#
#     # -----------------------------
#     # Run BOLA Scan (FINAL LOGIC)
#     # -----------------------------
#     #  def run_scan(self):
#     #
#     #     print("\n[+] Starting BOLA Scan...\n")
#     #
#     #     # 👤 User 1 (Admin)
#     #     user1 = {
#     #         "email": "admin@juice-sh.op",
#     #         "password": "admin123"
#     #     }
#     #
#     #     # 👤 User 2 (Normal User)
#     #     user2 = {
#     #         "email": "jim@juice-sh.op",
#     #         "password": "ncc-1701"
#     #     }
#     #
#     #     token1 = self.login(user1)
#     #     token2 = self.login(user2)
#     #
#     #     if not token1 or not token2:
#     #         return {
#     #             "vulnerability": "BOLA",
#     #             "status": "Error",
#     #             "message": "Login failed"
#     #         }
#     #
#     #     print("[+] Tokens generated successfully")
#     #
#     #     test_ids = [1, 2]
#     #
#     #     results = {}
#     #     vulnerable = False
#     #     reasons = []
#     #
#     #     for test_id in test_ids:
#     #
#     #         endpoint = self.resource_endpoint.replace("{id}", str(test_id))
#     #
#     #         print(f"[INFO] Testing ID: {test_id}")
#     #
#     #         user1_response = self.send_request(endpoint, token1)
#     #         user2_response = self.send_request(endpoint, token2)
#     #
#     #         results[f"ID_{test_id}_User1"] = user1_response.status_code if user1_response else "Error"
#     #         results[f"ID_{test_id}_User2"] = user2_response.status_code if user2_response else "Error"
#     #
#     #         # 🔥 CORRECT DETECTION LOGIC
#     #         if user1_response and user2_response:
#     #
#     #             if user1_response.status_code == 200 and user2_response.status_code == 200:
#     #
#     #                 user1_owner = self.extract_user_id(user1_response)
#     #                 user2_owner = self.extract_user_id(user2_response)
#     #
#     #                 print(f"[DEBUG] User1 Owner: {user1_owner}")
#     #                 print(f"[DEBUG] User2 Owner: {user2_owner}")
#     #
#     #                 # 🚨 BOLA only if user2 sees user1's data
#     #                 if user1_owner is not None and user2_owner is not None:
#     #                     if user2_owner == user1_owner:
#     #                         vulnerable = True
#     #                         reasons.append(f"User2 accessed User1's resource for ID {test_id}")
#     #
#     #     print("\n[+] BOLA Scan Completed\n")
#     #
#     #     return {
#     #         "vulnerability": "BOLA (Broken Object Level Authorization)",
#     #         "vulnerable": vulnerable,
#     #         "details": results,
#     #         "reasons": reasons
#     #     }
#     # def run_scan(self):
#     #
#     #     print("\n[+] Starting BOLA Scan...\n")
#     #
#     #     # 👤 User 1 (Admin)
#     #     user1 = {
#     #         "email": "admin@juice-sh.op",
#     #         "password": "admin123"
#     #     }
#     #
#     #     # 👤 User 2 (Normal User)
#     #     user2 = {
#     #         "email": "jim@juice-sh.op",
#     #         "password": "ncc-1701"
#     #     }
#     #
#     #     token1 = self.login(user1)
#     #     token2 = self.login(user2)
#     #
#     #     if not token1 or not token2:
#     #         return {
#     #             "vulnerability": "BOLA",
#     #             "status": "Error",
#     #             "message": "Login failed"
#     #         }
#     #
#     #     print("[+] Tokens generated successfully")
#     #
#     #     test_ids = [1, 2]
#     #
#     #     results = {}
#     #     vulnerable = False
#     #     reasons = []
#     #
#     #     for test_id in test_ids:
#     #
#     #         endpoint = self.resource_endpoint.replace("{id}", str(test_id))
#     #
#     #         print(f"[INFO] Testing ID: {test_id}")
#     #
#     #         user1_response = self.send_request(endpoint, token1)
#     #         user2_response = self.send_request(endpoint, token2)
#     #
#     #         results[f"ID_{test_id}_User1"] = user1_response.status_code if user1_response else "Error"
#     #         results[f"ID_{test_id}_User2"] = user2_response.status_code if user2_response else "Error"
#     #
#     #         if user1_response and user2_response:
#     #
#     #             # -----------------------------
#     #             # CASE 1: BOTH RETURN 200
#     #             # -----------------------------
#     #             if user1_response.status_code == 200 and user2_response.status_code == 200:
#     #
#     #                 user1_owner = self.extract_user_id(user1_response)
#     #                 user2_owner = self.extract_user_id(user2_response)
#     #
#     #                 print(f"[DEBUG] User1 Owner: {user1_owner}")
#     #                 print(f"[DEBUG] User2 Owner: {user2_owner}")
#     #
#     #                 # 🔴 If ownership is SAME → BOLA
#     #                 if user1_owner is not None and user2_owner is not None:
#     #
#     #                     if user2_owner == user1_owner:
#     #                         vulnerable = True
#     #                         reasons.append(f"BOLA: User2 accessed User1's resource for ID {test_id}")
#     #
#     #                     else:
#     #                         reasons.append(f"Secure: Proper access control for ID {test_id}")
#     #
#     #                 else:
#     #                     # Fallback when UserId not present
#     #                     if user1_response.text == user2_response.text:
#     #                         vulnerable = True
#     #                         reasons.append(f"BOLA (fallback): Same response for both users on ID {test_id}")
#     #                     else:
#     #                         reasons.append(f"Secure (fallback): Different responses for ID {test_id}")
#     #
#     #             # -----------------------------
#     #             # CASE 2: ACCESS DENIED
#     #             # -----------------------------
#     #             else:
#     #                 reasons.append(
#     #                     f"Secure: Access restricted for ID {test_id} "
#     #                     f"(User1={user1_response.status_code}, User2={user2_response.status_code})"
#     #                 )
#     #
#     #     print("\n[+] BOLA Scan Completed\n")
#     #
#     #     return {
#     #         "vulnerability": "BOLA (Broken Object Level Authorization)",
#     #         "vulnerable": vulnerable,
#     #         "details": results,
#     #         "reasons": reasons if reasons else ["No unauthorized access detected"]
#     #     }
# import requests
#
#
# class BOLAScanner:
#
#     def __init__(self, base_url, login_endpoint, resource_endpoint):
#         self.base_url = base_url.rstrip("/")
#         self.login_endpoint = login_endpoint
#         self.resource_endpoint = resource_endpoint
#
#     # -----------------------------
#     # Login (Dynamic Token Fetch)
#     # -----------------------------
#     def login(self, credentials):
#
#         url = f"{self.base_url}{self.login_endpoint}"
#
#         try:
#             response = requests.post(url, json=credentials, timeout=5)
#
#             if response.status_code != 200:
#                 print(f"[-] Login failed for {credentials}")
#                 return None
#
#             data = response.json()
#
#             if "authentication" in data:
#                 return data["authentication"].get("token")
#
#             for key in ["token", "access_token", "jwt"]:
#                 if key in data:
#                     return data[key]
#
#             return None
#
#         except Exception as e:
#             print("[ERROR] Login failed:", e)
#             return None
#
#     # -----------------------------
#     # Send Request
#     # -----------------------------
#     def send_request(self, endpoint, token, email):
#
#         url = f"{self.base_url}{endpoint}"
#
#         headers = {
#             "Authorization": f"Bearer {token}",
#             "Content-Type": "application/json",
#             "X-User-Email": email
#         }
#         cookies = {
#             "token": token
#         }
#
#         if token:
#             headers["Authorization"] = f"Bearer {token}"
#             cookies["token"] = token  # Juice Shop support
#
#         try:
#             response = requests.get(url, headers=headers, cookies=cookies, timeout=5)
#             return response
#
#         except Exception as e:
#             print("[ERROR] Request failed:", e)
#             return None
#
#     # -----------------------------
#     # Safe JSON Parse
#     # -----------------------------
#     def safe_json(self, response):
#         try:
#             return response.json()
#         except:
#             return {}
#
#     # -----------------------------
#     # Extract UserId safely
#     # -----------------------------
#     # def extract_user_id(self, data):
#     #
#     #     if isinstance(data, dict):
#     #         if "data" in data and isinstance(data["data"], dict):
#     #             return data["data"].get("UserId")
#     #
#     #     return None
#     def extract_user_id_flexible(self, data):
#         """
#         Try multiple patterns to extract user ID
#         """
#
#         if not isinstance(data, dict):
#             return None
#
#         # Common patterns
#         possible_keys = ["UserId", "userId", "id", "ID"]
#
#         # Case 1: Nested inside "data"
#         if "data" in data and isinstance(data["data"], dict):
#             for key in possible_keys:
#                 if key in data["data"]:
#                     return data["data"][key]
#
#         # Case 2: Top-level
#         for key in possible_keys:
#             if key in data:
#                 return data[key]
#
#         return None
#     # -----------------------------
#     # Run BOLA Scan (FINAL)
#     # -----------------------------
#     # def run_scan(self):
#     #
#     #     print("\n[+] Starting BOLA Scan...\n")
#     #
#     #     # 👤 User 1 (Admin)
#     #     user1 = {
#     #         "email": "admin@juice-sh.op",
#     #         "password": "admin123"
#     #     }
#     #
#     #     # 👤 User 2 (Normal User)
#     #     user2 = {
#     #         "email": "jim@juice-sh.op",
#     #         "password": "ncc-1701"
#     #     }
#     #
#     #     token1 = self.login(user1)
#     #     token2 = self.login(user2)
#     #
#     #     if not token1 or not token2:
#     #         return {
#     #             "vulnerability": "BOLA",
#     #             "status": "Error",
#     #             "message": "Login failed"
#     #         }
#     #
#     #     print("[+] Tokens generated successfully")
#     #
#     #     test_ids = [1, 2]
#     #
#     #     results = {}
#     #     vulnerable = False
#     #     reasons = []
#     #
#     #     for test_id in test_ids:
#     #
#     #         endpoint = self.resource_endpoint.replace("{id}", str(test_id))
#     #
#     #         print(f"[INFO] Testing ID: {test_id}")
#     #
#     #         user1_response = self.send_request(endpoint, token1)
#     #         user2_response = self.send_request(endpoint, token2)
#     #
#     #         results[f"ID_{test_id}_User1"] = user1_response.status_code if user1_response else "Error"
#     #         results[f"ID_{test_id}_User2"] = user2_response.status_code if user2_response else "Error"
#     #
#     #         if not user1_response or not user2_response:
#     #             reasons.append(f"Error accessing ID {test_id}")
#     #             continue
#     #
#     #         # ✅ Safe parsing
#     #         user1_data = self.safe_json(user1_response)
#     #         user2_data = self.safe_json(user2_response)
#     #
#     #         user1_owner = self.extract_user_id(user1_data)
#     #         user2_owner = self.extract_user_id(user2_data)
#     #
#     #         print(f"[DEBUG] ID {test_id} → User1 Owner: {user1_owner}, User2 Owner: {user2_owner}")
#     #
#     #         # -----------------------------
#     #         # Detection Logic
#     #         # -----------------------------
#     #         if user1_owner is not None and user2_owner is not None:
#     #
#     #             if user2_owner == user1_owner:
#     #                 # 🚨 BOLA detected
#     #                 vulnerable = True
#     #                 reasons.append(f"BOLA detected: User2 accessed User1 data (ID {test_id})")
#     #
#     #             else:
#     #                 # ✅ Secure case
#     #                 reasons.append(f"Secure: Proper user isolation for ID {test_id}")
#     #
#     #         else:
#     #             # Fallback when no UserId
#     #             if user1_response.text == user2_response.text:
#     #                 vulnerable = True
#     #                 reasons.append(f"BOLA (fallback): Same response for ID {test_id}")
#     #             else:
#     #                 reasons.append(f"Secure (fallback): Different responses for ID {test_id}")
#     #
#     #     print("\n[+] BOLA Scan Completed\n")
#     #
#     #     return {
#     #         "vulnerability": "BOLA (Broken Object Level Authorization)",
#     #         "vulnerable": vulnerable,
#     #         "details": results,
#     #         "reasons": reasons if reasons else ["No unauthorized access detected"]
#     #     }
#     # def run_scan(self):
#     #
#     #     print("\n[+] Starting BOLA Scan...\n")
#     #
#     #     user1 = {
#     #         "email": "admin@juice-sh.op",
#     #         "password": "admin123"
#     #     }
#     #
#     #     user2 = {
#     #         "email": "jim@juice-sh.op",
#     #         "password": "ncc-1701"
#     #     }
#     #
#     #     token1 = self.login(user1)
#     #     token2 = self.login(user2)
#     #
#     #     if not token1 or not token2:
#     #         return {
#     #             "vulnerability": "BOLA",
#     #             "status": "Error",
#     #             "message": "Login failed"
#     #         }
#     #
#     #     print("[+] Tokens generated successfully")
#     #
#     #     test_ids = [1, 2]
#     #
#     #     results = {}
#     #     vulnerable = False
#     #     reasons = []
#     #
#     #     for test_id in test_ids:
#     #
#     #         endpoint = self.resource_endpoint.replace("{id}", str(test_id))
#     #
#     #         print(f"[INFO] Testing ID: {test_id}")
#     #
#     #         r1 = self.send_request(endpoint, token1)
#     #         r2 = self.send_request(endpoint, token2)
#     #
#     #         results[f"ID_{test_id}_User1"] = r1.status_code if r1 else "Error"
#     #         results[f"ID_{test_id}_User2"] = r2.status_code if r2 else "Error"
#     #
#     #         if not r1 or not r2:
#     #             reasons.append(f"Error accessing ID {test_id}")
#     #             continue
#     #
#     #         # Safe JSON
#     #         try:
#     #             d1 = r1.json()
#     #         except:
#     #             d1 = {}
#     #
#     #         try:
#     #             d2 = r2.json()
#     #         except:
#     #             d2 = {}
#     #
#     #         user1_owner = d1.get("data", {}).get("UserId")
#     #         user2_owner = d2.get("data", {}).get("UserId")
#     #
#     #         print(f"[DEBUG] ID {test_id}: U1={user1_owner}, U2={user2_owner}")
#     #
#     #         # -----------------------------
#     #         # CORE BOLA DETECTION
#     #         # -----------------------------
#     #         if user1_owner is not None and user2_owner is not None:
#     #
#     #             # 🚨 TRUE BOLA
#     #             if user2_owner == user1_owner:
#     #                 vulnerable = True
#     #                 reasons.append(
#     #                     f"BOLA: User2 accessed User1's resource (ID {test_id})"
#     #                 )
#     #
#     #             # ✅ NON-BOLA (correct behavior)
#     #             else:
#     #                 reasons.append(
#     #                     f"Secure: User isolation enforced (ID {test_id})"
#     #                 )
#     #
#     #         # -----------------------------
#     #         # FALLBACK LOGIC
#     #         # -----------------------------
#     #         else:
#     #
#     #             # If both responses identical → suspicious
#     #             if r1.text == r2.text:
#     #                 vulnerable = True
#     #                 reasons.append(
#     #                     f"BOLA (fallback): identical responses for ID {test_id}"
#     #                 )
#     #             else:
#     #                 reasons.append(
#     #                     f"Secure (fallback): different responses for ID {test_id}"
#     #                 )
#     #
#     #     print("\n[+] BOLA Scan Completed\n")
#     #
#     #     return {
#     #         "vulnerability": "BOLA (Broken Object Level Authorization)",
#     #         "vulnerable": vulnerable,
#     #         "details": results,
#     #         "reasons": reasons
#     #     }
#     # def run_scan(self):
#     #
#     #     print("\n[+] Starting BOLA Scan...\n")
#     #
#     #     user1 = {
#     #         "email": "admin@juice-sh.op",
#     #         "password": "admin123"
#     #     }
#     #
#     #     user2 = {
#     #         "email": "jim@juice-sh.op",
#     #         "password": "ncc-1701"
#     #     }
#     #
#     #     token1 = self.login(user1)
#     #     token2 = self.login(user2)
#     #
#     #     if not token1 or not token2:
#     #         return {
#     #             "vulnerability": "BOLA",
#     #             "status": "Error",
#     #             "message": "Login failed"
#     #         }
#     #
#     #     print("[+] Tokens generated successfully")
#     #
#     #     test_ids = [1, 2]
#     #
#     #     results = {}
#     #     vulnerable = False
#     #     reasons = []
#     #
#     #     for test_id in test_ids:
#     #
#     #         endpoint = self.resource_endpoint.replace("{id}", str(test_id))
#     #
#     #         print(f"[INFO] Testing ID: {test_id}")
#     #
#     #         # ✅ FIXED: pass email also
#     #         r1 = self.send_request(endpoint, token1, user1["email"])
#     #         r2 = self.send_request(endpoint, token2, user2["email"])
#     #
#     #         results[f"ID_{test_id}_User1"] = r1.status_code if r1 else "Error"
#     #         results[f"ID_{test_id}_User2"] = r2.status_code if r2 else "Error"
#     #
#     #         if not r1 or not r2:
#     #             reasons.append(f"Error accessing ID {test_id}")
#     #             continue
#     #
#     #         # -----------------------------
#     #         # SAFE JSON PARSE
#     #         # -----------------------------
#     #         try:
#     #             d1 = r1.json()
#     #         except:
#     #             d1 = {}
#     #
#     #         try:
#     #             d2 = r2.json()
#     #         except:
#     #             d2 = {}
#     #
#     #         user1_owner = d1.get("data", {}).get("UserId")
#     #         user2_owner = d2.get("data", {}).get("UserId")
#     #
#     #         print(f"[DEBUG] ID {test_id}: U1={user1_owner}, U2={user2_owner}")
#     #
#     #         # -----------------------------
#     #         # CORE BOLA DETECTION
#     #         # -----------------------------
#     #         if user1_owner is not None and user2_owner is not None:
#     #
#     #             if user2_owner == user1_owner:
#     #                 # 🚨 TRUE BOLA
#     #                 vulnerable = True
#     #                 reasons.append(
#     #                     f"BOLA: User2 accessed User1's resource (ID {test_id})"
#     #                 )
#     #
#     #             else:
#     #                 # ✅ NON-BOLA
#     #                 reasons.append(
#     #                     f"Secure: User isolation enforced (ID {test_id})"
#     #                 )
#     #
#     #         # -----------------------------
#     #         # FALLBACK LOGIC
#     #         # -----------------------------
#     #         else:
#     #             print("[WARNING] Could not extract UserId → using fallback")
#     #
#     #             if r1.text == r2.text:
#     #                 vulnerable = True
#     #                 reasons.append(
#     #                     f"BOLA (fallback): identical responses for ID {test_id}"
#     #                 )
#     #             else:
#     #                 reasons.append(
#     #                     f"Secure (fallback): different responses for ID {test_id}"
#     #                 )
#     #
#     #     print("\n[+] BOLA Scan Completed\n")
#     #
#     #     return {
#     #         "vulnerability": "BOLA (Broken Object Level Authorization)",
#     #         "vulnerable": vulnerable,
#     #         "details": results,
#     #         "reasons": reasons
#     #     }
#     def run_scan(self):
#
#         print("\n[+] Starting BOLA Scan...\n")
#
#         user1 = {
#             "email": "admin@juice-sh.op",
#             "password": "admin123"
#         }
#
#         user2 = {
#             "email": "jim@juice-sh.op",
#             "password": "ncc-1701"
#         }
#
#         token1 = self.login(user1)
#         token2 = self.login(user2)
#
#         if not token1 or not token2:
#             return {
#                 "vulnerability": "BOLA",
#                 "status": "Error",
#                 "message": "Login failed"
#             }
#
#         print("[+] Tokens generated successfully")
#
#         results = {}
#         reasons = []
#         vulnerable = False
#
#         # -----------------------------
#         # STEP 1: Get User1's OWN DATA
#         # -----------------------------
#         print("[+] Fetching User1's own resource...")
#
#         own_endpoint = self.resource_endpoint.replace("{id}", "1")
#         r1 = self.send_request(own_endpoint, token1, user1["email"])
#
#         if not r1 or r1.status_code != 200:
#             return {
#                 "vulnerability": "BOLA",
#                 "status": "Error",
#                 "message": "Failed to fetch baseline resource"
#             }
#
#         try:
#             data1 = r1.json()
#         except:
#             data1 = {}
#
#         owner_id = data1.get("data", {}).get("UserId")
#
#         if not owner_id:
#             return {
#                 "vulnerability": "BOLA",
#                 "status": "Error",
#                 "message": "Could not extract UserId"
#             }
#
#         #print(f"[INFO] User1 owns resource ID: {owner_id}")
#         print("[DEBUG] Response Data:", data1)
#
#         owner_id = self.extract_user_id_flexible(data1)
#         # -----------------------------
#         # STEP 2: ATTACK SIMULATION
#         # -----------------------------
#         attack_endpoint = self.resource_endpoint.replace("{id}", str(owner_id))
#
#         print("[+] Simulating attack: User2 accessing User1's resource...")
#
#         attack_response = self.send_request(
#             attack_endpoint,
#             token2,
#             user2["email"]
#         )
#
#         results["attack_status_code"] = (
#             attack_response.status_code if attack_response else "Error"
#         )
#
#         if not attack_response:
#             reasons.append("Request failed during attack simulation")
#             return {
#                 "vulnerability": "BOLA",
#                 "vulnerable": False,
#                 "details": results,
#                 "reasons": reasons
#             }
#
#         # -----------------------------
#         # STEP 3: DECISION LOGIC
#         # -----------------------------
#         if attack_response.status_code == 200:
#
#             try:
#                 attack_data = attack_response.json()
#             except:
#                 attack_data = {}
#
#             attacked_user = attack_data.get("data", {}).get("UserId")
#
#             # 🚨 TRUE BOLA
#             if attacked_user == owner_id:
#                 vulnerable = True
#                 reasons.append(
#                     "BOLA detected: Unauthorized user accessed another user's data"
#                 )
#             else:
#                 # Edge case: partial leak
#                 vulnerable = True
#                 reasons.append(
#                     "BOLA suspected: Access granted but data mismatch"
#                 )
#
#         elif attack_response.status_code in [401, 403]:
#             # ✅ SECURE
#             reasons.append(
#                 "Secure: Unauthorized access properly blocked"
#             )
#
#         else:
#             reasons.append(
#                 f"Unexpected response: {attack_response.status_code}"
#             )
#
#         print("\n[+] BOLA Scan Completed\n")
#
#         return {
#             "vulnerability": "BOLA (Broken Object Level Authorization)",
#             "vulnerable": vulnerable,
#             "details": results,
#             "reasons": reasons
#         }
import requests


class BOLAScanner:

    def __init__(self, base_url, login_endpoint, resource_endpoint):
        self.base_url = base_url.rstrip("/")
        self.login_endpoint = login_endpoint
        self.resource_endpoint = resource_endpoint

    # -----------------------------
    # Login (Dynamic Token Fetch)
    # -----------------------------
    def login(self, credentials):
        url = f"{self.base_url}{self.login_endpoint}"
        try:
            response = requests.post(url, json=credentials, timeout=5)
            if response.status_code != 200:
                print(f"[-] Login failed for {credentials.get('email')}")
                return None

            data = response.json()
            if "authentication" in data:
                return data["authentication"].get("token")

            for key in ["token", "access_token", "jwt"]:
                if key in data:
                    return data[key]
            return None
        except Exception as e:
            print("[ERROR] Login failed:", e)
            return None

    # -----------------------------
    # Send Request
    # -----------------------------
    def send_request(self, endpoint, token, email):
        url = f"{self.base_url}{endpoint}"
        headers = {
            "Content-Type": "application/json",
            "X-User-Email": email
        }
        cookies = {}

        if token:
            headers["Authorization"] = f"Bearer {token}"
            cookies["token"] = token  # Juice Shop support

        try:
            return requests.get(url, headers=headers, cookies=cookies, timeout=5)
        except Exception as e:
            print("[ERROR] Request failed:", e)
            return None

    # -----------------------------
    # Extract UserId Flexible
    # -----------------------------
    def extract_user_id_flexible(self, data):
        """ Try multiple patterns to extract user ID from JSON data """
        if not isinstance(data, dict):
            return None

        possible_keys = ["UserId", "userId", "id", "ID"]

        # Case 1: Nested inside common wrapper keys like "data", "user", "profile"
        for wrapper in ["data", "user", "profile"]:
            if wrapper in data and isinstance(data[wrapper], dict):
                for key in possible_keys:
                    if key in data[wrapper]:
                        return data[wrapper][key]

        # Case 2: Top-level
        for key in possible_keys:
            if key in data:
                return data[key]

        return None

    # -----------------------------
    # Run BOLA Scan (FINAL)
    # -----------------------------
    def run_scan(self):
        print("\n[+] Starting BOLA Scan...\n")

        user1 = {"email": "admin@juice-sh.op", "password": "admin123"}
        user2 = {"email": "jim@juice-sh.op", "password": "ncc-1701"}

        token1 = self.login(user1)
        token2 = self.login(user2)

        if not token1 or not token2:
            return {
                "vulnerability": "BOLA",
                "status": "Error",
                "message": "Login failed for one or both users."
            }

        print("[+] Tokens generated successfully")

        results = {}
        reasons = []
        vulnerable = False

        # -----------------------------
        # STEP 1: Get User1's OWN DATA (Baseline)
        # -----------------------------
        print("[+] Fetching User1's baseline resource...")
        # Note: Depending on the API, you might need to dynamically find a valid ID.
        # Using "1" as a placeholder assuming it belongs to User 1.
        target_resource_id = "1"
        own_endpoint = self.resource_endpoint.replace("{id}", target_resource_id)

        r1 = self.send_request(own_endpoint, token1, user1["email"])

        if r1 is None or r1.status_code not in [200, 201]:
            return {
                "vulnerability": "BOLA",
                "status": "Error",
                "message": f"Failed to fetch baseline resource. Status: {r1.status_code if r1 else 'None'}"
            }

        try:
            data1 = r1.json()
        except ValueError:
            data1 = {}

        owner_id = self.extract_user_id_flexible(data1)
        print(f"[DEBUG] Baseline Response Extracted ID: {owner_id}")

        if not owner_id:
            print(
                "[WARNING] Could not extract a specific ID from the baseline. Will rely on strict payload comparison.")

        # -----------------------------
        # STEP 2: ATTACK SIMULATION
        # -----------------------------
        attack_endpoint = self.resource_endpoint.replace("{id}", target_resource_id)
        print(f"[+] Simulating attack: User2 attempting to access resource ID {target_resource_id}...")

        #token for testing
        #broken_token = token2 + "INVALID_TAMPERING"

        attack_response = self.send_request(attack_endpoint,token2, user2["email"]) #broken_token

        if not attack_response:
            reasons.append("Request failed entirely during attack simulation.")
            return {"vulnerability": "BOLA", "vulnerable": False, "details": results, "reasons": reasons}

        results["baseline_status_code"] = r1.status_code
        results["attack_status_code"] = attack_response.status_code

        try:
            attack_data = attack_response.json()
        except ValueError:
            attack_data = {}

        # -----------------------------
        # STEP 3: HIGH-ACCURACY DECISION LOGIC
        # -----------------------------

        # 1. Check for standard secure HTTP responses (401 Unauthorized, 403 Forbidden)
        if attack_response.status_code in [401, 403]:
            reasons.append("Secure: API explicitly blocked unauthorized access (401/403).")
            vulnerable = False

        # 2. Check for enumeration prevention (404 Not Found)
        elif attack_response.status_code == 404:
            reasons.append("Secure: API prevented access and obfuscated existence via 404 Not Found.")
            vulnerable = False

        # 3. Handle 200 OK - Requires Deep Verification!
        elif attack_response.status_code in [200, 201]:
            attacked_user_id = self.extract_user_id_flexible(attack_data)

            # Scenario A: We successfully extracted an ID from both, and they match.
            if owner_id and attacked_user_id and str(owner_id) == str(attacked_user_id):
                vulnerable = True
                reasons.append(
                    f"BOLA Confirmed: User2 successfully extracted data belonging to User1 (Target ID matched: {attacked_user_id}).")

            # Scenario B: Extracted IDs differ, but a 200 OK was returned.
            elif owner_id and attacked_user_id and str(owner_id) != str(attacked_user_id):
                reasons.append("Secure: API returned 200 OK, but data belongs to the attacker (proper isolation).")
                vulnerable = False

            # Scenario C: Fallback. Could not extract IDs, so we compare the raw text.
            # If User2 gets the EXACT same JSON dump as User1, it's a breach.
            elif r1.text == attack_response.text and len(
                    r1.text) > 15:  # > 15 to avoid matching on `{"success": false}`
                vulnerable = True
                reasons.append("BOLA Confirmed (Fallback): API returned identical sensitive payloads for both users.")

            # Scenario D: "Soft Error" (API returns 200 OK but payload is actually an error message)
            else:
                reasons.append("Secure: 200 OK returned, but payload indicates no sensitive data from User 1 leaked.")
                vulnerable = False

        # 4. Catch-all for unexpected status codes (e.g., 500 Internal Server Error)
        else:
            reasons.append(
                f"Inconclusive: API returned unexpected status code {attack_response.status_code}. Requires manual review.")
            vulnerable = False

        print("\n[+] BOLA Scan Completed\n")

        return {
            "vulnerability": "BOLA (Broken Object Level Authorization)",
            "vulnerable": vulnerable,
            "details": results,
            "reasons": reasons
        }