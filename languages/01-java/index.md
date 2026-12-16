# Java

## What Java is

**Java is a programming language for building large programs that run on almost any computer, from bank servers to Android phones.** You write the code once, and a program called the JVM runs it anywhere.

**[Beginner → Advanced]** — the language, the JVM, and the backend ecosystem built on top of it. Part of the [[languages/index|languages]] course.

The reading order runs top to bottom through six themed sections: the **language** itself → how it **runs** (JVM + concurrency) → the **tooling** around it → **persistence** → **web/API** → **applied systems** built from real projects.

## Where the content comes from

Two threads run through this domain, and it's worth being honest about which is which:

- **Project-grounded** notes are distilled from two things actually built during SIWES @ IT Consortium: a Spring Boot payment sandbox (`direct-debit-sandbox-java`) and a high-throughput CSV→MySQL pipeline over RabbitMQ (`record-id-generator-java`). These carry a **Source** line and real code. The full project-embedded originals (with debugging narratives this domain trims) still live under record-id-generator-java/learning/ and direct-debit-sandbox-java/learning/.
- **Reference** notes fill the [roadmap.sh Java](https://roadmap.sh/java) topics the two projects never exercised (generics, the collections framework, GC internals, testing, ORM, virtual threads, …). These are marked **[reference — not yet exercised]** where honest, and tied back to project code wherever the link is genuine rather than forced. Reading about them is not the same as having reps — see the [[languages/01-java/02-jvm-and-concurrency/exercises/index|concurrency exercises]] for where that distinction bites.

**Conversion status:** **the whole subject revised to the teaching standard Dec 2026 — beast phase complete** (batches 1–5: sections 01–04 + 06, ~137,200 words across its numbered lessons at that point; What-first openings, numbered terms, asserted pictures, tagged quizzes, practice with a Done-when, every complete programme compiled and run under javac 21.0.13 with `-Xlint:all` — intentional failures quoted from real diagnostics, JDBC run for real against a scratch postgres:16-alpine where the driver allowed (SQL shapes labelled SQL-verified where JDBC itself could not run), JVM/GC/virtual-thread claims as measured specimens or labelled reference per lesson; the two-threads honesty above is preserved per lesson, with section 06 as the real spine; section 05 remains the signpost to backend/frameworks/spring-boot by design. Beast phase, Dec 2026: section 06 gained a three-lesson capstone assembling the SIWES spine into one finished, measured build — `record-id-capstone` (CSV ingestion with quote-aware parsing, generated ids with a deterministic source hash, idempotent store passes applied 4 then 0 over the fixture, SQL-verified store shapes on scratch Postgres, a jar built and run locally and in a real Docker image, and a measured bench plus an eleven-check hand harness; extracted programmes byte-identical to the builds first run) — and the interview bank deepened with a fourth file, Applied Systems & Capstone (10 questions). Toolchain rechecks in the beast phase: the bounded Gradle-cache search still found no PostgreSQL driver, JUnit or RabbitMQ client jar, so JDBC stays SQL-verified-not-JDBC and tests stay hand-harness; the single bounded pull of `eclipse-temurin:21-jdk-alpine` succeeded this time (after batch 5's timeout), so the capstone image was built and run for real with that base in both stages, the JRE runtime swap fragment-labelled under the one-pull bound. **Word count after the beast phase: ~153,800** (`wc -w` over the numbered `*.md` lesson files under `languages/01-java/` recursively, the numbered interview-bank files included — the same basis as the ~137,200 above).

## Sections

- [[languages/01-java/00-introduction|00 — Introduction to Java]] — what Java and the JVM are for, the six-section route, and how to tell project-grounded notes from reference notes.
### [[languages/01-java/01-language/index|01 — Language]]
The language itself, beginner to fluent.
1. [[languages/01-java/01-language/01-fundamentals|Fundamentals]] — syntax, types, variables, operators, strings, arrays, control flow, packages, access modifiers, `static`/`final`, pass-by-value, `null`, `BigDecimal`
2. [[languages/01-java/01-language/02-oop|OOP]] — classes/objects, the four pillars, inheritance, interfaces vs abstract classes, overloading/overriding, static vs dynamic binding, nested classes, `equals`/`hashCode`
3. [[languages/01-java/01-language/03-generics|Generics]] — type parameters, bounded types, wildcards, type erasure
4. [[languages/01-java/01-language/04-collections|Collections]] — `List`/`Set`/`Map`/`Queue`/`Deque`, implementation tradeoffs + Big-O, `Iterator`, `Comparable`/`Comparator`
5. [[languages/01-java/01-language/05-functional-programming|Functional Programming]] — functional interfaces, lambdas, method references, the Stream API, higher-order functions, `Optional`
6. [[languages/01-java/01-language/06-exceptions|Exceptions]] — checked vs unchecked, the hierarchy, custom exceptions, try-with-resources
7. [[languages/01-java/01-language/07-modern-java|Modern Java]] — records, sealed classes, pattern matching, `var`, text blocks, switch expressions
8. [[languages/01-java/01-language/08-core-apis|Core APIs]] — date/time, regex, IO/NIO, files, networking, modules, annotations, cryptography

### [[languages/01-java/02-jvm-and-concurrency/index|02 — JVM & Concurrency]]
How Java actually runs — the section that matters most for a low-latency/systems target.
1. [[languages/01-java/02-jvm-and-concurrency/01-jvm-internals|JVM Internals]] — class loading, bytecode, JIT, memory areas, garbage collection, tuning
2. [[languages/01-java/02-jvm-and-concurrency/02-concurrency|Concurrency]] — threads, the memory model, `java.util.concurrent`, locks, atomics/CAS, shutdown
3. [[languages/01-java/02-jvm-and-concurrency/03-virtual-threads|Virtual Threads]] — Project Loom, structured concurrency
- [[languages/01-java/02-jvm-and-concurrency/exercises/index|Exercises]] — unsolved, runnable reps (bounded blocking queue, token-bucket rate limiter)

### [[languages/01-java/03-tooling/index|03 — Tooling]]
Building, wiring, testing, and observing.
1. [[languages/01-java/03-tooling/01-build-tools|Build Tools]] — Maven, Gradle, Bazel, the wrapper, project structure
2. [[languages/01-java/03-tooling/02-dependency-injection|Dependency Injection]] — IoC, DI styles, Spring's container
3. [[languages/01-java/03-tooling/03-lombok-and-builders|Lombok & Builders]] — `@Data`/`@Builder`, DTOs, the builder pattern
4. [[languages/01-java/03-tooling/04-testing|Testing]] — JUnit, Mockito, and the TestNG/Cucumber/REST Assured/JMeter landscape
5. [[languages/01-java/03-tooling/05-logging-and-observability|Logging & Observability]] — SLF4J, Logback, Log4j2, the log-table pattern, metrics

### [[languages/01-java/04-persistence/index|04 — Persistence]]
1. [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|JDBC & Data Modeling]] — HikariCP, Flyway, SQL, primary-key design, normalization
2. [[languages/01-java/04-persistence/02-orm-jpa-hibernate|ORM: JPA & Hibernate]] — JPA, Hibernate, Spring Data JPA, Ebean

### 05 — Web & API → [[backend/frameworks/spring-boot/index|moved to backend/frameworks/spring-boot/]]
These three notes were **moved, not duplicated** — `languages/` teaches the language, `backend/frameworks/` teaches the frameworks built on it. [[languages/01-java/05-web-and-api|Signpost page]].
1. [[backend/frameworks/spring-boot/02-the-core-backend/002-spring-boot|Spring Boot]] — DI, the controller/service layering, validation, `@Async`, `@Scheduled`
2. [[backend/frameworks/spring-boot/02-the-core-backend/003-web-frameworks|Web Frameworks]] — the Spring/Quarkus/Javalin/Play landscape
3. [[backend/frameworks/spring-boot/03-designing-the-api-properly/025-api-design-and-documentation|API Design & Documentation]] — RestTemplate, config-resolution patterns, OpenAPI/springdoc

### [[languages/01-java/06-applied-systems/index|06 — Applied Systems]]
The project-grounded high-throughput work — the strongest "real engineering" signal in the domain.
1. [[languages/01-java/06-applied-systems/01-messaging-with-rabbitmq|Messaging with RabbitMQ]] — queues, DLQs, backpressure, competing consumers
2. [[languages/01-java/06-applied-systems/02-id-generation-and-idempotency|ID Generation & Idempotency]] — collision math, UUID/Snowflake/ULID, idempotent pipelines
3. [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]] — streaming vs batching, JDBC batch inserts, bulk-load tuning
4. [[languages/01-java/06-applied-systems/04-docker-for-java-apps|Docker for Java Apps]] — multi-stage builds, dev compose, resource limits
5. [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|Capstone 1: Ingest and Name Every Record]] — the capstone contract, streaming CSV ingestion with quote tracking, Snowflake-shaped ids and the deterministic source hash (run: 6 rows read, 5 parsed, 4 distinct hashes, 1 bad row)
6. [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]] — the assembled programme's dedup store (pass 1 applied 4, pass 2 applied 0), its SQL-verified twin on scratch Postgres, the labelled JDBC fragment, and a real jar-plus-image build and container run
7. [[languages/01-java/06-applied-systems/07-capstone-3-measure-it-and-prove-it|Capstone 3: Measure It and Prove It]] — batch-sweep flush arithmetic (3000 > 300 > 30) beside specimen elapsed inequalities, the dedup lookup pair, and the eleven-check hand harness proving the assembly

## Related
- [[languages/index|languages course map]]
- [[backend/index|backend]] — the Node.js/Express/Nest equivalent
- [[dsa/index|DSA]] — language-agnostic algorithms behind [[languages/01-java/01-language/04-collections|collections]]
- [[concepts/02-design-patterns/index|design patterns]]
- [[devops/03-docker/index|Docker]]
- [[languages/01-java/interview/index|Java interview prep]]: what interviewers ask about all this.
