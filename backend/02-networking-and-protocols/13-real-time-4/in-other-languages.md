# Real-time 4 in Other Languages

> **[Advanced]** · A companion to [[backend/02-networking-and-protocols/13-real-time-4/index|Real-time 4: Keeping Connections Alive]], which adds logins on connect, ping-and-pong heartbeats, exponential backoff with jitter, and catch-up-from-a-sequence-number to the WebSocket echo server. The main lesson's lab for this stage is deliberately socket-free — a feed, a heartbeat clock and two arithmetic functions — and every language here follows it: the same delays, the same resume rule, the same dead-connection test, and what changes is **how your language injects the two things a test must control — the clock and the random number — because backoff and heartbeat code that reads the wall clock directly cannot be checked deterministically**.

## Before you start

You can already:

- Read a WebSocket frame, answer a ping with a pong, and close with a code → [[backend/02-networking-and-protocols/13-real-time-4/index|the main lesson]] builds on [[backend/02-networking-and-protocols/12-real-time-3/index|Real-time 3]].
- Say how a login token normally travels, and why putting one in a Uniform Resource Locator (URL) is a leak → [[backend/07-auth/01-authentication-1/index|Authentication Flows]] helps.
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Write exponential backoff with full jitter in your language, with the random source injectable.
2. Keep a numbered event feed that answers "what did I miss?" or honestly says "too old — reload the snapshot".
3. Test a half-open connection with an injected clock instead of sleeping through timeouts.

## Think of it like this

The class monitor hands out news by walkie-talkie. Before anyone hears news they give their name and the monitor checks the class list (the login on connect). Every half minute the monitor says "still there?" and expects "yes" back; a walkie-talkie that misses two answers is switched off (the heartbeat). The news is numbered, so when Bayo comes back he says "the last one I heard was number 41" and the monitor repeats 42 and 43 (resume). And when the battery dies and every screen tries to reconnect at once, nobody presses the button at the same second (jitter).

**Where the analogy stops working.** The monitor cannot keep every number forever. If Bayo was gone all day, the honest answer is "too much has happened — start again from the full list", and the screen reloads its snapshot of open orders and carries on from the current number. Numbered news makes the short absence cheap; it does not make the long absence free.

## 1. The same three pieces, different injection

| Piece | TypeScript — Node (main lesson) | Python | Go | Java | Rust | C# |
|---|---|---|---|---|---|---|
| Backoff | `backoffDelay(attempt)` — `min(cap, base * 2 ** (attempt - 1))` | same arithmetic, milliseconds in, milliseconds out | same, `int` milliseconds | same, `long` milliseconds | same, `i64` milliseconds | same, `int` milliseconds |
| Jitter | `withJitter(delay, random = Math.random)` — the random function is a parameter | a callable parameter, defaulting to `random.random` in real code | a `float64` in `[0, 1)` passed in, or a `func() float64` field | a `DoubleSupplier` parameter | an injected `f64` value — the standard library has no random generator | a `Func<double>` parameter, `Random.Shared` in real code |
| Feed and heartbeat | classes holding arrays and a `lastPong` timestamp | classes holding lists and an `int` timestamp | structs with methods, `[]Event` kept | nested classes, `List<Event>` kept | structs with `Vec<Event>`, `Result` for the too-old case | classes, `List<Event>`, `null` for too-old |

Three ideas are identical in every language because the lesson fixes them. Backoff doubles from the base and stops at the cap: with a one-second base and a 30-second cap the delays for attempts 1 to 7 are 1, 2, 4, 8, 16, 30, 30 seconds, from $\text{delay}(n) = \min(30,\ 1 \times 2^{\,n-1})$ seconds. Jitter is *full*: wait a uniformly random time between zero and that delay, so a thousand screens that dropped together arrive spread across the second instead of in one herd — the thundering herd the main lesson pictures. And the feed's `since` answer has exactly two shapes: the events after the client's last sequence number, or "too old", meaning some of them have already been forgotten and the client must reload the snapshot (subscribe first, fetch the snapshot second, drop events already in it — fetch first and an order paid in between is lost to both).

What genuinely changes is the testability plumbing. The main lesson's TypeScript takes the random function as a parameter and passes timestamps in as numbers, and that is the whole trick: no example below calls a real clock or a real random generator, so every run prints the same lines. In Rust the injection is not a style choice — the standard library ships no random number generator at all (that lives in the `rand` crate), so a value must arrive from outside. Go code in production passes `rand.Float64`; Java passes a `DoubleSupplier` wrapping `ThreadLocalRandom`; C# passes a `Func<double>` wrapping `Random.Shared`. Errors follow the usual split too: Go returns a boolean alongside the events, Java returns an `Optional`, Rust a `Result`, and C# a `null` list — four spellings of the same second answer, "too old".

One thing none of these examples does is sleep. The delays printed are the *values* the reconnect loop would wait on — in real code a timer (`setTimeout` in the browser, `time.Sleep` or a timer channel in Go, `Thread.sleep` in Java, `tokio::time::sleep` in Rust, `Task.Delay` in C#) — and the heartbeat timestamps are numbers a test chose. That is deliberate: a companion that really waited 30 seconds would prove nothing the arithmetic does not, and would hang the checking run.

## Terms used in this lesson

1. **Heartbeat**: This is a regular small message, here a WebSocket ping that must get a pong, used to prove a connection is still alive.
2. **Half-open connection**: This is a connection one side believes is open but the other has lost, for example when a phone drops signal without sending a close frame. Only a heartbeat or a timeout finds it.
3. **Exponential backoff**: This is waiting longer after each failed attempt — 1 s, 2 s, 4 s, 8 s, up to a cap — instead of retrying at a fixed rate.
4. **Jitter**: This is adding randomness to each wait, here uniformly between zero and the backoff delay, so many clients do not retry at the same instant.
5. **Thundering herd**: This is many clients hitting a server at the same moment, such as every screen reconnecting the second a restarted server returns.
6. **Sequence number**: This is an increasing number stamped on every event, so a reconnecting client can say exactly where it got to.
7. **Snapshot**: This is the full current state — all open orders right now — as opposed to the stream of changes since some number.
8. **Draining**: This is a shutting-down server asking its clients to reconnect elsewhere, with close code 1001 spread over a minute, before it exits, instead of cutting them all off at once.

## 2. Python

Everything is a small class or function with the uncontrolled inputs passed in. `with_jitter` takes a callable because that is what the main lesson's parameter becomes in Python, and the example passes `lambda: 0.5` so the printed delay is exact; production code passes `random.random`. The feed keeps its events in a list and drops the oldest when the cap is passed — `pop(0)` on a list is fine at these sizes and is the honest shape of the lesson's ring. The heartbeat is two integers: the last pong time and the timeout.

Save as `main.py`, run with `python3 main.py`:

```python
def backoff_delay(attempt: int, base_ms: int = 1000, cap_ms: int = 30_000) -> int:
    return min(cap_ms, base_ms * 2 ** (attempt - 1))


def with_jitter(delay_ms: int, random_fn) -> int:
    return int(random_fn() * delay_ms)  # full jitter: uniform in [0, delay)


class OrderFeed:
    def __init__(self, keep: int = 1000):
        self.events = []  # list of (seq, data)
        self.next_seq = 1
        self.keep = keep

    def publish(self, data: str):
        event = (self.next_seq, data)
        self.next_seq += 1
        self.events.append(event)
        if len(self.events) > self.keep:
            self.events.pop(0)
        return event

    def since(self, seq: int):
        oldest = self.events[0][0] if self.events else self.next_seq
        if seq < oldest - 1:
            return "too-old"  # some missed events are already forgotten: reload the snapshot
        return [event for event in self.events if event[0] > seq]


class Heartbeat:
    def __init__(self, now_ms: int, timeout_ms: int = 30_000):
        self.last_pong = now_ms
        self.timeout_ms = timeout_ms

    def pong(self, now_ms: int) -> None:
        self.last_pong = now_ms

    def is_dead(self, now_ms: int) -> bool:
        return now_ms - self.last_pong > self.timeout_ms


def main() -> None:
    delays = [backoff_delay(attempt) // 1000 for attempt in range(1, 8)]
    assert delays == [1, 2, 4, 8, 16, 30, 30], delays
    print("backoff seconds: " + " ".join(str(d) for d in delays))

    jittered = with_jitter(8000, lambda: 0.5)
    assert jittered == 4000, jittered
    print(f"jitter ms: {jittered} for delay 8000 at random 0.5")

    feed = OrderFeed()
    for order in ("order 40 paid", "order 41 paid", "order 42 paid"):
        feed.publish(order)
    missed = feed.since(1)
    assert missed == [(2, "order 41 paid"), (3, "order 42 paid")], missed
    print("catch-up since 1: " + ", ".join(data for _seq, data in missed))

    short = OrderFeed(keep=2)
    for i in range(1, 6):
        short.publish(f"event {i}")  # only events 4 and 5 survive
    assert short.since(1) == "too-old"
    assert [seq for seq, _data in short.since(3)] == [4, 5]
    print("too-old: since 1 after keeping last 2 of 5")

    heartbeat = Heartbeat(0)
    assert not heartbeat.is_dead(25_000)
    heartbeat.pong(25_000)
    assert not heartbeat.is_dead(50_000)
    assert heartbeat.is_dead(56_000)
    print("heartbeat: alive at 50000, dead at 56000")
    print("ok: backoff, jitter, catch-up and heartbeat checked")


if __name__ == "__main__":
    main()
```

```text
backoff seconds: 1 2 4 8 16 30 30
jitter ms: 4000 for delay 8000 at random 0.5
catch-up since 1: order 41 paid, order 42 paid
too-old: since 1 after keeping last 2 of 5
heartbeat: alive at 50000, dead at 56000
ok: backoff, jitter, catch-up and heartbeat checked
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. The `lambda: 0.5` stands in for `random.random`; both the delay sequence and the two `since` answers are the same values the main lesson's lab asserts.

## 3. Go

The idiomatic Go shapes are all here: a struct with methods for the feed, a `(result, ok)` pair of returns for the too-old case instead of a union type, and the random value passed in as a plain `float64` by the caller — production code supplies `rand.Float64` from `math/rand/v2`, tests supply 0.5. Timestamps are `int64` milliseconds since the epoch in real code (`time.Now().UnixMilli()`); here they are the small integers the lesson's lab uses, so the dead-connection boundary is visible to the digit.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"fmt"
	"log"
	"strings"
)

func backoffDelay(attempt int) int {
	delay := 1000 << (attempt - 1) // 1000 * 2^(attempt-1), in milliseconds
	if delay > 30_000 {
		delay = 30_000
	}
	return delay
}

func withJitter(delayMs int, random01 float64) int {
	return int(random01 * float64(delayMs)) // full jitter: uniform in [0, delay)
}

type Event struct {
	Seq  int
	Data string
}

type OrderFeed struct {
	events  []Event
	nextSeq int
	keep    int
}

func NewOrderFeed(keep int) *OrderFeed {
	return &OrderFeed{nextSeq: 1, keep: keep}
}

func (f *OrderFeed) Publish(data string) Event {
	event := Event{Seq: f.nextSeq, Data: data}
	f.nextSeq++
	f.events = append(f.events, event)
	if len(f.events) > f.keep {
		f.events = f.events[1:]
	}
	return event
}

// Since returns the events after seq, or tooOld=true when some of them
// have already been forgotten: then the client reloads the snapshot.
func (f *OrderFeed) Since(seq int) (missed []Event, tooOld bool) {
	oldest := f.nextSeq
	if len(f.events) > 0 {
		oldest = f.events[0].Seq
	}
	if seq < oldest-1 {
		return nil, true
	}
	for _, event := range f.events {
		if event.Seq > seq {
			missed = append(missed, event)
		}
	}
	return missed, false
}

type Heartbeat struct {
	lastPong  int64
	timeoutMs int64
}

func (h *Heartbeat) Pong(nowMs int64) { h.lastPong = nowMs }
func (h *Heartbeat) IsDead(nowMs int64) bool {
	return nowMs-h.lastPong > h.timeoutMs
}

func main() {
	var delays []string
	for attempt := 1; attempt <= 7; attempt++ {
		delays = append(delays, fmt.Sprint(backoffDelay(attempt)/1000))
	}
	if got := strings.Join(delays, " "); got != "1 2 4 8 16 30 30" {
		log.Fatalf("delays = %q", got)
	}
	fmt.Println("backoff seconds: " + strings.Join(delays, " "))

	jittered := withJitter(8000, 0.5)
	if jittered != 4000 {
		log.Fatalf("jittered = %d, want 4000", jittered)
	}
	fmt.Printf("jitter ms: %d for delay 8000 at random 0.5\n", jittered)

	feed := NewOrderFeed(1000)
	for _, order := range []string{"order 40 paid", "order 41 paid", "order 42 paid"} {
		feed.Publish(order)
	}
	missed, tooOld := feed.Since(1)
	if tooOld || len(missed) != 2 || missed[0].Data != "order 41 paid" || missed[1].Data != "order 42 paid" {
		log.Fatalf("catch-up = (%v, %v)", missed, tooOld)
	}
	texts := []string{missed[0].Data, missed[1].Data}
	fmt.Println("catch-up since 1: " + strings.Join(texts, ", "))

	short := NewOrderFeed(2)
	for i := 1; i <= 5; i++ {
		short.Publish(fmt.Sprintf("event %d", i)) // only events 4 and 5 survive
	}
	if _, tooOld := short.Since(1); !tooOld {
		log.Fatal("since(1) on a 2-event feed should be too-old")
	}
	kept, tooOld := short.Since(3)
	if tooOld || len(kept) != 2 || kept[0].Seq != 4 || kept[1].Seq != 5 {
		log.Fatalf("kept = (%v, %v)", kept, tooOld)
	}
	fmt.Println("too-old: since 1 after keeping last 2 of 5")

	heartbeat := &Heartbeat{lastPong: 0, timeoutMs: 30_000}
	if heartbeat.IsDead(25_000) {
		log.Fatal("dead at 25000 before any pong should be false")
	}
	heartbeat.Pong(25_000)
	if heartbeat.IsDead(50_000) || !heartbeat.IsDead(56_000) {
		log.Fatal("heartbeat boundary wrong: alive at 50000, dead at 56000 expected")
	}
	fmt.Println("heartbeat: alive at 50000, dead at 56000")
	fmt.Println("ok: backoff, jitter, catch-up and heartbeat checked")
}
```

```text
backoff seconds: 1 2 4 8 16 30 30
jitter ms: 4000 for delay 8000 at random 0.5
catch-up since 1: order 41 paid, order 42 paid
too-old: since 1 after keeping last 2 of 5
heartbeat: alive at 50000, dead at 56000
ok: backoff, jitter, catch-up and heartbeat checked
```

**Verified here:** `go run main.go` — checked with Go 1.26.10. `1000 << (attempt - 1)` is the doubling written as a shift; the cap check after it is what stops attempts 6 and 7 at 30 seconds instead of 32 and 64.

## 4. Java

Java spells the lesson's two-answer `since` as an `Optional`: present means "here is everything after your number", empty means too old, reload the snapshot. The random source arrives as a `DoubleSupplier` — production passes `ThreadLocalRandom.current()::nextDouble`, tests pass `() -> 0.5`. Events are a `record`, the feed is a nested class in the same file, and the heartbeat takes `long` millisecond timestamps because `System.currentTimeMillis()` returns `long` — this example passes the small integers the lab uses, so the boundary stays readable.

Save as `KeepAlive.java`, run with `javac KeepAlive.java && java KeepAlive`:

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.function.DoubleSupplier;
import java.util.stream.Collectors;

public final class KeepAlive {
    record Event(int seq, String data) {
    }

    static final class OrderFeed {
        private final List<Event> events = new ArrayList<>();
        private int nextSeq = 1;
        private final int keep;

        OrderFeed(int keep) {
            this.keep = keep;
        }

        Event publish(String data) {
            Event event = new Event(nextSeq++, data);
            events.add(event);
            if (events.size() > keep) {
                events.remove(0);
            }
            return event;
        }

        // Empty means too old: some missed events are already forgotten,
        // so the client reloads the snapshot instead of catching up.
        Optional<List<Event>> since(int seq) {
            int oldest = events.isEmpty() ? nextSeq : events.get(0).seq();
            if (seq < oldest - 1) {
                return Optional.empty();
            }
            return Optional.of(events.stream()
                    .filter(e -> e.seq() > seq)
                    .collect(Collectors.toList()));
        }
    }

    static final class Heartbeat {
        private long lastPong;
        private final long timeoutMs;

        Heartbeat(long nowMs, long timeoutMs) {
            this.lastPong = nowMs;
            this.timeoutMs = timeoutMs;
        }

        void pong(long nowMs) {
            lastPong = nowMs;
        }

        boolean isDead(long nowMs) {
            return nowMs - lastPong > timeoutMs;
        }
    }

    static long backoffDelay(int attempt) {
        return Math.min(30_000L, 1000L << (attempt - 1));
    }

    static long withJitter(long delayMs, DoubleSupplier random01) {
        return (long) (random01.getAsDouble() * delayMs);
    }

    public static void main(String[] args) {
        List<String> delays = new ArrayList<>();
        for (int attempt = 1; attempt <= 7; attempt++) {
            delays.add(Long.toString(backoffDelay(attempt) / 1000));
        }
        if (!String.join(" ", delays).equals("1 2 4 8 16 30 30")) {
            throw new AssertionError(delays);
        }
        System.out.println("backoff seconds: " + String.join(" ", delays));

        long jittered = withJitter(8000, () -> 0.5);
        if (jittered != 4000) {
            throw new AssertionError(jittered);
        }
        System.out.println("jitter ms: " + jittered + " for delay 8000 at random 0.5");

        OrderFeed feed = new OrderFeed(1000);
        for (String order : new String[] {"order 40 paid", "order 41 paid", "order 42 paid"}) {
            feed.publish(order);
        }
        List<Event> missed = feed.since(1).orElseThrow();
        if (missed.size() != 2 || !missed.get(0).data().equals("order 41 paid")
                || !missed.get(1).data().equals("order 42 paid")) {
            throw new AssertionError(missed);
        }
        System.out.println("catch-up since 1: " + missed.stream()
                .map(Event::data).collect(Collectors.joining(", ")));

        OrderFeed shortFeed = new OrderFeed(2);
        for (int i = 1; i <= 5; i++) {
            shortFeed.publish("event " + i); // only events 4 and 5 survive
        }
        if (shortFeed.since(1).isPresent()) {
            throw new AssertionError("since(1) on a 2-event feed should be too old");
        }
        List<Event> kept = shortFeed.since(3).orElseThrow();
        if (kept.size() != 2 || kept.get(0).seq() != 4 || kept.get(1).seq() != 5) {
            throw new AssertionError(kept);
        }
        System.out.println("too-old: since 1 after keeping last 2 of 5");

        Heartbeat heartbeat = new Heartbeat(0, 30_000);
        if (heartbeat.isDead(25_000)) {
            throw new AssertionError("dead at 25000 before any pong should be false");
        }
        heartbeat.pong(25_000);
        if (heartbeat.isDead(50_000) || !heartbeat.isDead(56_000)) {
            throw new AssertionError("heartbeat boundary wrong");
        }
        System.out.println("heartbeat: alive at 50000, dead at 56000");
        System.out.println("ok: backoff, jitter, catch-up and heartbeat checked");
    }
}
```

```text
backoff seconds: 1 2 4 8 16 30 30
jitter ms: 4000 for delay 8000 at random 0.5
catch-up since 1: order 41 paid, order 42 paid
too-old: since 1 after keeping last 2 of 5
heartbeat: alive at 50000, dead at 56000
ok: backoff, jitter, catch-up and heartbeat checked
```

**Verified here:** `javac KeepAlive.java && java KeepAlive` — checked with Java 21.0.13. The `Optional` is the one place Java's spelling is longer than the TypeScript union it replaces; `orElseThrow()` at the call site is what turns "too old" back into a value the caller must handle.

## 5. Rust

Rust has no random generator in the standard library — that is the `rand` crate's job — so `with_jitter` takes the random value as a plain `f64` parameter; a caller with the crate passes `rand::random::<f64>()`, a test passes 0.5. The feed's two answers are a `Result`: `Ok(events)` for catch-up, `Err(TooOld)` when the client's number has been forgotten, which is the Rust spelling of the lesson's union. Ownership does the housekeeping: the feed owns its `Vec<Event>`, dropping the oldest is `remove(0)` on the vector, and there is no garbage collector or reference count in sight. Timestamps are `i64` milliseconds, matching the values the lab passes in.

Save as `main.rs`, run with `rustc main.rs -o main && ./main`:

```rust
#[derive(Clone, Debug)]
struct Event {
    seq: i64,
    data: String,
}

#[derive(Debug)]
struct TooOld;

struct OrderFeed {
    events: Vec<Event>,
    next_seq: i64,
    keep: usize,
}

impl OrderFeed {
    fn new(keep: usize) -> Self {
        OrderFeed {
            events: Vec::new(),
            next_seq: 1,
            keep,
        }
    }

    fn publish(&mut self, data: &str) -> Event {
        let event = Event {
            seq: self.next_seq,
            data: data.to_string(),
        };
        self.next_seq += 1;
        self.events.push(event.clone());
        if self.events.len() > self.keep {
            self.events.remove(0);
        }
        event
    }

    // Err(TooOld) means some missed events are already forgotten:
    // the client reloads the snapshot instead of catching up.
    fn since(&self, seq: i64) -> Result<Vec<Event>, TooOld> {
        let oldest = self.events.first().map(|e| e.seq).unwrap_or(self.next_seq);
        if seq < oldest - 1 {
            return Err(TooOld);
        }
        Ok(self
            .events
            .iter()
            .filter(|e| e.seq > seq)
            .cloned()
            .collect())
    }
}

struct Heartbeat {
    last_pong: i64,
    timeout_ms: i64,
}

impl Heartbeat {
    fn new(now_ms: i64, timeout_ms: i64) -> Self {
        Heartbeat {
            last_pong: now_ms,
            timeout_ms,
        }
    }

    fn pong(&mut self, now_ms: i64) {
        self.last_pong = now_ms;
    }

    fn is_dead(&self, now_ms: i64) -> bool {
        now_ms - self.last_pong > self.timeout_ms
    }
}

fn backoff_delay(attempt: i64) -> i64 {
    std::cmp::min(30_000, 1000 << (attempt - 1))
}

fn with_jitter(delay_ms: i64, random01: f64) -> i64 {
    (random01 * delay_ms as f64) as i64 // full jitter: uniform in [0, delay)
}

fn main() {
    let delays: Vec<String> = (1..=7).map(|a| (backoff_delay(a) / 1000).to_string()).collect();
    let joined = delays.join(" ");
    assert_eq!(joined, "1 2 4 8 16 30 30");
    println!("backoff seconds: {joined}");

    let jittered = with_jitter(8000, 0.5);
    assert_eq!(jittered, 4000);
    println!("jitter ms: {jittered} for delay 8000 at random 0.5");

    let mut feed = OrderFeed::new(1000);
    for order in ["order 40 paid", "order 41 paid", "order 42 paid"] {
        feed.publish(order);
    }
    let missed = feed.since(1).expect("catch-up inside the kept window");
    assert_eq!(missed.len(), 2);
    let texts: Vec<&str> = missed.iter().map(|e| e.data.as_str()).collect();
    assert_eq!(texts, vec!["order 41 paid", "order 42 paid"]);
    println!("catch-up since 1: {}", texts.join(", "));

    let mut short = OrderFeed::new(2);
    for i in 1..=5 {
        short.publish(&format!("event {i}")); // only events 4 and 5 survive
    }
    assert!(short.since(1).is_err());
    let kept = short.since(3).expect("events 4 and 5 are kept");
    assert_eq!(kept.iter().map(|e| e.seq).collect::<Vec<i64>>(), vec![4, 5]);
    println!("too-old: since 1 after keeping last 2 of 5");

    let mut heartbeat = Heartbeat::new(0, 30_000);
    assert!(!heartbeat.is_dead(25_000));
    heartbeat.pong(25_000);
    assert!(!heartbeat.is_dead(50_000));
    assert!(heartbeat.is_dead(56_000));
    println!("heartbeat: alive at 50000, dead at 56000");
    println!("ok: backoff, jitter, catch-up and heartbeat checked");
}
```

```text
backoff seconds: 1 2 4 8 16 30 30
jitter ms: 4000 for delay 8000 at random 0.5
catch-up since 1: order 41 paid, order 42 paid
too-old: since 1 after keeping last 2 of 5
heartbeat: alive at 50000, dead at 56000
ok: backoff, jitter, catch-up and heartbeat checked
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0. No crate is involved: the injected `f64` is exactly where a `rand` call would sit in production code, and the compiler checks the `Vec` bounds the C-shaped version of this feed would leave to discipline.

## 6. C#

The random source arrives as a `Func<double>` — production passes `Random.Shared.NextDouble`, tests pass `() => 0.5` — which is the closest spelling to the main lesson's parameterised `Math.random`. The feed's too-old answer is a `null` list, the heartbeat takes `long` millisecond timestamps (`DateTimeOffset.UtcNow.ToUnixTimeMilliseconds()` in real code), and events are a positional `record`. The example is synchronous and in-memory because the lesson's lab is; a real server would drive the heartbeat check from a `PeriodicTimer` and the reconnect wait from `Task.Delay`.

Save as `Program.cs` (any modern .NET project: `dotnet new console`, replace its `Program.cs`, then `dotnet run`):

```csharp
using System;
using System.Collections.Generic;
using System.Linq;

static class Program
{
    sealed record Event(int Seq, string Data);

    sealed class OrderFeed
    {
        readonly List<Event> events = new();
        int nextSeq = 1;
        readonly int keep;

        public OrderFeed(int keep)
        {
            this.keep = keep;
        }

        public Event Publish(string data)
        {
            var ev = new Event(nextSeq++, data);
            events.Add(ev);
            if (events.Count > keep) events.RemoveAt(0);
            return ev;
        }

        // Null means too old: some missed events are already forgotten,
        // so the client reloads the snapshot instead of catching up.
        public List<Event> Since(int seq)
        {
            int oldest = events.Count > 0 ? events[0].Seq : nextSeq;
            if (seq < oldest - 1) return null;
            return events.Where(e => e.Seq > seq).ToList();
        }
    }

    sealed class Heartbeat
    {
        long lastPong;
        readonly long timeoutMs;

        public Heartbeat(long nowMs, long timeoutMs)
        {
            lastPong = nowMs;
            this.timeoutMs = timeoutMs;
        }

        public void Pong(long nowMs) => lastPong = nowMs;
        public bool IsDead(long nowMs) => nowMs - lastPong > timeoutMs;
    }

    static long BackoffDelay(int attempt)
    {
        long delay = 1000L << (attempt - 1);
        return Math.Min(30_000L, delay);
    }

    static long WithJitter(long delayMs, Func<double> random01)
    {
        return (long)(random01() * delayMs); // full jitter: uniform in [0, delay)
    }

    static void Main()
    {
        var delays = new List<string>();
        for (int attempt = 1; attempt <= 7; attempt++)
        {
            delays.Add((BackoffDelay(attempt) / 1000).ToString());
        }
        if (string.Join(" ", delays) != "1 2 4 8 16 30 30")
            throw new Exception($"delays = {string.Join(" ", delays)}");
        Console.WriteLine("backoff seconds: " + string.Join(" ", delays));

        long jittered = WithJitter(8000, () => 0.5);
        if (jittered != 4000) throw new Exception($"jittered = {jittered}");
        Console.WriteLine($"jitter ms: {jittered} for delay 8000 at random 0.5");

        var feed = new OrderFeed(1000);
        foreach (string order in new[] { "order 40 paid", "order 41 paid", "order 42 paid" })
        {
            feed.Publish(order);
        }
        List<Event> missed = feed.Since(1);
        if (missed == null || missed.Count != 2
            || missed[0].Data != "order 41 paid" || missed[1].Data != "order 42 paid")
            throw new Exception("catch-up mismatch");
        Console.WriteLine("catch-up since 1: " + string.Join(", ", missed.Select(e => e.Data)));

        var shortFeed = new OrderFeed(2);
        for (int i = 1; i <= 5; i++)
        {
            shortFeed.Publish($"event {i}"); // only events 4 and 5 survive
        }
        if (shortFeed.Since(1) != null)
            throw new Exception("since(1) on a 2-event feed should be too old");
        List<Event> kept = shortFeed.Since(3);
        if (kept == null || kept.Count != 2 || kept[0].Seq != 4 || kept[1].Seq != 5)
            throw new Exception("kept mismatch");
        Console.WriteLine("too-old: since 1 after keeping last 2 of 5");

        var heartbeat = new Heartbeat(0, 30_000);
        if (heartbeat.IsDead(25_000))
            throw new Exception("dead at 25000 before any pong should be false");
        heartbeat.Pong(25_000);
        if (heartbeat.IsDead(50_000) || !heartbeat.IsDead(56_000))
            throw new Exception("heartbeat boundary wrong");
        Console.WriteLine("heartbeat: alive at 50000, dead at 56000");
        Console.WriteLine("ok: backoff, jitter, catch-up and heartbeat checked");
    }
}
```

```text
backoff seconds: 1 2 4 8 16 30 30
jitter ms: 4000 for delay 8000 at random 0.5
catch-up since 1: order 41 paid, order 42 paid
too-old: since 1 after keeping last 2 of 5
heartbeat: alive at 50000, dead at 56000
ok: backoff, jitter, catch-up and heartbeat checked
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. Its Python, Go, Java and Rust twins above produce exactly those six lines.

## Why there is no C section

The lesson's own new work in this stage is not socket framing — that was the previous lesson, where C belongs — it is three pieces of connection-lifecycle logic: a delay formula, a numbered feed with a forgetting limit, and a heartbeat deadline. The main lesson's lab writes all three as pure classes with the clock and the random source passed in, and a C version would keep that shape only by hand-building the feed's queue, the timer bookkeeping and the event struct — a data-structures exercise wearing a heartbeat costume, with no socket call in it to teach. In real C servers this logic lives inside an event-loop library (the socket reading and the timers arrive together), so there is no standard-library C story to tell here. C is left out deliberately; it returns nowhere in this batch, because the remaining lesson's mechanism is a shared channel between servers, not bytes on a socket either.

## Check your understanding

1. Backoff starts at 2 seconds, doubles each attempt, and is capped at 60. How many seconds is the delay before attempt 4?
2. Why does reconnect need jitter on top of backoff — what breaks with backoff alone?
3. A screen reconnects after a short drop. In what order should it subscribe, fetch its snapshot, and treat events that arrive from both?
4. To find half-open connections, what does the server send periodically, and what answer — or silence — decides a connection is dead?
5. Why must a WebSocket client never put the user's normal access token in the connection URL, and what can it use instead?

<details>
<summary>Answers — after your attempt</summary>

1. 16 seconds. The delays are 2, 4, 8, then 16 — the fourth attempt waits $2 \times 2^{3}$ — and the cap only bites later, at attempts 6 and 7.
2. Backoff alone keeps a crowd in lockstep: a thousand screens that dropped together all wait exactly 1 second and reconnect in the same instant, knocking the restarting server over again. Full jitter spreads those retries uniformly across the delay window, roughly a hundred per tenth of it.
3. Subscribe first, then fetch the snapshot, then drop any event already in the snapshot. Fetch first and subscribe second, and an order paid in between appears in neither and is lost.
4. The server sends a ping frame on a timer (30 seconds in the lesson). A pong resets the deadline; no pong — indeed, nothing at all — for longer than the timeout means the connection is half-open dead and should be closed and forgotten.
5. URLs are written into proxy and server access logs, browser history and monitoring tools, so a long-lived token there leaks and cannot be revoked by logging out. Instead: rely on the session cookie with an `Origin` check, fetch a one-use ticket valid for a few seconds with the real token over a normal request and put only the ticket in the URL, or send the token as the first message after connecting and close with code 1008 if it does not arrive in time.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild the three pieces from memory — backoff with injected randomness, a feed that keeps only its last `keep` events, and a heartbeat driven by timestamps you pass in — then run the boundary cases: `since` exactly at the oldest kept event, `since` one past the forgetting line, and a pong arriving just inside and just outside the timeout.

**Done when:** your delays print `1 2 4 8 16 30 30` seconds, your catch-up returns exactly the missed events and nothing older, your too-old case fires precisely when the window has moved past the client, and your heartbeat flips from alive to dead between the two timestamps you chose — all without the program sleeping or reading a real clock.

## Before moving on

You can keep a connection alive on paper and in code: login once, heartbeat always, reconnect with spread-out retries, and catch up by number or reload honestly.

**Recap.** Long-lived connections fail half-open, so the server pings and times out the silent, the client retries with delays that double to a cap and jitter spread across the whole window, and every event carries a sequence number so a brief absence costs a short replay. Past the kept window the answer is not silence but "too old" — subscribe, snapshot, carry on. Close codes tell clients whether reconnecting is sensible, and draining spreads a deploy's reconnects instead of dumping them.

**Next.** Back to the course: [[backend/02-networking-and-protocols/14-real-time-5/index|Real-time 5: Scaling WebSockets Across Servers]] — and its companion in other languages is [[backend/02-networking-and-protocols/14-real-time-5/in-other-languages|Real-time 5 in Other Languages]], written.

## Related

- [[backend/02-networking-and-protocols/13-real-time-4/index|Real-time 4]] — the main lesson
- [[backend/02-networking-and-protocols/14-real-time-5/in-other-languages|Real-time 5 in Other Languages]] — sharing these events between servers
- [[backend/03-api-engineering/08-idempotency-and-retries-1/index|Idempotency and Retries]] — backoff and jitter for ordinary requests
- [[backend/07-auth/01-authentication-1/index|Authentication Flows]] — sessions and tokens
