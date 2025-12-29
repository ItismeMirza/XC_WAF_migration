
# Create WAF Policy from Load Balancer

**Repository:** `create_waf_policy_from_lb.py`

**Description:**
This script extracts inline WAF exclusion rules from an HTTP load balancer and creates a new standalone WAF exclusion policy in Volterra (F5 Distributed Cloud). It is designed to automate the process of converting LB-specific WAF rules into reusable policies.

---

## ⚠️ Disclaimer

* This script is **not officially supported by F5**.
* Use it **at your own risk**.
* F5 is **not responsible** for any outcomes, issues, or damage caused by the use of this script.
* This tool is intended for internal or experimental use only.

---

## Features

* Fetch inline WAF exclusion rules from a specific HTTP load balancer.
* Build a new WAF exclusion policy object with user-provided name and description.
* POST the new policy to the Volterra API.
* Preview payload before creation and display API response for verification.

---

## Requirements

* Python 3.7+
* `requests` library (install via pip)
* Access to the Volterra/F5 API with a valid API token

---

## Usage

1. Clone the repository or download the script.

2. Install dependencies using pip: `pip install requests`

3. Run the script: `python create_waf_policy_from_lb.py`

4. Enter the requested inputs when prompted:

   Enter HTTP load balancer name: my-lb
   Enter new WAF policy name: my-new-policy
   Enter description: My WAF exclusion policy

5. The script will:

* Fetch the load balancer configuration
* Display how many WAF exclusion rules were found
* Show a preview of the POST payload
* Create a new WAF exclusion policy via API and display the API response

---

## Example Output

[GET] Fetching load balancer: my-lb
[GET] Load balancer retrieved successfully
[GET] Found 3 WAF exclusion rule(s)

===== POST PAYLOAD PREVIEW =====
{ ... }

[POST] Creating WAF exclusion policy: my-new-policy
[POST] WAF exclusion policy created successfully

===== API RESPONSE =====
{ ... }

---

## Notes

* Inline WAF rules in the load balancer (`spec.waf_exclusion.waf_exclusion_inline_rules.rules`) are copied as-is
* Ensure the policy name is unique to avoid conflicts
* This script does **not attach the policy back to any load balancer** — it only creates a standalone WAF policy

---

## License

This repository is provided as-is, with no official support or warranty. Use responsibly.
