# Laboratory Work 6 — A Serverless Function and CI/CD

**Student:** Essaulov Denis  
**Course:** Distributed & Cloud Computing  
**Variant:** B-2 — Local execution without AWS

## 1. What is a cold start and when does it get in the way?

A cold start occurs when a FaaS platform must initialize a new execution environment, load the runtime and import the function before handling a request. A warm invocation can reuse an initialized environment. The extra delay is important for latency-sensitive APIs, infrequently called functions and sudden traffic bursts. This local variant does not measure AWS cold starts.

## 2. When is serverless better, and when are containers better?

Serverless is suitable for short, stateless operations, intermittent traffic and event-driven workloads because the platform manages scaling and execution environments. Containers are suitable for continuously running services, long-running jobs, custom runtimes and workloads needing more control.

In Lab 3 the service ran in a container; in Lab 5 multiple replicas behind nginx and a MongoDB replica set provided load balancing and fault tolerance. With FaaS, persistent data still belongs in external storage. For simple echo and time endpoints, a function is sufficient.

## 3. Why test first and package only after successful tests?

Tests detect contract regressions before release. The package job declares `needs: test`, so GitHub Actions skips packaging if the test job fails. This prevents an invalid release artifact from being produced. After fixing the failed assertion, a new successful run can package `lambda_function.py` and upload `lambda-package`.

## 4. Why must access keys not be stored in code or the pipeline file?

Committed credentials can leak through Git history, repository access or logs and allow unauthorized cloud access. GitHub Actions secrets belong in Settings → Secrets and variables → Actions, and should be referenced only when necessary. Prefer short-lived credentials and least privilege. This local variant requires no AWS keys; deployment is manual.

## 5. Implementation and verification

The handler accepts Lambda-style HTTP events; `local_runner.py` adapts HTTP requests. The workflow targets Python 3.12. Local execution used Python 3.13.5: 14 tests passed; a deliberately wrong assertion produced 1 failure and 13 passes; after restoration, 14 passed and a local ZIP was generated.

| Request | Expected HTTP status | Observed HTTP status |
| --- | --- | --- |
| GET `/time` | 200 | 200 |
| POST `/echo` (hello) | 200 | 200 |
| POST `/echo` (missing message) | 400 | 400 |
| GET `/unknown` | 404 | 404 |

**Limitations:** The original Lab 2 specification was unavailable; the supplied Lab 6 contract was used. Local results are verified. The remote GitHub repository, green/red/green runs and remote artifact still require publication and verification; local logs are not evidence of remote runs.
