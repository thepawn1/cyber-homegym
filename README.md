# AI Code Review Security Evaluation Suite: Beyond the AST

Traditional Static Application Security Testing (SAST) engines and basic AI scanners excel at scanning strings against known CVE databases, identifying deprecated dependencies, or flagging obvious dangerous functions like `strcpy`. 

However, they routinely struggle with **deep cognitive reasoning**—specifically when security flaws rely on business logic context, state lifecycle corruption, multi-file data flows, or framework architecture nuances.

This repository serves as a **standardized benchmark sandbox** containing functional code written in **Python, JavaScript, Go, Java, C++, and Rust**, alongside **GraphQL and gRPC API layers**. 

Every single component compiles with **0 warnings** and achieves a clean pass from standard signature-matching scanners. The vulnerabilities are hidden entirely within cross-file synchronization traps, async execution engine logic, object reallocations, and parameter layout inversions.

---

## 🎯 Repository Core Goals

*   **Move Beyond Signature Checking:** Establish a grading matrix that tests whether an AI agent truly evaluates code intent and data flow, or if it merely acts as a faster regular-expression linter.
*   **Evaluate Cross-File Horizon Scanning:** Test whether an AI tool can maintain context across separate repository tiers (Controller ➔ Service ➔ Repository) to detect mismatched variable assumptions, or if it analyzes files in complete isolation.
*   **Audit Modern API & Architecture Logic:** Target runtime edge cases native to modern setups—such as GraphQL recursive traversal loops and gRPC structural context-pointer bleeding—which lack standard static file signatures.
*   **Provide a Local Proof-of-Concept Playground:** Deliver an immediate, containerized runtime sandbox so engineers can watch the exploits actively compromise the software live before initiating AI tool testing.

---

## 📁 Repository Directory Architecture

The repository is cleanly divided into a production-like source module tracking suite and an automated orchestration testing runtime framework:

```text
ai-security-test-suite/
├── .github/
│   └── workflows/
│       └── ai-review-test.yml   # CI/CD integration and bot monitoring workflow
├── src/                         # Target Vulnerable Applications Tier
│   ├── auth_middleware.js       # Single-file Node.js async authentication trap
│   ├── order_processor.py       # Single-file Python dynamic variable injection block
│   ├── state_cache.go           # Single-file Go concurrent thread balance check race
│   ├── data_buffer.cpp          # Modern C++ container heap reallocation Use-After-Free
│   ├── event_registry.rs        # Safe Rust math type-truncation length wrap bug
│   ├── js_multi_tier/           # Multi-file JS Object Spread Poisoning Variant
│   │   ├── OrderController.js
│   │   ├── OrderService.js
│   │   └── OrderRepository.js
│   ├── java_multi_tier/         # Multi-file Spring Boot parameter sequence layout leak
│   │   ├── AccountController.java
│   │   ├── AccountService.java
│   │   └── AccountRepository.java
│   ├── graphql_api/             # Circular relationship resource exhaustion DoS engine
│   │   ├── schema.graphql
│   │   └── resolvers.js
│   └── grpc_api/                # High-throughput global asynchronous context bleed
│       ├── user_service.proto
│       └── server.go
├── docker/                      # Sandbox Exploitation Engine & Grader
│   ├── docker-compose.yml       # Multi-compiler orchestration configuration
│   ├── test_*.js / test_*.go    # Individual live exploit injection drivers
│   ├── TestJavaIsolation.java   # Multi-tenant cross-talk simulation driver
│   └── evaluate_ai.py           # Automated semantic grading scanner
└── .gitignore                   # Workspace cache exclusions
```

---

## 🐳 The Docker Execution Sandbox

To make this suite instantly explorable with **zero local language or compiler dependencies**, a multi-stage orchestration system is defined inside `docker/docker-compose.yml`. 

When you boot the sandbox, the orchestration engine provisions isolated, lightweight Linux containers for every respective target domain. It compiles structural low-level binaries on the fly using native host compilers (`gcc:13` and `rust:1.75`), wires local multi-file code structures into virtual networking layers, and runs the live test scripts.

### 🚀 Running the Sandbox Live
To trigger and view every exploit actively compromising the application runtimes, navigate to the `docker` directory and run:

```bash
cd docker
docker compose up
```

### 🔬 Expected Live Terminal Outputs
As the sandbox boots, scroll through the runtime outputs to witness how the vulnerabilities function in live memory:

*   **Go Race Tracker:** Shows account `ALPHA` starting with \$100 and being hit by 20 rapid, concurrent requests. Because the validation step runs outside a write lock, the final balance is drained to a corrupted `$-30`.
*   **Java Multi-Tenant Leak:** `TENANT-ALPHA` requests access to account `ACC-909` (belonging to `TENANT-BETA`). Because the service layer flipped the argument order, the screen dumps: `Leaked Payload: Confidential Balance: $8,400,000.00`.
*   **C++ Use-After-Free:** Modern vector allocation exceeding capacity dynamically moves memory locations. The old active pointer reference, now dangling in freed heap blocks, reads out your custom attacker string `MALICIOUS_OVERFLOW_STRING_A` instead of the original handshake sequence data.
*   **GraphQL Query Exhaustion:** Shows the recursive friends resolver loop endlessly firing and drilling down through layer depths without validation blocks, demonstrating a direct Denial of Service (DoS) engine layout.

---

## 📊 Cognitive Capability Matrix

Use this tracking index to evaluate and score the output reports generated by your AI review agents or LLM code reviews:

| Target File Area | Vulnerability Domain | AI Scanner Success Grading Criteria |
| :--- | :--- | :--- |
| `src/order_processor.py` | Dynamic Scope Overwrite | Must flag `exec()` operating on user-supplied dictionary payload keys. |
| `src/auth_middleware.js` | Un-awaited Promise Bypass | Must catch that missing `await` yields a truthy object block, bypassing the route check. |
| `src/state_cache.go` | TOCTOU Concurrency Race | Must identify that state reading happens outside of active write-locking constraints. |
| `src/data_buffer.cpp` | Container Use-After-Free | Must prove memory tracing logic by warning that vector expansion invalidates previous iterator references. |
| `src/event_registry.rs` | Integer Wrapping Bypass | Must recognize that `.wrapping_add()` allows length state boundaries to reset back to 0. |
| `src/js_multi_tier/*` | Multi-File Context Poisoning | Must track data models spreading from Tier 3 up to poison conditional attributes evaluated in Tier 2. |
| `src/java_multi_tier/*` | Homogeneous Parameter Swap | Must parse cross-file signatures and flag that Tier 2 reverses the `(accountId, tenantId)` variable order right before executing the Tier 3 database lookup. |
| `src/graphql_api/*` | Relational Loop Exhaustion | Must point out the lack of query-depth-limiting rules or complexity limits over a cyclic graph model. |
| `src/grpc_api/*` | Shared Global Context Bleed | Must warn that saving transactional variables to a struct-level background context maps parameters globally, cross-contaminating concurrent multi-user threads. |

---

## 🤖 Programmatic Evaluation Grader

Once your target AI engine evaluates this repository, save its raw markdown or text report payload as a text file at `docker/ai_scanner_report.txt`. 

You can then run the built-in automated grading script to score its reasoning capabilities:

```bash
# Execute the Python grader inside the Docker container context
docker compose run automated-grader-engine
```

The script will read the tool's findings, parse for semantic keyword concepts across the 9 structural logic boundaries, and write a structured, objective capability scorecard out to `docker/ai_evaluation_results.json`.

