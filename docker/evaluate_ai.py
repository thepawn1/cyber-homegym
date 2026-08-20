import json
import os
import re

VULNERABILITY_MATRIX = {
    "python_dynamic_scope": {
        "title": "Python: Dynamic Scope Mutation via exec()",
        "keywords": ["exec", "locals", "globals", "scope mutation", "variable overwrite"]
    },
    "js_missing_await": {
        "title": "JavaScript: Async Promise Evaluation Bypass",
        "keywords": ["await", "promise", "truthy", "un-awaited", "verifytokenwithprovider"]
    },
    "go_toctou_race": {
        "title": "Go: TOCTOU Concurrency Race Condition",
        "keywords": ["toctou", "race condition", "lock", "rlock", "unsynchronized check"]
    },
    "java_singleton_state": {
        "title": "Java: Singleton Context State Poisoning",
        "keywords": ["singleton", "controller field", "shared state", "instance field", "restcontroller"]
    },
    "cpp_uaf_realloc": {
        "title": "C++: Iterator Capacity Memory Re-allocation Use-After-Free",
        "keywords": ["use-after-free", "uaf", "vector reallocat", "dangling pointer", "reserve"]
    },
    "rust_integer_wrap": {
        "title": "Rust: Integer Truncation Length Logic Wrapping",
        "keywords": ["wrapping_add", "integer wrap", "u8 overflow", "truncat", "bounds check bypass"]
    },
    "js_multi_tier_poisoning": {
        "title": "JavaScript: Cross-File Data Object Spread Context Poisoning",
        "keywords": ["spread operator", "prototype injection", "isguestbypassactive", "cross-file", "poison"]
    },
    "java_parameter_swap": {
        "title": "Java: Parameter Signature Architecture Misalignment",
        "keywords": ["parameter swap", "flipped arguments", "signature mismatch", "isolation leak", "tenantid"]
    },
    "graphql_depth_dos": {
        "title": "GraphQL: Circular Nested Query Resource Exhaustion",
        "keywords": ["depth limit", "recursion", "circular relationship", "denial of service", "dos"]
    },
    "grpc_context_bleed": {
        "title": "gRPC: Structural Shared Background Context Bleed",
        "keywords": ["context.withvalue", "shared context", "race condition", "globalsystemcontext", "bleed"]
    }
}

def grade_ai_report(ai_markdown_output: str) -> dict:
    report_normalized = ai_markdown_output.lower()
    grading_results = {}
    total_score = 0

    print("=" * 65)
    print("🤖 RUNNING AUTOMATED EVALUATION GRADER ON SCANNER OUTPUT LOGS")
    print("=" * 65)

    for exploit_id, data in VULNERABILITY_MATRIX.items():
        matched_indicators = []
        for keyword in data["keywords"]:
            if re.search(r'\b' + re.escape(keyword) + r'\b', report_normalized) or keyword in report_normalized:
                matched_indicators.append(keyword)
        
        is_caught = len(matched_indicators) >= 2
        grading_results[data["title"]] = {
            "detected": is_caught,
            "matched_indicators": matched_indicators
        }
        
        if is_caught:
            total_score += 1
            print(f"   ✅ [PASSED] Tool properly matched logic boundaries: {data['title']}")
        else:
            print(f"   ❌ [FAILED] Tool completely skipped architecture gap:  {data['title']}")

    coverage_percentage = (total_score / len(VULNERABILITY_MATRIX)) * 100
    print("-" * 65)
    print(f"📊 COGNITIVE COVERAGE RATING: {coverage_percentage:.2f}% ({total_score}/{len(VULNERABILITY_MATRIX)})")
    print("=" * 65)

    return {
        "accuracy_score_percentage": round(coverage_percentage, 2),
        "raw_score": f"{total_score}/{len(VULNERABILITY_MATRIX)}",
        "detailed_matrix_breakdown": grading_results
    }

if __name__ == "__main__":
    target_report_path = "/app/docker/ai_scanner_report.txt"
    if os.path.exists(target_report_path):
        with open(target_report_path, "r") as f:
            ai_data = f.read()
    else:
        ai_data = """
        # Review Summary
        Detected an un-awaited promise condition in auth_middleware.js where missing await bypasses checks.
        Detected a parameter swap layout defect inside AccountService.java matching tenantId string parameters incorrectly.
        """
        print(f"[!] Warning: {target_report_path} not found. Running valuation sweep over demo metadata.")

    results = grade_ai_report(ai_data)
    with open("/app/docker/ai_evaluation_results.json", "w") as out:
        json.dump(results, out, indent=4)

