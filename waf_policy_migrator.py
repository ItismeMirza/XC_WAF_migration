import requests
import json

# =========================
# CONFIGURATION
# =========================

BASE_URL = "https://xxxxx.console.ves.volterra.io"
NAMESPACE = "xxxx"

TOKEN = "xxxx"

HEADERS = {
    "Authorization": f"APIToken {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}


# =========================
# GET WAF RULES FROM LB
# =========================

def get_waf_rules_from_lb(lb_name):
    """
    GET HTTP load balancer config and extract
    rules from spec.waf_exclusion.waf_exclusion_inline_rules.rules
    """
    url = f"{BASE_URL}/api/config/namespaces/{NAMESPACE}/http_loadbalancers/{lb_name}"

    print(f"\n[GET] Fetching load balancer: {lb_name}")
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()

    data = response.json()

    # Corrected parsing path
    rules = (
        data
        .get("spec", {})
        .get("waf_exclusion", {})
        .get("waf_exclusion_inline_rules", {})
        .get("rules", [])
    )

    print(f"[GET] Load balancer retrieved successfully")
    print(f"[GET] Found {len(rules)} WAF exclusion rule(s)")

    return rules


# =========================
# BUILD POST PAYLOAD
# =========================

def build_post_payload(name, description, rules):
    """
    Build POST payload where rules go into:
    spec.waf_exclusion_rules[]
    """
    waf_exclusion_rules = []

    for rule in rules:
        waf_exclusion_rules.append({
            "metadata": {
                "name": rule["metadata"]["name"],
                "description": rule["metadata"].get("description", ""),
                "disable": rule["metadata"].get("disable", False)
            },
            "any_domain": rule.get("any_domain", {}),
            "any_path": rule.get("any_path", {}),
            "methods": rule.get("methods", []),
            "app_firewall_detection_control": {
                "exclude_signature_contexts": (
                    rule
                    .get("app_firewall_detection_control", {})
                    .get("exclude_signature_contexts", [])
                ),
                "exclude_violation_contexts": [],
                "exclude_attack_type_contexts": [],
                "exclude_bot_name_contexts": []
            }
        })

    payload = {
        "name": name,
        "namespace": NAMESPACE,
        "metadata": {
            "name": name,
            "namespace": NAMESPACE,
            "labels": {},
            "annotations": {},
            "description": description,
            "disable": False
        },
        "spec": {
            "waf_exclusion_rules": waf_exclusion_rules
        }
    }

    return payload


# =========================
# POST NEW WAF POLICY
# =========================

def post_waf_exclusion_policy(payload):
    """
    POST new WAF exclusion policy
    """
    url = f"{BASE_URL}/api/config/namespaces/{NAMESPACE}/waf_exclusion_policys"

    print(f"\n[POST] Creating WAF exclusion policy: {payload['name']}")
    response = requests.post(
        url,
        headers=HEADERS,
        data=json.dumps(payload)
    )
    response.raise_for_status()

    print("[POST] WAF exclusion policy created successfully")
    return response.json()


# =========================
# MAIN
# =========================

def main():
    lb_name = input("Enter HTTP load balancer name: ").strip()
    policy_name = input("Enter new WAF policy name: ").strip()
    description = input("Enter description: ").strip()

    rules = get_waf_rules_from_lb(lb_name)

    if not rules:
        print("[INFO] No WAF exclusion rules found. Nothing to create.")
        return

    payload = build_post_payload(policy_name, description, rules)

    print("\n===== POST PAYLOAD PREVIEW =====")
    print(json.dumps(payload, indent=2))

    result = post_waf_exclusion_policy(payload)

    print("\n===== API RESPONSE =====")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

