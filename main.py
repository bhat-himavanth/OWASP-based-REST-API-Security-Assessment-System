

from scanner.broken_auth import BrokenAuthScanner
from scanner.bola_scanner import BOLAScanner
from excessive_data_exposure import ExcessiveDataExposureScanner


def get_severity(module, result):

    if module == "BrokenAuth":
        return "HIGH" if result.get("vulnerable") else "LOW"

    elif module == "BOLA":
        return "HIGH" if result.get("vulnerable") else "LOW"

    elif module == "EDE":

        if result is None or result == {"status": "Skipped"}:
            return "N/A"

        if result.get("admin") is None:
            return "N/A"

        exposed = result["admin"].get("exposed_fields", [])

        if any("password" in f.lower() or "token" in f.lower() for f in exposed):
            return "HIGH"

        elif any("email" in f.lower() or "id" in f.lower() for f in exposed):
            return "MEDIUM"
        elif exposed:
            return "LOW"
        else:
            return "LOW"


# -----------------------------
# UNIFIED SCAN
# -----------------------------
def run_full_scan():

    print("\n==============================")
    print("   UNIFIED API SECURITY SCAN")
    print("==============================\n")

    base_url = "http://localhost:3000"

    #  INPUT
    endpoint = input("Enter endpoint to scan: ").strip()
    method = input("Enter HTTP method (GET/POST): ").strip().upper()

    payload = None
    if method == "POST":
        payload = {
            "email": "admin@juice-sh.op",
            "password": "admin123"
        }

    final_report = {}

    # -----------------------------
    # 1. BROKEN AUTH
    # -----------------------------
    print("\n[+] Running Broken Authentication Scan...\n")

    broken_auth_scanner = BrokenAuthScanner(
        base_url=base_url,
        login_endpoint="/rest/user/login",
        protected_endpoint=endpoint,
        credentials={
            "email": "admin@juice-sh.op",
            "password": "admin123"
        },
        method=method   #  FIX
    )

    broken_auth_report = broken_auth_scanner.run_scan()
    final_report["BrokenAuth"] = broken_auth_report

    # -----------------------------
    # 2. BOLA
    # -----------------------------
    print("\n[+] Running BOLA Scan...\n")

    bola_scanner = BOLAScanner(
        base_url=base_url,
        login_endpoint="/rest/user/login",
        resource_endpoint=endpoint
    )

    bola_report = bola_scanner.run_scan()
    final_report["BOLA"] = bola_report

    # -----------------------------
    # 3. EDE
    # -----------------------------
    print("\n[+] Running Excessive Data Exposure Scan...\n")

    ede_scanner = ExcessiveDataExposureScanner(base_url)

    admin_token = ede_scanner.get_auth_token("admin@juice-sh.op", "admin123")
    user_token = ede_scanner.get_auth_token("jim@juice-sh.op", "ncc-1701")

    if not admin_token or not user_token:
        print("[!] Token extraction failed. Skipping EDE...")
        ede_result = {"status": "Skipped"}
    else:
        admin_result = ede_scanner.scan_endpoint(endpoint, admin_token, method, payload)
        user_result = ede_scanner.scan_endpoint(endpoint, user_token, method, payload)

        ede_result = {
            "admin": admin_result,
            "user": user_result
        }

    final_report["EDE"] = ede_result

    # -----------------------------
    # FINAL REPORT
    # -----------------------------
    print("\n==============================")
    print("        FINAL REPORT")
    print("==============================\n")

    # Broken Auth
    ba = final_report["BrokenAuth"]
    print("\n[ Broken Authentication ]")
    print(f"Vulnerable: {ba.get('vulnerable', 'Error')}")
    print(f"Severity: {get_severity('BrokenAuth', ba)}")

    if "reasons" in ba:
        for r in ba["reasons"]:
            print(f" - {r}")

    # BOLA
    bola = final_report["BOLA"]
    print("\n[ BOLA ]")
    print(f"Vulnerable: {bola.get('vulnerable', 'Error')}")
    print(f"Severity: {get_severity('BOLA', bola)}")

    if "reasons" in bola:
        for r in bola["reasons"]:
            print(f" - {r}")

    # EDE
    print("\n[ Excessive Data Exposure ]")

    ede = final_report["EDE"]

    if ede == {"status": "Skipped"}:
        print("Skipped")
        print("Severity: N/A")
    else:
        admin_res = ede.get("admin")

        if admin_res is None:
            print("No valid response")
            print("Severity: N/A")
        else:
            print(f"Admin → {admin_res['status']}")
            print(f"User  → {ede['user']['status']}")
            print(f"Severity: {get_severity('EDE', ede)}")

            if admin_res["exposed_fields"]:
                print("Exposed Fields:")
                for f in admin_res["exposed_fields"]:
                    print(f" - {f}")


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    run_full_scan()