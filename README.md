# **SCRN — Complete 20-minute presentation and judge Q&A**

Virtusa Jatayu Season 6 | Use Case 2: Forward Deployed Engineering — Behavioral Fraud Intelligence

Bro, this is your **presentation preparation pack**. The goal is to make you capable of defending your project technically, explaining it to nontechnical judges, demonstrating the product, and answering difficult questions without getting stuck.

I checked your GitHub repository's README and project structure. Your project is more substantial than a simple fraud detection dashboard: it includes transaction-ledger intake, investigation workflows, event replay, detection rules, and evaluation scenarios.

One important thing: **do not present simulated results as real-world banking performance.** Your repository explicitly distinguishes fictional scenarios, benchmark experiments, and features that have not yet been validated at production scale. That honesty will actually strengthen your technical presentation.

## **Your 20-minute presentation schedule**

**Total speaking + demonstration time**

## **20:00**

| 0:00–2:00   | Introduction and problem            |
| ----------- | ----------------------------------- |
| 2:00–5:00   | Existing gap and proposed solution  |
| 5:00–8:00   | Architecture and technology         |
| 8:00–12:00  | Detection logic and investigation   |
| 12:00–17:00 | Live demonstration                  |
| 17:00–19:00 | Evaluation, limitations and roadmap |
| 19:00–20:00 | Conclusion and questions for judges |

## **Part 1 — The complete presentation script**

Read the following as though you are addressing the judging panel. The timestamps are pacing targets, not exact word counts. Use the indicated pauses, screen changes, and demonstrations to fill the 20 minutes naturally.

### **0:00–2:00 — Opening and the problem**

Slide 1: Project title and problem statement

"Good morning, respected judges, mentors, and everyone present here.

Today, I am presenting our project, **SCRN — Scam-to-Cashout Response Network**, developed for Virtusa Jatayu Season 6 under the Forward Deployed Engineering and Behavioral Fraud Intelligence use case.

Before explaining the technology, I would like to start with a simple situation.

Imagine that a person receives a fraudulent phone call. The caller convinces them to transfer ₹50,000 into an account.

The victim completes the transaction.

A few minutes later, the receiving account transfers ₹30,000 to another account and ₹20,000 to a different account. One of these accounts transfers the money again, while another initiates a cash withdrawal.

By the time the victim realizes what happened and reports the scam, the money may have moved through multiple accounts.

Now, here is the question.

**Even if we identify the original fraudulent transaction, how do investigators reconstruct where the money went, understand which accounts are connected, and determine what needs immediate attention?**

This is the problem we are addressing.

Most people think of fraud detection as a simple classification problem: is this transaction fraudulent or legitimate?

But our project looks beyond that single decision.

We focus on what happens after a suspicious payment has been made.

Our objective is to help investigators reconstruct suspicious transaction chains, examine supporting evidence, prioritize cases, and document their decisions.

That is the motivation behind SCRN."

Delivery tip: Pause for two seconds after asking how investigators follow the money. Make the judges think about the problem before introducing the solution.

### **2:00–5:00 — Existing gap and proposed solution**

Slides 2–3: Existing workflow and SCRN's approach

"Let us understand the existing challenge.

Financial institutions already have transaction-monitoring systems, fraud rules, risk engines, and investigation teams.

We are not claiming that banks lack fraud detection.

The gap we are focusing on is the investigation workflow that follows a suspected scam.

An investigator may need to examine transaction records, identify receiving accounts, inspect onward transfers, compare timestamps, request additional evidence, and record the reasoning behind a decision.

This becomes particularly challenging when multiple accounts or financial institutions are involved.

There is also an important difference between when an event happened and when the investigator learned about it.

For example, a withdrawal might occur at 5:19 PM, but the corresponding record might not become available until 5:44 PM.

An investigation system must not pretend that information was available earlier than it actually was.

This is why SCRN uses an evidence-oriented investigation approach.

Our proposed solution has five major capabilities.

First, transaction-ledger intake. The system can process transaction records and construct an investigation workspace.

Second, behavioral detection. Instead of treating every large transaction as suspicious, we examine patterns such as rapid onward movement, multiple recipients, and activity that deviates from an account's normal behavior.

Third, transaction-chain reconstruction. We help investigators follow the movement of funds from the initial receiving account toward subsequent accounts and possible cash-out events.

Fourth, case prioritization. The system organizes cases based on the evidence and signals currently available.

And fifth, event replay and auditability. Investigators can reconstruct what was known at different points in time, inspect evidence, and document their decisions.

Our system does not automatically declare someone guilty or freeze accounts.

It provides structured information to support human investigators.

The core principle is simple:

**A suspicious transaction is a signal. A defensible investigation requires evidence, context, and a clear timeline.**"

### **5:00–8:00 — System architecture**

Slide 4: Technical architecture

"Now I will explain the technical architecture.

SCRN is designed as a full-stack investigation application.

The frontend is developed using React and TypeScript, with Vite for frontend development and builds.

The frontend provides the investigator interface, including the operations desk, case investigation screens, typology analysis, event replay, and activity records.

The backend uses Python with FastAPI.

FastAPI exposes the investigation operations through APIs and coordinates requests with the persistence layer.

For the local deployment, we use PostgreSQL to store investigation workspaces, case projections, revisions, and analyst activity.

One important architectural decision is that the investigation rules are shared between the public browser demonstration and the local backend workflow.

The local backend invokes a Node.js worker to execute these shared TypeScript rules.

This helps us avoid implementing two different versions of the same investigation logic.

The public demonstration can process CSV files in the browser and persist workspace data using IndexedDB.

The local Docker-based application instead uses PostgreSQL for persistence.

This distinction is important because the public browser demonstration and the local backend are not identical deployment environments.

Now let us follow a transaction through the system.

First, a transaction record is imported.

Second, the application validates and interprets the ledger information.

Third, the detection logic evaluates relevant transaction patterns.

Fourth, candidate investigations and supporting evidence are assembled.

Fifth, the investigator opens a case and examines the sequence of events.

Finally, the investigator records a disposition, and the system maintains an activity history.

We have also structured the project for local execution using Docker Compose.

This makes it easier to reproduce the demonstration without manually setting up every service.

The architecture is intended to support reproducible investigation workflows. We have not yet established that it scales to full production banking volumes."

Architecture diagram to show on your slide

**Transaction CSV / Fictional ledger**

**Ledger intake and validation**

**Shared TypeScript detection and investigation rules**

**React frontend**

Browser + IndexedDB

**FastAPI backend**

Node worker + PostgreSQL

**Case investigation · Replay · Audit**

### **8:00–12:00 — Detection logic, behavioral intelligence, and evidence**

Slides 5–6: Detection logic and event replay

"Next, I will explain how SCRN evaluates suspicious activity.

Consider an account that usually receives a small number of transactions.

Suddenly, it receives money from multiple unrelated senders within a short period.

A significant portion of that incoming amount is then transferred to another account.

This behavior may justify additional investigation.

But we cannot assume that every account showing this pattern is fraudulent.

A business, a clinic, or a legitimate payment aggregator might exhibit similar transaction patterns.

This creates the problem of false positives.

Our approach is to evaluate behavioral evidence rather than relying on a single suspicious-looking number.

For example, the system can examine the number of recent senders, the value of incoming and outgoing transactions, and the speed of onward movement.

The repository includes two versions of a queue policy to illustrate why rule design matters.

In one fictional example, the first version flags eight clinic sweeps and one unusual account.

The second version narrows the results to the unusual account.

This demonstrates that changing the detection policy can significantly affect the investigator's workload.

It is a controlled example, not a claim of production-level accuracy.

Another important concept is **partial observability**.

Suppose our institution can see money leaving an account and entering another bank.

We may know the destination account identifier and transfer amount, but we cannot automatically know what happened inside the other bank.

Therefore, SCRN distinguishes observed evidence from information that is missing or inferred.

Now consider the event replay capability.

Every event may have two relevant timestamps.

The event time tells us when the financial activity occurred.

The observation time tells us when the investigator's system received or learned about the record.

This distinction matters enormously.

If a withdrawal happened before the relevant record arrived, we cannot claim our system could have prevented that withdrawal using information it did not yet possess.

Our replay mechanism allows investigators to move forward or backward through the evidence timeline.

When we move backward, information that had not yet been observed must disappear from the investigation state.

The case priority should also be recomputed using only the evidence available at that point.

This avoids hindsight bias.

Finally, we maintain evidence references and an activity history so that decisions can be reviewed later.

Our objective is not simply to generate a risk label.

It is to provide an understandable, reproducible investigation trail."

### **12:00–17:00 — Live demonstration**

Slides 7–9: Switch from PowerPoint to the application

Open [SCRN Ledger Intake](https://begins-amber.vercel.app/ingest?utm_source=chatgpt.com)

This is the most important five minutes. Your judges should see the system working, not just hear about it.

**Live demonstration checklist**

Tick during practice

**Load fictional bank A example**

0:00–0:45

Explain the source ledger and home-bank scope.

**Compare V1 and V2**

0:45–1:30

Show how different queue policies affect alerts.

**Open Receipts · ONWARD-1**

1:30–2:45

Inspect the four incoming transfers and onward debit.

**Add fictional bank B disclosure**

2:45–4:00

Replay the delayed ATM evidence.

**Show case evidence and limits**

4:00–5:00

Explain what is observed, inferred, and unknown.

0 of 5 practiced

Reset

#### **Demo step 1 — Import a fictional ledger**

"Now I would like to demonstrate the application using fictional financial transaction records.

Here we have the ledger intake interface.

Instead of relying only on predefined dashboard cases, this workflow allows us to import transaction records and construct a new investigation workspace.

For this demonstration, I will load the fictional Bank A example.

Notice that the workspace is scoped to a particular institution.

This is intentional. A bank cannot automatically inspect every other bank's internal transaction history.

The system must work with the records actually available to it."

#### **Demo step 2 — Compare the detection policies**

"Now I will compare two detection policies.

The first policy uses a fixed threshold to identify rapid onward movement of incoming funds.

The second policy additionally considers historical account behavior.

In this fictional example, the first policy identifies nine qualifying accounts, including eight routine clinic sweeps and one unusual account.

The second policy narrows the qualifying accounts to the unusual account.

This illustrates how historical context can reduce alerts in a particular scenario.

However, fewer alerts do not automatically mean better fraud detection. We must also check whether the system missed suspicious activity."

#### **Demo step 3 — Open an investigation**

"Next, I will open the ONWARD-1 investigation.

The account receives four incoming transfers totaling ₹2,45,000.

At 17:10 UTC, an outgoing debit of ₹2,00,000 crosses the configured thresholds.

The account also has four recent senders, which is unusual under the fictional scenario.

Now we can examine the transaction sequence and supporting evidence.

Notice that one of the receiving accounts belongs to Bank B.

At this point, our home-bank visibility ends.

We can see the outgoing transfer, but we cannot automatically claim to know what happened afterward."

#### **Demo step 4 — Add the second-bank evidence**

"Now I will add the fictional Bank B disclosure.

This provides additional information about activity at the destination institution.

We can now see an ATM withdrawal record for ₹60,000.

The withdrawal occurred at 17:19 UTC, but the record became available at 17:44 UTC.

The initial review opportunity was nine minutes before the withdrawal.

This is a simulated opportunity window, not proof that the withdrawal could have been prevented.

Now I will use the event replay controls.

When I move backward to a point before the Bank B disclosure arrived, the withdrawal information disappears.

When I move forward again, the information becomes available.

This is one of the central capabilities of SCRN: reconstructing the evidence that an investigator could actually have seen at each point."

#### **Demo step 5 — Explain attribution uncertainty**

"One final technical detail is fund attribution.

Suppose several payments enter the same account before a larger outgoing payment.

We cannot necessarily identify which incoming rupees funded which part of the outgoing transaction.

For the nominated ₹45,000 incoming payment, the system presents a possible contribution range of zero to 22.5 percent of the ₹2,00,000 outgoing debit.

It can also show estimates under FIFO and pro-rata assumptions.

These are conditional estimates, not proof of ownership of the outgoing funds.

This distinction matters because an investigation tool should communicate uncertainty rather than invent certainty.

That completes the core demonstration."

### **17:00–19:00 — Evaluation, limitations and future scope**

Slide 10: Experimental evaluation

"Next, I would like to discuss how we evaluate the project.

A working demonstration alone is not sufficient to establish that a fraud detection system performs well.

Therefore, our repository separates fictional investigation scenarios from external benchmark evaluations.

We use IBM's synthetic anti-money-laundering transaction dataset and the Elliptic Bitcoin transaction dataset for separate experiments.

These datasets allow us to examine detection behavior, false alerts, and ranking performance.

Our results also reveal limitations.

For example, in a held-out IBM transaction window, both tested ranking policies missed the single labeled positive transaction.

In a separate multi-day Bank 070 experiment, the fixed-threshold policy detected three of nine labeled positive debits, while the historical behavioral policy detected none.

This is important because the behavioral policy produced fewer alerts but also lost the positive detections achieved by the simpler rule.

On the Elliptic dataset, a local-feature model identified 18 confirmed illicit transactions in the first 20 reviews, while adding one-hop graph features identified 12.

This shows that more complex graph information does not automatically improve performance.

These results are not directly comparable across datasets and should not be interpreted as real-world Indian scam recovery rates.

We also recognize important engineering limitations.

The prototype uses synthetic demonstration data and does not connect to live banking infrastructure.

Production authentication, institutional authorization, large-scale performance testing, and real-world validation remain future requirements.

Our next steps include stronger evaluation on representative data, improved cross-institution evidence workflows, additional detection strategies, and rigorous operational testing.

The long-term objective is to help investigators use available information more effectively while preserving human oversight."

### **19:00–20:00 — Closing statement**

Slide 11: Conclusion and thank you

"To conclude, SCRN is built around a simple but important idea.

Fraud investigation should not end with identifying a suspicious transaction.

Investigators also need to understand how funds moved, which evidence is available, what remains unknown, and how their decisions can be justified.

Our prototype brings transaction-ledger intake, behavioral analysis, money-flow reconstruction, time-aware replay, and human-reviewed case management into one investigation workflow.

We have also made an effort to evaluate our approach, document failures, and clearly separate simulated capabilities from production requirements.

**Our vision is to move from isolated fraud alerts toward evidence-driven, time-aware investigation.**

Thank you for your time. We would be happy to demonstrate any specific part of the system or answer your technical questions."

## **Part 2 — Questions you can ask the judges**

Don't interrogate the panel. After your presentation, choose **one thoughtful question** if the format allows it.

Recommended

"From your experience with banking fraud operations, which would be more valuable to prioritize next: reducing false-positive investigations or improving the speed of cross-bank evidence availability?"

**For a technical judge**

"What additional evidence or evaluation would you expect before considering a system like SCRN for a controlled banking pilot?"

**For a product or business judge**

"Which operational metric would matter most in evaluating this solution: investigator review time, confirmed case yield, or time to actionable evidence?"

Avoid asking the judges whether your project is good enough to win. Ask questions that demonstrate you understand real deployment constraints.

## **Part 3 — Questions judges are likely to ask, with strong answers**

These are the questions you should rehearse. I've included the difficult ones, especially questions that distinguish a real engineering project from a polished dashboard.

### **A. Problem statement and innovation**

**1. What exactly is SCRN?**

SCRN stands for Scam-to-Cashout Response Network. It is an investigator-focused prototype that analyzes suspicious transaction movement, reconstructs account connections, and helps analysts review evidence and prioritize cases.

**2. Why is this problem important?**

Because identifying an initial suspicious payment does not automatically reveal its onward movement. Investigators need timely, reliable evidence to understand the chain and determine appropriate next steps.

**3. How is SCRN different from a conventional fraud detection system?**

Conventional fraud detection often emphasizes scoring individual transactions. SCRN emphasizes the downstream investigation workflow: connected transfers, evidence availability, event replay, and human decisions. It complements existing detection systems rather than replacing them.

**4. What is your project's main innovation?**

The strongest differentiator is combining transaction-chain investigation with observation-time-aware replay and evidence-grounded case management. The system distinguishes what actually happened from what the investigator could have known at the time.

**5. Why would a bank need this if it already has fraud software?**

Banks may already have sophisticated fraud systems. Our prototype explores how to organize investigation evidence and reduce friction after an alert. Its usefulness alongside existing systems would need validation with actual investigators.

**6. Why did you choose the name SCRN?**

The name represents the investigation journey from a suspected scam transfer toward possible cash-out. It describes the workflow we are trying to support, not a promise that we can always trace or recover funds.

### **B. Architecture and technical implementation**

**7. Why did you choose React and TypeScript?**

React makes it easier to build reusable investigation screens and interactive timelines. TypeScript provides stronger interfaces for case records, evidence, and application state, reducing some classes of implementation errors.

**8. Why FastAPI instead of Node.js for the entire backend?**

FastAPI provides a straightforward Python API layer and supports our Python-based ledger ingestion and discovery components. The local workbench also uses a Node worker to execute shared TypeScript investigation rules, avoiding a duplicate rule implementation.

**9. Why PostgreSQL?**

The local application needs durable storage for transaction events, case revisions, and analyst decisions. PostgreSQL supports transactional writes and constraints, which are useful for maintaining consistent investigation records.

**10. What is IndexedDB doing in your project?**

The public browser demonstration persists a visitor's workspace locally in IndexedDB. This lets users refresh the page without immediately losing their imported demonstration data. It is not a shared bank database.

**11. What is Pyodide and why is it used?**

Pyodide enables Python code to execute inside a browser environment through WebAssembly. We use it in the ledger workflow so Python ingestion and discovery components can run in the public browser demonstration.

**12. What happens when a transaction CSV is uploaded?**

The system validates and normalizes the records, preserves event and observation timestamps, appends accepted events, evaluates eligible transaction patterns, constructs case projections, and makes the resulting evidence available for investigation.

**13. What happens if the same CSV is imported twice?**

The ledger workflow includes duplicate handling. Identical retries are counted rather than blindly adding duplicate events. However, source records without stable transaction IDs create identity limitations, which the documentation explicitly acknowledges.

**14. What is the purpose of Docker?**

Docker packages the application and its runtime dependencies for reproducible local execution. Docker Compose coordinates the local application and database services, making the environment easier to recreate.

**15. Is your deployed Vercel application connected to the PostgreSQL database?**

The public Vercel demonstration processes and stores its ledger workspace inside the visitor's browser. The Docker-based local application uses FastAPI and PostgreSQL. They are separate deployment modes.

### **C. Fraud detection and financial reasoning**

**16. Are you using artificial intelligence or machine learning?**

The project includes deterministic behavioral rules and separate machine-learning benchmark experiments. We should not describe every detector as AI. The investigation workflow itself is primarily evidence- and rule-driven.

**17. What is a mule account?**

A mule account is an account used to receive or move illicit funds, sometimes by someone who knowingly participates and sometimes by someone who has been deceived. Suspicious account activity alone does not establish that an account holder is a mule.

**18. What is fan-in?**

Fan-in describes incoming activity from multiple senders into one account. A sudden increase in distinct senders may be relevant when compared with the account's usual activity.

**19. What is fan-out?**

Fan-out describes an account distributing funds to multiple recipients. Rapid fan-out following incoming payments can justify investigation, but it can also occur in legitimate operations.

**20. What is your V1 detection rule?**

In the ledger workflow, V1 examines previously received credits within the preceding 30 event-time minutes and requires at least 65% cumulative onward value since the earliest eligible credit.

**21. How is V2 different?**

V2 adds a historical behavioral condition: fan-in must exceed the account's comparable prior-day window by more than three standard deviations. It requires three complete days of history and uses a standard-deviation floor of one sender.

**22. Is V2 automatically better than V1?**

No. In our multi-day IBM Bank 070 experiment, V2 generated fewer alerts but missed all nine labeled positive debits, while V1 detected three. This demonstrates that reducing alert volume can damage recall.

**23. What is a false positive?**

A false positive is legitimate activity flagged as suspicious. It creates unnecessary investigation work and may cause harm if an institution acts on the alert without sufficient evidence.

**24. What is a false negative?**

A false negative is suspicious or fraudulent activity that a detector fails to identify. It matters because investigators may never review the relevant transaction.

**25. Why can't you prove which incoming payment funded an outgoing transfer?**

Money is fungible and account balances may include funds we cannot observe. Without complete balance and transaction information, FIFO and pro-rata calculations are assumptions rather than proof of exact fund ownership.

### **D. Event replay, security, and real-world limitations**

**26. What is the difference between event_time and observed_at?**

event_time represents when a transaction occurred. observed_at represents when its record became available to the system. They may differ because information can arrive late.

**27. Why is event replay important?**

It allows an investigator to reconstruct what information was available at a particular point. That prevents us from evaluating historical decisions using evidence that only arrived later.

**28. Can your system automatically freeze a bank account?**

No. The prototype has no authority to freeze, block, recall, or reverse payments. Those actions require authorized financial institutions and appropriate legal and operational procedures.

**29. Can your system access other banks' transactions?**

Not automatically. The demo simulates partner disclosures. A real deployment would require an authorized mechanism for exchanging evidence between participating institutions.

**30. How do you protect customer privacy?**

The prototype uses synthetic data, masks identifiers in the investigator interface, and avoids live banking credentials. A production deployment would require stronger identity, access, retention, and governance controls.

**31. Is your system secure enough for a bank today?**

No. It is a prototype, not a certified banking platform. Production authentication, authorization, source verification, key management, audit integrity, and security testing remain essential work.

**32. How do you prevent two investigators from overwriting each other's decisions?**

The discovered-ledger review workflow uses case revisions and expected-revision checks. A stale update can return HTTP 409, requiring the investigator to reload rather than silently overwrite newer work.

**33. What happens if the bank sends incorrect or delayed data?**

Delayed records are represented using their observation times. Incorrect source data is a harder problem; the prototype does not independently authenticate every declared source, so real-world source verification remains a prerequisite.

**34. What if the system identifies an innocent person as suspicious?**

The system presents evidence and uncertainty rather than automatically accusing the account holder. Analysts can dismiss cases or request more information, with their rationale recorded.

**35. Can this system recover stolen money?**

No. SCRN supports investigation and may help identify time-sensitive evidence. It cannot guarantee recovery, and its prototype has no payment intervention authority.

### **E. Difficult evaluation and business questions**

**36. What is your project's accuracy?**

There is no single meaningful accuracy number across all our workflows. The experiments use different datasets, label definitions, and review budgets. We report individual benchmark outcomes and limitations rather than claiming one universal fraud detection accuracy.

**37. Why did your IBM experiment miss the labeled suspicious transaction?**

The selected short evaluation window contained only one labeled positive debit in the held-out portion, and neither policy ranked it within the review budget. The short window also provided insufficient history for V2. This exposes limitations in the evaluation setup and the rules.

**38. Why did adding graph features make Elliptic's top-20 result worse?**

Graph features are not automatically useful. In our experiment, the one-hop model reduced the confirmed illicit yield in the first 20 reviews from 18 to 12. The failure audit also identifies illicit transactions that graph context ranked worse.

**39. How many actual scam victims have benefited from SCRN?**

None have been documented. The project has not been deployed in a real banking investigation, and we do not claim recovered funds or prevented losses.

**40. What is the biggest technical limitation?**

The gap between reproducible prototype behavior and validated banking operations. We need representative data, authenticated cross-institution evidence, production security, and operational evaluation.

**41. How would you measure business impact?**

I would measure confirmed suspicious cases per analyst review, false-alert workload, time to actionable evidence, case reconstruction time, and eventually validated intervention outcomes in an authorized pilot.

**42. What would you do with six more months?**

I would prioritize source authentication, production-grade access control, better historical profiles, realistic evaluation with authorized partners, and a controlled investigator study measuring review time and correctness.

**43. What is the difference between SCRN and a graph visualization tool?**

A graph visualization shows connections. SCRN also models when evidence becomes available, evaluates behavioral rules, constructs reviewable cases, maintains revisions, and records human decisions.

**44. Can SCRN process millions of transactions?**

We have not demonstrated sustained production-scale throughput. The current implementation rebuilds projections from accumulated records, so incremental processing and performance engineering would be needed for large-scale deployment.

**45. Why should we select your project?**

Because it addresses a practical investigation problem with a working, reproducible prototype. We have implemented evidence timelines, ledger intake, case workflows, and benchmark evaluation, while documenting failure cases and real-world deployment limitations rather than hiding them.

## **Part 4 — Five technical facts you absolutely must remember**

V1 onward threshold

# **65%**

Within the defined 30-minute credit window

V2 historical threshold

# **3σ**

Above comparable historical fan-in, with sufficient history

IBM Bank 070 labeled positives detected

# **3/9 vs 0/9**

V1 versus V2, in that experiment

Elliptic confirmed illicit in top 20 reviews

# **18 vs 12**

Local features versus local + one-hop features

These figures come from the repository's documented rules and experiments. They are not production performance guarantees.

## **Part 5 — Practice like a judge is watching**

Here's a quick interactive viva practice. Pick an answer, and I'll explain whether it's technically defensible.

Judge simulation

Question 1 of 4

**A judge asks: Your behavioral V2 detector generated fewer alerts. Does that prove it is better?**

Yes, because fewer alerts always means higher accuracy.

No, because it also missed positives that V1 detected.

Yes, because historical features guarantee better predictions.

PreviousNext question&#x20;

## **Part 6 — How to handle the judging panel**

Keep your presentation style professional, even if the panel challenges you.

- **If a judge interrupts:** Stop, answer their question, and return to your explanation.
- **If you don't know:** Say, "That is a valid point. We have not implemented or evaluated that aspect yet. Our next step would be..." Don't invent technical claims.
- **If the demo fails:** Explain the intended workflow and switch to a prepared recording or screenshots.
- **If they challenge your results:** Show the experimental limitations. A failed experiment that you understand is more defensible than a fabricated success.
- **If they ask what you personally developed:** Explain your actual contribution, not everything the repository contains.

The biggest mistake would be presenting SCRN as a fully operational banking fraud prevention system. Present it as a **working investigation prototype with measurable experiments, known limitations, and a credible path toward a controlled pilot**.

## **Your final 30-second pitch**

> SCRN addresses the investigation gap after a suspicious financial transfer. It helps investigators reconstruct onward transaction chains, evaluate behavioral signals, replay evidence according to when it became available, and document human-reviewed decisions. Our prototype demonstrates these workflows using fictional banking scenarios and separate public benchmark experiments. We are not claiming automated fund recovery or production readiness. We are demonstrating how evidence-driven investigation can become more structured, reproducible, and time-aware.

### **Repository references for your preparation**

[SCRN source code](https://github.com/vallabhatech/begins?utm_source=chatgpt.com) · [Ledger architecture](https://github.com/vallabhatech/begins/blob/main/docs/LEDGER_ARCHITECTURE.md?utm_source=chatgpt.com) · [Benchmark methodology and results](https://github.com/vallabhatech/begins/blob/main/experiments/README.md?utm_source=chatgpt.com) · [Security and governance](https://github.com/vallabhatech/begins/blob/main/docs/PRIVACY_AND_GOVERNANCE.md?utm_source=chatgpt.com)

**One final recommendation:** Rehearse the 20-minute script twice with the actual application open. Time each section, verify that the demonstration steps still work, and memorize the reasoning behind the detection thresholds and benchmark failures. That's what will help you handle unexpected questions, not just deliver a memorized speech.
