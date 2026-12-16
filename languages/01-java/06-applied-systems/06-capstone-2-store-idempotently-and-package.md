---
id: bc3e566d-3dca-4bb5-954c-d744b581f7a6
---

# Capstone 2: Store Idempotently and Package It

**The assembled programme stores records through a source-hash dedup rule — first pass applies, re-run applies nothing — and packages into one jar.**

## Before you start
<!-- bite: 8d7230d0-3fb9-425a-94aa-b6df443232a9 -->

You need [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|05 — Capstone 1: Ingest and Name Every Record]] for the fixture and the two names per record, [[languages/01-java/06-applied-systems/02-id-generation-and-idempotency|02 — ID Generation & Idempotency]] for the business-key design, [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|01 — JDBC & Data Modeling]] for keys, bound parameters and the injection pair, and [[languages/01-java/06-applied-systems/04-docker-for-java-apps|04 — Docker for Java Apps]] for the multi-stage shape this lesson applies. The Java programme is run as printed; the SQL shapes are verified against scratch Postgres and labelled SQL-verified, not JDBC-verified, for the toolchain reason in Where we stopped.

After this lesson you will be able to:

1. Assemble ingest, naming, staging and a dedup store into one programme, and predict its two passes: applied $4$ then applied $0$.
2. State the SQL twin of the dedup rule — a unique `source_hash` with a conflict-safe insert — and show it inserting $4$ rows, then $0$ on the re-run.
3. Package the programme as a jar, build a two-stage Docker image from the one pulled base image, and run the packaged jar inside a container against the mounted fixture.

Study route: the assembled programme and its two passes, the SQL shape with its picture, the labelled JDBC fragment, then the packaging steps.

## What storing idempotently and packaging are
<!-- bite: 6a085067-844d-4f30-8458-c11766ae5d0f -->

Last lesson ended with named deliveries and a gap — five generated ids, four hashes. A store is where that gap gets spent. Storing idempotently means the write path recognises the same source record twice and applies it once: the unique constraint on the source hash is the recognition, and a duplicate landing on it is a handled no-op rather than an error or a second row. Packaging is the other half of finishing: the same programme, compiled into one jar, run by `java -jar` locally and by a container's entrypoint anywhere else, with the database and broker declared beside it instead of assumed to pre-exist on somebody's laptop.

## Think of it like this
<!-- bite: 5e10962d-a9b3-49e2-81a5-a847b8fa756e -->

Think of the filing cabinet behind the intake desk. Each parcel arriving with a sender reference is filed by that reference; when the same parcel arrives a second time, the clerk checks the drawer, finds the reference already filed, and sets the parcel aside with a note instead of filing a twin. The intake sticker number is fresh every time and is never what the clerk searches by. Packaging is putting the desk, the cabinet rules printed on the lid, and the clerk's instructions into one sealed trolley that any office can roll out unchanged.

**Where the analogy stops working.** A clerk can be persuaded, tired or sloppy; a unique constraint cannot. And the trolley in software is not sealed by tape but by layers: only the jar crosses from the builder stage into the runtime stage, and the database's data lives on a volume that survives the trolley being thrown away.

## Where we stopped
<!-- bite: be0fd5d8-4b30-4965-a1cd-a33144cdd067 -->

**Source:** the assembled spine again — the record-id pipeline's store and batch shapes, the persistence lesson's key split, and the Docker lesson's multi-stage boundary, applied here to the capstone programme rather than re-taught. Files built by this lesson: `RecordIdCapstone.java` (the assembled programme), `schema-capstone.sql`, and `Dockerfile`, all printed in full below; `orders.csv` and `RecordIngest.java` from Capstone 1 stay in the folder. Run status, itemised and split exactly as the toolchain verdicts dictate:

- `RecordIdCapstone` compiled with `javac -Xlint:all` clean and ran twice over the fixture inside one process: pass 1 applied $4$, pass 2 applied $0$.

## Where we stopped: the toolchain verdicts
<!-- bite: cfb2d009-97b8-45fc-8a23-d7089bad4da5 -->

- The SQL ran via `psql` against a labelled scratch `postgres:16-alpine` container (created for the run, removed after): insert $4$, conflict-safe rerun insert $0$, grouped sums and the injection pair below. It is **SQL-verified, not JDBC-verified**: the bounded search of `~/.gradle/caches/modules-2/files-2.1/` this phase found no PostgreSQL driver jar (no `org.postgresql` entry at all), so every `java.sql` spelling here is a labelled fragment — the batch-5 verdict, rechecked and unchanged.
- Docker moved past fragment this phase: the single bounded pull of `eclipse-temurin:21-jdk-alpine` **succeeded** (the earlier batch's timed-out attempt is the Docker lesson's story, not this one's), the image was built with `docker build --load`, and `docker run --rm` printed the identical two passes. The runtime stage locally reuses that same JDK base under the one-pull bound — the image is $372$ MB for exactly that reason — while the production swap to a JRE runtime base is a labelled one-line fragment. The compose stack beside the app is likewise a labelled fragment; no compose stack was run.

## Terms used in the store and the package
<!-- bite: 9c14d723-f16f-4ddc-907e-ee9201b5b558 -->

1. **Dedup store**: The structure that applies a record only if its source hash is unseen. Here it is two maps — by source hash and by generated id — standing in for the two unique constraints the SQL table declares.
2. **Unique constraint**: The database rule that refuses a second row carrying the same value in `source_hash` (or `generated_id`). It is the recognition mechanism; the application code only decides what a refusal means.
3. **Conflict-safe insert**: An insert written so a conflict is an expected outcome, not an exception — Postgres spells it `ON CONFLICT (source_hash) DO NOTHING`, and the rerun reports $0$ rows inserted.
4. **Tail flush**: The final partial stage of records, smaller than the batch size, written out at end of input instead of waiting for a batch that will never fill.

## Terms used in the store and the package: continued
<!-- bite: 9255b79a-5b21-4dc6-ad84-5ee180661827 -->

5. **Builder stage / runtime stage**: The two `FROM` halves of a multi-stage Dockerfile. The builder holds the JDK, sources and caches; the runtime stage receives only the jar across `COPY --from=builder`.
6. **ENTRYPOINT (exec form)**: `ENTRYPOINT ["java", "-jar", "app.jar"]` — the container's main process is the JVM itself, receiving signals directly with no shell between the daemon and Java.

**Done when** each term can be pointed at below — the conflict-safe insert in the SQL run, the tail flush in pass 1's third flush, the entrypoint at the Dockerfile's last line.

## The contract for this stage
<!-- bite: f404f631-f6d9-407e-88c1-1e61ae579de9 -->

Input: `orders.csv`, as fixed in Capstone 1, plus a batch size (default $2$, so the tail is visible on five valid records). Output: two pass lines (`applied`, `skippedDuplicates`, `bad`, `flushes` per pass), one stored line per applied record, the store size, and per-currency totals. The SQL contract mirrors it: insert the four applied records once, insert them again conflict-safely and insert $0$, sums GHS $2000.00$ and USD $1750.00$ throughout.

## Step 1: assemble the programme
<!-- bite: c7145845-f1bf-46e2-a9fc-e198b845613d -->

**Step 1** — save as `RecordIdCapstone.java` beside `orders.csv`, compile with `javac -Xlint:all -d out RecordIdCapstone.java`, run with `java -cp out RecordIdCapstone orders.csv`. Predict pass 1 first: $5$ valid stagings, flushes at $2, 2$, then the tail $1$ — $3$ flushes, applied $4$.

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.LongSupplier;

public class RecordIdCapstone {
    record SourceRecord(String sourceTxId, String sourceId, String sourceDate,
                        String merchantId, BigDecimal amount, String currency, String buyer) {}

    record StoredRecord(long generatedId, String sourceHash, SourceRecord source) {}

    static class SnowflakeGenerator {
        private static final long EPOCH = 1577836800000L;
        private long lastTimestamp = -1;
        private long sequence = 0;
        private final long workerId;
        private final LongSupplier clock;

        SnowflakeGenerator(long workerId, LongSupplier clock) {
            this.workerId = workerId;
            this.clock = clock;
        }

        synchronized long nextId() {
            long now = clock.getAsLong();
            if (now < lastTimestamp) {
                throw new IllegalStateException("clock moved backwards by " + (lastTimestamp - now) + " ms; refusing to generate");
            }
            if (now == lastTimestamp) {
                sequence = (sequence + 1) & 0xFFFL;
                if (sequence == 0) {
                    now = waitNextMillis(lastTimestamp);
                }
            } else {
                sequence = 0;
            }
            lastTimestamp = now;
            return ((now - EPOCH) << 22) | (workerId << 12) | sequence;
        }

        private long waitNextMillis(long last) {
            long now = clock.getAsLong();
            while (now <= last) now = clock.getAsLong();
            return now;
        }
    }

    static class DedupStore {
        private final Map<String, StoredRecord> bySourceHash = new LinkedHashMap<>();
        private final Map<Long, StoredRecord> byGeneratedId = new HashMap<>();

        boolean apply(StoredRecord record) {
            if (bySourceHash.containsKey(record.sourceHash())) return false;
            if (byGeneratedId.containsKey(record.generatedId())) return false;
            bySourceHash.put(record.sourceHash(), record);
            byGeneratedId.put(record.generatedId(), record);
            return true;
        }

        int size() { return bySourceHash.size(); }
        List<StoredRecord> all() { return List.copyOf(bySourceHash.values()); }
    }

    static String[] splitCsv(String line) {
        List<String> fields = new ArrayList<>();
        StringBuilder current = new StringBuilder();
        boolean inQuotes = false;
        for (char c : line.toCharArray()) {
            if (c == '"') inQuotes = !inQuotes;
            else if (c == ',' && !inQuotes) { fields.add(current.toString().trim()); current.setLength(0); }
            else current.append(c);
        }
        fields.add(current.toString().trim());
        return fields.toArray(new String[0]);
    }

    static String computeHash(String sourceTxId, String sourceId, String sourceDate) {
        String input = sourceTxId + "|" + sourceId + "|" + sourceDate;
        try {
            byte[] hash = MessageDigest.getInstance("SHA-256").digest(input.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(hash);
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }

    static List<SourceRecord> readRecords(Path file, int[] badCounter) throws IOException {
        List<SourceRecord> records = new ArrayList<>();
        try (BufferedReader reader = Files.newBufferedReader(file, StandardCharsets.UTF_8)) {
            reader.readLine();
            String line;
            while ((line = reader.readLine()) != null) {
                String[] f = splitCsv(line);
                if (f.length != 7) { badCounter[0]++; continue; }
                BigDecimal amount;
                try {
                    amount = new BigDecimal(f[4]);
                } catch (NumberFormatException e) {
                    badCounter[0]++;
                    continue;
                }
                records.add(new SourceRecord(f[0], f[1], f[2], f[3], amount, f[5], f[6]));
            }
        }
        return records;
    }

    public static void main(String[] args) throws IOException {
        Path file = Path.of(args.length > 0 ? args[0] : "orders.csv");
        int batchSize = args.length > 1 ? Integer.parseInt(args[1]) : 2;
        long fixedNow = 1767225600000L;
        SnowflakeGenerator generator = new SnowflakeGenerator(7, () -> fixedNow);
        DedupStore store = new DedupStore();

        for (int pass = 1; pass <= 2; pass++) {
            int[] bad = {0};
            List<SourceRecord> records = readRecords(file, bad);
            int applied = 0;
            int skippedDuplicates = 0;
            List<StoredRecord> staged = new ArrayList<>();
            int flushes = 0;
            for (SourceRecord source : records) {
                String hash = computeHash(source.sourceTxId(), source.sourceId(), source.sourceDate());
                StoredRecord candidate = new StoredRecord(generator.nextId(), hash, source);
                staged.add(candidate);
                if (staged.size() == batchSize) {
                    for (StoredRecord s : staged) {
                        if (store.apply(s)) applied++; else skippedDuplicates++;
                    }
                    flushes++;
                    staged.clear();
                }
            }
            if (!staged.isEmpty()) {
                for (StoredRecord s : staged) {
                    if (store.apply(s)) applied++; else skippedDuplicates++;
                }
                flushes++;
                staged.clear();
            }
            System.out.println("pass=" + pass + " applied=" + applied + " skippedDuplicates=" + skippedDuplicates
                    + " bad=" + bad[0] + " flushes=" + flushes + " batchSize=" + batchSize);
        }

        Map<String, BigDecimal> totals = new LinkedHashMap<>();
        for (StoredRecord stored : store.all()) {
            totals.merge(stored.source().currency(), stored.source().amount(), BigDecimal::add);
            System.out.println("stored generatedId=" + stored.generatedId() + " sourceTx=" + stored.source().sourceTxId()
                    + " hash=" + stored.sourceHash() + " amount=" + stored.source().amount()
                    + " currency=" + stored.source().currency());
        }
        System.out.println("store size=" + store.size());
        totals.forEach((currency, total) -> System.out.println("total " + currency + "=" + total));
    }
}
```

## Step 1: what it printed
<!-- bite: ef3ab7c7-faee-439b-8eed-5b45e172e588 -->

Pass 1 printed `pass=1 applied=4 skippedDuplicates=1 bad=1 flushes=3 batchSize=2`: five valid deliveries staged $2, 2$, then the tail $1$ flushed at end of input, four applied and the duplicate delivery skipped. Pass 2 printed `pass=2 applied=0 skippedDuplicates=5 bad=1 flushes=3 batchSize=2` — the re-run recognised every valid delivery by hash and applied nothing.

The stored lines carried ids `794354201395228672`, `…673`, `…674` and `…676`. The missing `…675` is the duplicate `tx-101` delivery of pass 1: an id was minted for it, the dedup store refused it, and no row was ever stored under it. Totals closed the run: `store size=4`, `total GHS=2000.00`, `total USD=1750.00`.

**Done when** your run shows applied $4$ then $0$, skippedDuplicates $1$ then $5$, $3$ flushes per pass at batch size $2$, the id gap at `…675`, and both totals.

## Seeing the dedup flow
<!-- bite: 95ba72a4-bfd7-4091-8ac0-4ca493d5a2fc -->

The two passes and their SQL twin in one picture. The Java counts are from the runs above; the SQL counts are from the `psql` run in Step 2; the JDBC spellings beside them stay fragments.

![Capstone idempotency flow from the runs: the first pass applies four records and skips one duplicate delivery in three flushes at batch size two including the tail flush, the second pass applies nothing and skips five duplicates, the stored totals are GHS 2000.00 and USD 1750.00, and the SQL verified shape inserted four rows then inserted zero on the conflict-safe rerun while the concatenated attack matched four rows and the prepared lookup matched zero](images/java-capstone-dedup-flow.svg)

## Step 2: the SQL twin of the dedup rule
<!-- bite: 6f693908-0c67-48fc-a4b6-12d356c02ed7 -->

**Step 2** — save as `schema-capstone.sql`. Run it the labelled scratch way: `docker run -d --rm --name javabeast-pg -e POSTGRES_PASSWORD=demo -e POSTGRES_DB=javabeast -p 127.0.0.1:55433:5432 postgres:16-alpine`, wait until `pg_isready` accepts connections, then `docker exec -i javabeast-pg psql -U postgres -d javabeast < schema-capstone.sql`, and remove the container afterwards with `docker rm -f javabeast-pg`. The generated ids and hashes below are the values from Step 1's run. Predict the rerun's report before running: the same four rows, conflict-safe, should insert $0$.

```sql
CREATE TABLE capstone_records (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    generated_id BIGINT NOT NULL UNIQUE,
    source_hash CHAR(64) NOT NULL UNIQUE,
    merchant_id VARCHAR(20) NOT NULL,
    amount DECIMAL(18,2) NOT NULL,
    currency VARCHAR(3) NOT NULL
);
INSERT INTO capstone_records (generated_id, source_hash, merchant_id, amount, currency) VALUES
 (794354201395228672, 'b6595bf1a50695844123faf74817147c56983a53084cc19b5afe50e3cbd649bf', 'merch-1', 1200.00, 'GHS'),
 (794354201395228673, 'a3b0baa074c104e1ac1d642144e476f312741edb8c9abd8266133b9e592fb749', 'merch-1', 800.00, 'GHS'),
 (794354201395228674, 'ed5e9a1cf9944876ca87052173843ba017849ccc833e4f87b522f686ca0f300b', 'merch-2', 1500.00, 'USD'),
 (794354201395228676, '586f020f4943ba6926981a6034ee0ba1a311ddcab7d93c8d10a65e528dd35906', 'merch-2', 250.00, 'USD');
SELECT 'rows=' || COUNT(*) FROM capstone_records;
SELECT currency, COUNT(*), SUM(amount) FROM capstone_records GROUP BY currency ORDER BY currency;
INSERT INTO capstone_records (generated_id, source_hash, merchant_id, amount, currency) VALUES
 (794354201395228672, 'b6595bf1a50695844123faf74817147c56983a53084cc19b5afe50e3cbd649bf', 'merch-1', 1200.00, 'GHS'),
 (794354201395228673, 'a3b0baa074c104e1ac1d642144e476f312741edb8c9abd8266133b9e592fb749', 'merch-1', 800.00, 'GHS'),
 (794354201395228674, 'ed5e9a1cf9944876ca87052173843ba017849ccc833e4f87b522f686ca0f300b', 'merch-2', 1500.00, 'USD'),
 (794354201395228676, '586f020f4943ba6926981a6034ee0ba1a311ddcab7d93c8d10a65e528dd35906', 'merch-2', 250.00, 'USD')
ON CONFLICT (source_hash) DO NOTHING;
SELECT 'after rerun rows=' || COUNT(*) FROM capstone_records;
SELECT 'concat attack rows=' || COUNT(*) FROM capstone_records WHERE merchant_id = 'x' OR '1'='1';
PREPARE lookup(text) AS SELECT id, generated_id FROM capstone_records WHERE merchant_id = $1;
EXECUTE lookup('x'' OR ''1''=''1');
EXECUTE lookup('merch-1');
```

## Step 2: what psql printed
<!-- bite: bb1aaaba-57bb-427d-a37c-72af28f6aeef -->

`CREATE TABLE`, then `INSERT 0 4` and `rows=4`. The grouped sums printed GHS $2$ rows $2000.00$ and USD $2$ rows $1750.00$ — the same totals the Java store computed, now from the table. The conflict-safe rerun reported `INSERT 0 0`, and `after rerun rows=4`: the duplicate rows were recognised by `source_hash` and inserted nothing, the SQL twin of pass 2's applied $0$.

The injection pair closed the run on this table too: the concatenated attack matched $4$ rows, the prepared `EXECUTE` with the identical attack string matched $0$ rows, and the prepared lookup for `merch-1` returned its $2$ rows (identity ids $1$ and $2$). Container removed after the run, as labelled.

**Done when** your run shows `INSERT 0 4`, both grouped sums, `INSERT 0 0` with the row count still $4$, and the $4$-versus-$0$ attack pair.

## The JDBC spelling, as a labelled fragment
<!-- bite: 6bd06b53-3c18-447a-ad2d-b55cbd3ddcfb -->

The programme above stores through maps. The production spelling it stands in for is JDBC — borrow from a pool, bind with `?`, stage a batch, commit, return the connection — and it is a **fragment here, not run**: the bounded cache search found no PostgreSQL driver jar, so no `java.sql` call in this lesson executed against anything.

```java
try (Connection conn = dataSource.getConnection()) {
    conn.setAutoCommit(false);
    PreparedStatement stmt = conn.prepareStatement(
        "INSERT INTO capstone_records (generated_id, source_hash, merchant_id, amount, currency) VALUES (?, ?, ?, ?, ?)");
    for (StoredRecord s : staged) {
        stmt.setLong(1, s.generatedId());
        stmt.setString(2, s.sourceHash());
        stmt.setString(3, s.source().merchantId());
        stmt.setBigDecimal(4, s.source().amount());
        stmt.setString(5, s.source().currency());
        stmt.addBatch();
    }
    stmt.executeBatch();
    conn.commit();
}   // connection returned to the pool here, not destroyed
```

## The JDBC spelling: what was verified and what was not
<!-- bite: 04a76e44-9ca9-4aea-b488-c7ad71eae757 -->

What the SQL run verified is everything underneath those spellings — the table, the unique rules, the conflict-safe rerun, the bound-value attack pair. What it did not verify is any one line above, and the text keeps that label on the fragment every time it appears.

## Step 3: package the jar and build the image
<!-- bite: cc04a5a0-db10-4bab-b5b9-cbf28d37fe59 -->

**Step 3** — save as `Dockerfile` beside `RecordIdCapstone.java`. The builder stage runs the exact commands Step 1 ran locally; the runtime stage reuses the one pulled JDK base for this proof build (the JRE swap is the labelled production line noted underneath).

```dockerfile
FROM eclipse-temurin:21-jdk-alpine AS builder
WORKDIR /app
COPY RecordIdCapstone.java .
RUN javac -Xlint:all -d out RecordIdCapstone.java && jar --create --file app.jar --main-class RecordIdCapstone -C out .

FROM eclipse-temurin:21-jdk-alpine
WORKDIR /app
COPY --from=builder /app/app.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]
```

## Step 3: build and run commands
<!-- bite: 1d7a73db-6a81-4362-afda-30ff329ec43c -->

Build and run, locally first and then in the container. The `--load` flag lands the buildx result in the local image store on this machine; the fixture is mounted read-only into the container at run time.

```bash
javac -Xlint:all -d out RecordIdCapstone.java
jar --create --file app.jar --main-class RecordIdCapstone -C out .
java -jar app.jar orders.csv
docker build --load -t record-id-capstone:local .
docker run --rm -v "$PWD/orders.csv:/app/orders.csv:ro" record-id-capstone:local orders.csv
```

## Step 3: what the jar and the container printed
<!-- bite: 3d898123-721f-49a6-b06d-51fcba3b30e7 -->

`java -jar app.jar orders.csv` printed the identical output to Step 1 — both passes, the four stored lines with the id gap at `…675`, both totals. That is the builder stage's artifact doing locally what the entrypoint does in the image.

The image built as `record-id-capstone:local` at $372$ MB — large precisely because the runtime stage is the JDK base under the one-pull bound, stated rather than hidden — and `docker run --rm` with the mounted fixture printed the same two passes and totals again, exit $0$. The production swap is one line: the second `FROM` becomes `eclipse-temurin:21-jre-alpine`. That line is a labelled fragment (its base image was not pulled under the one-pull bound), and no size or speed claim is made for it here.

The compose stack that would run this app beside Postgres and RabbitMQ, with `pg_data` surviving `down` and falling only to `down -v`, is likewise a labelled fragment in this lesson — printed in Capstone 3's Practice as a writing task rather than run as a stack.

**Done when** your jar prints both passes under `java -jar`, your image builds from the printed Dockerfile, and your container run with the mounted fixture prints the same store size $4$ and totals.

## Your project so far
<!-- bite: 50005d89-14aa-4c1c-9025-2393e252df39 -->

```text
record-id-capstone/
├── orders.csv ← the order fixture: header plus six data rows, printed in Capstone 1 Step 1
├── RecordIngest.java ← the Capstone 1 step programme: stream, parse, name, run there
├── RecordIdCapstone.java ← the assembled programme: ingest, name, stage, dedup-store, run in Step 1
├── schema-capstone.sql ← the SQL twin: table, conflict-safe rerun, injection pair, run in Step 2
├── Dockerfile ← builder and runtime stages for the assembled programme, built in Step 3
└── app.jar ← packaged by javac and jar locally, copied across the stage boundary in Step 3
```

## The Java in this lesson
<!-- bite: 10e1fd00-e9a6-456b-9af4-3e78a635f250 -->

1. **Assembled programme, run**: `RecordIdCapstone` compiled warning-free under `javac -Xlint:all`; pass 1 applied $4$ / skipped $1$ / bad $1$ in $3$ flushes, pass 2 applied $0$ / skipped $5$ / bad $1$, stored ids with the `…675` gap where the refused duplicate was minted, totals GHS $2000.00$ / USD $1750.00$.
2. **SQL shapes, verified not JDBC**: scratch `postgres:16-alpine` via `psql` — `INSERT 0 4`, sums $2000.00$/$1750.00$, conflict-safe rerun `INSERT 0 0` with rows still $4$, concatenated attack $4$ rows vs prepared $0$, container removed after. No PostgreSQL driver jar exists in the bounded cache search, so the JDBC fragment above was not run against any database.
3. **Jar and image, run**: `java -jar` printed Step 1's output identically; one bounded pull of `eclipse-temurin:21-jdk-alpine` succeeded, `docker build --load` built `record-id-capstone:local` ($372$ MB, JDK runtime stage), and `docker run --rm` with the mounted fixture printed the same passes. The JRE runtime swap and the compose stack are labelled fragments.

## Common pitfalls and traps
<!-- bite: 0dc279f5-67e1-456a-9931-6d3bcfee2d52 -->

1. **Checking duplicates in application code only.** A check-then-insert race passes under concurrency; the unique constraint is the guard, the `containsKey` map is its in-memory stand-in.
2. **Dropping the tail flush.** Five valid records at batch size $2$ flush $2, 2$, then a tail $1$ — without the end-of-input flush that record sits staged forever.
3. **Letting a refused duplicate keep its generated id in the store.** The id `…675` was minted and refused; storing it would break the id map's own uniqueness story.
4. **Concatenating SQL in the JDBC spelling.** The $4$-versus-$0$ pair is measured on this lesson's table; bound `?` values are the only spelling the fragment teaches.

## Common pitfalls and traps: continued
<!-- bite: b4b90f2f-5c4b-40eb-8e5f-60ec0c3399f7 -->

5. **Calling the SQL run a JDBC run.** No driver jar, no JDBC execution — the label travels with every claim: SQL-verified, JDBC fragment.
6. **Shipping sources in the runtime image.** Only `app.jar` crosses `COPY --from=builder`; a `COPY . .` into the runtime stage drags the builder's tree into what ships.
7. **Forgetting the container run needs its input mounted.** The image carries the jar, not the fixture; `orders.csv` arrives through the `-v` mount in Step 3's run command.

## Check your understanding
<!-- bite: b5741a2e-9676-4da5-b033-e1f9ecb78354 -->

Try each one before you open the answer.

1. <!-- q: exact id="932eace6" answer="0" -->
   Pass 2 re-reads the whole fixture after pass 1 applied four records. Type how many records pass 2 applies.

   <details><summary>Answer</summary>

   $0$. One step at a time: every valid delivery recomputes a hash pass 1 already stored; the dedup rule refuses each; applied $= \mathbf{0}$ — pass 2 printed `applied=0 skippedDuplicates=5`.

   </details>

2. <!-- q: mcq id="ea49e37e" -->
   Why does the stored id sequence show `…674` then `…676`, with no `…675` row?

   - [ ] The generator skipped a sequence value at random
   - [x] `…675` was minted for the duplicate `tx-101` delivery in pass 1, the dedup store refused it, and refused candidates are never stored
   - [ ] A database sequence gap ate the row

   <details><summary>Answer</summary>

   Minted then refused. The generator assigns sequence values per delivery (`…672`–`…675` in pass 1's five stagings); the duplicate's candidate carried `…675` and an already-seen hash, so `apply` returned false and the next stored record, `tx-104`, kept `…676`.

   </details>

3. <!-- q: gap id="c9b27ac4" answers="on conflict (source_hash) do nothing|on conflict do nothing" -->
   In Postgres, the conflict-safe rerun spelling that inserts $0$ rows for already-stored hashes is ___.

   <details><summary>Answer</summary>

   `ON CONFLICT (source_hash) DO NOTHING`. The run printed `INSERT 0 0` for the four-row rerun and the count stayed $4$ — the SQL twin of pass 2's applied $0$.

   </details>

4. <!-- q: open id="12ad1a93" -->
   A colleague calls Step 2 a "JDBC verification" because the statements are the ones JDBC would send. Correct the label precisely.

   <details><summary>Answer</summary>

   Model answer: Step 2 ran the SQL through `psql` against scratch Postgres — the statements, constraints and counts are verified, and the lesson says SQL-verified every time. No PostgreSQL driver jar exists in the bounded cache search, so no `java.sql` call executed; the borrow-bind-batch-commit programme beside it is a labelled fragment. The data rules are proven; the Java plumbing is not, and the distinction is stated in Where we stopped, The Java in this lesson, and About.

   </details>

5. <!-- q: exact id="0958c2b4" answer="3" -->
   Five valid records are staged in batches of $2$, with a tail flush at end of input. Type the number of flushes in one pass.

   <details><summary>Answer</summary>

   $3$. One step at a time: full stages $= 5 / 2 = 2$ flushes covering $4$ records; the tail holds $5 - 4 = 1$ record and flushes once; total $= 2 + 1 = \mathbf{3}$ — both passes printed `flushes=3`.

   </details>

6. <!-- q: mcq id="dddf4999" -->
   What crosses from the builder stage into the runtime stage in Step 3's Dockerfile?

   - [ ] The source file, the JDK and the compiled classes
   - [x] Only `app.jar`, via `COPY --from=builder /app/app.jar app.jar`
   - [ ] The whole `/app` directory including the build cache

   <details><summary>Answer</summary>

   Only the jar. The builder's sources, JDK and `out/` stay in the discarded stage; the runtime stage receives `app.jar` alone and starts it through the exec-form entrypoint.

   </details>

## Check your understanding: worked problems
<!-- bite: 5223f726-8afd-478e-bb4e-1f07a84cc3bf -->

1. <!-- q: exact id="67996c7e" answer="4" -->
   A rerun inserts four already-stored rows with `ON CONFLICT (source_hash) DO NOTHING`, then a fifth brand-new row the same way. Type how many rows the rerun inserts in total.

   <details><summary>Answer</summary>

   $1$. One step at a time: the four stored hashes conflict and insert $0$; the new hash conflicts with nothing and inserts $1$; total $= 0 + 1 = \mathbf{1}$ — the conflict-safe shape from Step 2, applied to a mixed file.

   </details>

2. <!-- q: exact id="65360e18" answer="7" -->
   Nine valid records stage in batches of $4$ with a tail flush. Type the number of flushes.

   <details><summary>Answer</summary>

   $3$. One step at a time: full stages $= 9 / 4 = 2$ flushes covering $8$ records; tail $= 9 - 8 = 1$ record, one more flush; total $= 2 + 1 = \mathbf{3}$.

   </details>

3. <!-- q: mcq id="aaa5aea7" -->
   On the capstone table, the prepared lookup for merchant `merch-1` returns $2$ rows and the prepared lookup carrying the attack string returns $0$. What does the pair prove?

   - [ ] Prepared statements reject unknown merchants at the network layer
   - [x] A bound value is treated as data: it matches rows literally or not at all, while concatenated text is parsed as SQL syntax
   - [ ] The attack string was malformed SQL and Postgres refused to run it

   <details><summary>Answer</summary>

   Data versus syntax. The identical string matched all $4$ rows concatenated (`'1'='1'` true everywhere) and $0$ rows bound, because the prepared form never parses the value as SQL — Step 2's run on this table.

   </details>

4. <!-- q: open id="d813fa2f" -->
   The built image is $372$ MB and a reviewer calls the packaging a failure. Defend the build honestly, including what you would change next.

   <details><summary>Answer</summary>

   Model answer: the $372$ MB is the stated local-proof tradeoff — the runtime stage reused the one pulled JDK base under the one-pull bound, so the stage boundary (only `app.jar` crosses) is proven while the slim runtime is not. The next change is the labelled one-line swap of the runtime `FROM` to a JRE base, which needs that base image pulled and built before any size claim is made. What is not defensible is claiming the smaller image without running it.

   </details>

## Practice, not just theory
<!-- bite: 97f02927-68bf-4da2-b6a0-0525aa418388 -->

1. Run the assembled programme with batch size $3$ and batch size $5$ (`java -cp out RecordIdCapstone orders.csv 3`), predicting flushes and the stored id gap each time.
2. Write the compose fragment for this stack — app built from the printed Dockerfile, a Postgres service with a named volume, the fixture mounted into the app — with a comment per line naming what survives `down` and what only `down -v` deletes. Leave it labelled a fragment: do not claim a stack you did not run.
3. Re-run Step 2's SQL on your own scratch container with `merch-9` in place of one merchant, and quote your attack-pair counts.

**Done when** both batch-size runs match your predicted flush counts and id gaps, your compose fragment states its survival lines honestly, and your SQL pair prints $4$ against $0$ on your own table.

## Tradeoffs, limits and extensions
<!-- bite: 66cc51f1-1f80-470a-8ee8-0dcb07c70709 -->

Run here: the assembled programme's two passes, the SQL twin including the conflict-safe rerun and the injection pair, the local jar, and a real image build and container run from the one pulled base. Labelled fragments: every `java.sql` spelling (no driver jar in the bounded search — the batch-5 verdict, rechecked this phase), the JRE runtime swap (one-line, not pulled under the one-pull bound), and the compose stack. The tradeoffs are the spine's: the dedup rule buys safe re-runs at the price of a unique index to maintain; conflict-safe inserts buy idempotent SQL at the price of knowing Postgres dialect spellings differ from the projects' MySQL `INSERT IGNORE`; the fat local runtime image buys a proven stage boundary at the price of $372$ MB until the JRE swap is actually built.

## Before moving on
<!-- bite: 82e63915-a8a3-4b7b-9f4c-f836a7156844 -->

The pipeline now stores, recognises its own duplicates in memory and in SQL, and runs packaged — locally and in a container, identically. What remains for a capstone is proof discipline: measure the batching claim instead of repeating it, and test the assembly piece by piece instead of trusting the happy path.

**Next:** [[languages/01-java/06-applied-systems/07-capstone-3-measure-it-and-prove-it|07 — Capstone 3: Measure It and Prove It]] (section 06 — Applied Systems).

## Related
<!-- bite: 1f198d9f-9b88-490d-a974-75d1fc842485 -->

- [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|Capstone 1: Ingest and Name Every Record]] — the fixture and names this stage stores
- [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|Persistence & Data Modeling]] — the key split, bound parameters and pool lifecycle behind the JDBC fragment
- [[languages/01-java/06-applied-systems/04-docker-for-java-apps|Docker for Java Apps]] — the multi-stage shape and descriptor limits Step 3 applies
- [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]] — chunking arithmetic and the load-then-index pattern behind the staging loop

## About this lesson
<!-- bite: ed33ec23-3c59-4912-809e-87801b4a7852 -->

- **Source:** the SIWES record-id pipeline spine, assembled on Capstone 1's contract; persistence shapes from [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|Persistence & Data Modeling]] and packaging shapes from [[languages/01-java/06-applied-systems/04-docker-for-java-apps|Docker for Java Apps]], both applied here to the capstone programme.
- **Run-verified:** `RecordIdCapstone` compiled with `javac -Xlint:all -d out` (no warnings) and run — pass 1 `applied=4 skippedDuplicates=1 bad=1 flushes=3`, pass 2 `applied=0 skippedDuplicates=5 bad=1 flushes=3`, stored ids `…672`, `…673`, `…674`, `…676` (the `…675` minted-and-refused gap), `store size=4`, totals GHS $2000.00$ / USD $1750.00$. SQL via `psql` in a labelled scratch `postgres:16-alpine` container (`docker run -d --rm --name javabeast-pg -e POSTGRES_PASSWORD=demo -e POSTGRES_DB=javabeast -p 127.0.0.1:55433:5432 postgres:16-alpine`, readiness by `pg_isready`, removed after; statements as printed): `INSERT 0 4`, grouped sums $2000.00$/$1750.00$, conflict-safe rerun `INSERT 0 0` with rows still $4$, concatenated attack $4$ rows vs prepared $0$, prepared `merch-1` lookup $2$ rows. Jar: `jar --create --main-class` then `java -jar` printed Step 1's output identically. Docker: the single bounded pull of `eclipse-temurin:21-jdk-alpine` succeeded; `docker build --load -t record-id-capstone:local` built the printed Dockerfile (first build landed in the buildx cache only, `--load` imported it — stated here so the command in Step 3 is the one that worked); `docker run --rm -v orders.csv:/app/orders.csv:ro record-id-capstone:local orders.csv` printed both passes and totals, exit $0$; image $372$ MB; container auto-removed by `--rm`, image removed after its size was recorded. The picture's counts are asserted by `scripts/diagrams/java_course.py` from these runs.
- **Fragments and not run, labelled:** every `java.sql` spelling (borrow, bind, `addBatch`, commit) — bounded search of `~/.gradle/caches/modules-2/files-2.1/` found no `org.postgresql` driver jar this phase, the batch-5 verdict rechecked; the JRE runtime-stage swap (one line, base not pulled under the one-pull bound); the compose stack (a Practice writing task, not a run stack). The SQL is labelled SQL-verified-not-JDBC at every claim.
- **Level:** Advanced (independent assembly with split evidence). **Covers:** the assembled ingest-name-stage-store programme, dedup by source hash in memory and in SQL with a conflict-safe rerun, tail flushing, the injection pair on the capstone table, the labelled JDBC fragment, and multi-stage packaging proven by a real build and container run with the JRE swap and compose honestly fragment-labelled.
