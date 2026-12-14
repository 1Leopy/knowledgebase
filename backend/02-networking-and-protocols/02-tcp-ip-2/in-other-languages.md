# TCP/IP 2 in Other Languages

> **[Beginner→Intermediate]** · A companion to [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2: byte streams, timeouts and connection limits]], which fixes its naive TypeScript server with a hand-written line buffer. In most languages here the standard library already *is* that line buffer — `bufio`, `makefile`, `BufferedReader`, `BufReader`, `StreamReader` — and what changes is **what those readers let you forget: the newline is handled for you, the length cap and the idle timeout usually are not**.

## Before you start

You can already:

- Explain why one `data` event is not one message, and fix it with framing → [[backend/02-networking-and-protocols/02-tcp-ip-2/index|the main lesson]].
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Turn a byte stream back into lines with your language's buffered reader.
2. Put an idle timeout and a maximum line length on a connection, and say which of the two your reader does *not* give you.
3. Say where a connection cap lives in your language, even though the examples serve one connection.

## Think of it like this

Think of a garden hose filling a bucket. You poured in two buckets' worth of water, but the bucket only shows a rising level: nothing marks where the first bucket ended. TCP is the hose. *Framing* — the newline here — is you dipping a marked stick in and only scooping when the water touches the mark; whatever is below the mark stays for next time. That leftover is the whole of the main lesson's `LineBuffer`, and every buffered reader in §2 to §7 is that stick, pre-built.

**Where the analogy stops working.** A bucket has a fixed size, so water below the stick is bounded. A byte stream has none: a client who never sends the newline mark grows your buffer without limit, which is why the length cap in the main lesson is not optional, whoever wrote the reader.

## 1. What the standard library gives you, and what it does not

| Language | Framing reader | Idle timeout | Length cap |
|---|---|---|---|
| TypeScript — Node | your `LineBuffer` (main lesson) | `socket.setTimeout(ms)` | your `maxLine` check |
| Python | `sock.makefile("rb")`, iterate lines | `sock.settimeout(30)` | check `len(line)` after reading — or `readline(limit)` |
| Go | `bufio.Reader.ReadString('\n')`, or `bufio.Scanner` | `conn.SetReadDeadline(...)` | check `len(line)`; `Scanner.Buffer` caps its token instead |
| Java | `BufferedReader.readLine()` | `socket.setSoTimeout(30_000)` | check `line.length()` after reading |
| Rust | `BufReader::read_line` | `stream.set_read_timeout(Some(...))` | check `line.len()` after reading; `read_line` itself is unbounded |
| C | your buffer and `strchr` for `'\n'` | `SO_RCVTIMEO` socket option | your check, before the buffer grows |
| C# | `StreamReader.ReadLine()` | `TcpClient.ReceiveTimeout` | check `line.Length` after reading |

Read the right-hand column carefully: in Python, Go, Java, Rust and C# the buffered reader will happily accumulate a gigabyte looking for a newline, and your length check only fires *after* the line arrived. The check still belongs in the code — it converts an unbounded allocation into a bounded one only if you also stop reading, which the examples do by hanging up — but the honest version is: **the cap protects your memory only as far as your reader's own buffering does**. Go's `bufio.Scanner` is the one exception here that enforces a maximum token size while reading (default 64 KiB, adjustable with `Scanner.Buffer`), at the cost of also stripping the delimiter and, by default, a trailing carriage return.

Connection caps live in the accept loop in every language — a counter or semaphore checked before you spawn the handler: a `threading.BoundedSemaphore` in Python, a buffered channel used as a semaphore in Go, a `Semaphore` in Java, an `Arc<Mutex<usize>>` counter in Rust, a `SemaphoreSlim` in C#, a plain count in C. The examples serve a single connection, so the cap is described here rather than exercised; the timeout and the length check *are* in the example code, though only the framing is triggered by the test data.

## Terms used in this lesson

1. **Byte stream**: This is data with no built-in boundaries. Transmission Control Protocol (TCP) delivers the bytes complete and in order, in whatever pieces the network chooses.
2. **Chunk**: This is the piece of bytes one read returns. Its size has nothing to do with your messages, and may cut a message in half or glue two together.
3. **Framing**: This is the rule for where one message ends: a delimiter byte (here `\n`, the newline) or a length written in front of each message.
4. **Buffered reader**: This is a reader that keeps the unfinished end of the stream itself and hands you whole lines — the main lesson's `LineBuffer`, built into the standard library.
5. **Idle timeout**: This is a limit on how long a connection may stay silent before you hang up. The names differ (`settimeout`, `SetReadDeadline`, `setSoTimeout`, `set_read_timeout`, `SO_RCVTIMEO`, `ReceiveTimeout`); the effect is the same.
6. **File descriptor**: This is the small integer the operating system gives each open socket or file. Each connection holds one, which is why connections are capped.
7. **TIME_WAIT**: This is the state the side that closes first stays in for a minute or two afterwards, so late packets cannot be mistaken for a new connection. Reusing connections, not opening one per call, is what keeps it harmless.

## 2. Python

`conn.makefile("rb")` wraps the socket in a buffered binary reader; iterating it yields one line at a time, however the chunks arrived — the stream is cut into pieces by `recv`, but `makefile` reassembles. The timeout is one call, `settimeout(30)` in seconds, after which a silent read raises `TimeoutError` (a subclass of `OSError`). The length cap is yours: the loop checks each decoded line and hangs up with `ERROR line too long`. `readline(limit)` exists too, but it returns *at most* `limit` bytes without saying whether the line ended, so checking the returned length is the clearer habit. The test client sends the two orders in one write and the third in two, with small sleeps, exactly as the main lesson breaks the naive server.

Save as `main.py`, run with `python3 main.py`:

```python
import socket
import threading
import time

PRICES = {"jollof": 1500, "suya": 2000, "puff": 300}
MAX_LINE = 1024


def answer(line: str) -> str:
    parts = line.strip().split(" ")
    if len(parts) != 3 or parts[0] != "ORDER":
        return "ERROR unknown command"
    if parts[1] not in PRICES:
        return "ERROR unknown dish"
    qty = int(parts[2])
    return f"OK {PRICES[parts[1]] * qty}" if qty >= 1 else "ERROR bad quantity"


def serve_one(listener: socket.socket) -> None:
    conn, _addr = listener.accept()
    with conn:
        conn.settimeout(30)  # an idle client is hung up on, not held for ever
        reader = conn.makefile("rb")  # buffered: hands you whole lines, however chunks arrive
        for raw in reader:
            line = raw.decode("utf-8").rstrip("\n")
            if len(line) > MAX_LINE:
                conn.sendall(b"ERROR line too long\n")
                return
            conn.sendall((answer(line) + "\n").encode("utf-8"))


def main() -> None:
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(5)
    port = listener.getsockname()[1]
    thread = threading.Thread(target=serve_one, args=(listener,), daemon=True)
    thread.start()

    replies = []
    with socket.create_connection(("127.0.0.1", port)) as client:
        client.sendall(b"ORDER jollof 2\nORDER suya 1\n")  # two orders, one write
        time.sleep(0.02)
        client.sendall(b"ORDER pu")  # one order, cut in half
        time.sleep(0.02)
        client.sendall(b"ff 4\n")
        reader = client.makefile("rb")
        for _ in range(3):
            replies.append(reader.readline().decode("utf-8").strip())
    thread.join(timeout=2)
    listener.close()

    assert replies == ["OK 3000", "OK 2000", "OK 1200"], replies
    for reply in replies:
        print(reply)
    print("ok: two orders in one write and one split order all answered")


if __name__ == "__main__":
    main()
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. The timeout and length-cap lines are in the server above; this run triggers the framing only, which is the part TCP can surprise you with at any speed.

## 3. Go

`bufio.NewReader(conn)` plus `ReadString('\n')` is the exact shape of the main lesson's buffer: the reader holds the unfinished end between calls. Two Go specifics matter. First, **the deadline is per read**: `SetReadDeadline` sets when the *next* read gives up, so idiomatic servers reset it inside the loop, as here — there is no "idle since last byte" setting on the connection itself. Second, `bufio.Scanner` is the tempting alternative, and its `Buffer` cap makes it the one reader here that enforces a maximum line length while scanning; the price is a fixed token-at-a-time API and a 64 KiB default ceiling you must raise deliberately. The example uses `Reader` because it shows the framing explicitly.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"bufio"
	"fmt"
	"io"
	"log"
	"net"
	"strconv"
	"strings"
	"time"
)

var prices = map[string]int{"jollof": 1500, "suya": 2000, "puff": 300}

const maxLine = 1024

func answer(line string) string {
	parts := strings.Fields(line)
	if len(parts) != 3 || parts[0] != "ORDER" {
		return "ERROR unknown command"
	}
	price, ok := prices[parts[1]]
	if !ok {
		return "ERROR unknown dish"
	}
	qty, err := strconv.Atoi(parts[2])
	if err != nil || qty < 1 {
		return "ERROR bad quantity"
	}
	return fmt.Sprintf("OK %d", price*qty)
}

func serveOne(listener net.Listener) {
	conn, err := listener.Accept()
	if err != nil {
		return
	}
	defer conn.Close()
	reader := bufio.NewReader(conn) // buffered: whole lines, however chunks arrive
	for {
		// An idle client is hung up on, not held for ever.
		conn.SetReadDeadline(time.Now().Add(30 * time.Second))
		line, err := reader.ReadString('\n')
		if len(line) > 0 {
			text := strings.TrimRight(line, "\n")
			if len(text) > maxLine {
				fmt.Fprint(conn, "ERROR line too long\n")
				return
			}
			if err == nil {
				fmt.Fprintf(conn, "%s\n", answer(text))
			}
		}
		if err != nil {
			return
		}
	}
}

func main() {
	listener, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		log.Fatal(err)
	}
	defer listener.Close()
	go serveOne(listener)

	conn, err := net.Dial("tcp", listener.Addr().String())
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	fmt.Fprint(conn, "ORDER jollof 2\nORDER suya 1\n") // two orders, one write
	time.Sleep(20 * time.Millisecond)
	fmt.Fprint(conn, "ORDER pu") // one order, cut in half
	time.Sleep(20 * time.Millisecond)
	fmt.Fprint(conn, "ff 4\n")

	reader := bufio.NewReader(conn)
	want := []string{"OK 3000", "OK 2000", "OK 1200"}
	for i, w := range want {
		line, err := reader.ReadString('\n')
		if err != nil && err != io.EOF {
			log.Fatal(err)
		}
		got := strings.TrimSpace(line)
		if got != w {
			log.Fatalf("reply %d = %q, want %q", i, got, w)
		}
		fmt.Println(got)
	}
	fmt.Println("ok: two orders in one write and one split order all answered")
}
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Verified here:** `go run main.go` — checked with Go 1.26. Note the `err == nil` guard before answering: a read that hits the deadline can still return the partial line it collected, and answering it would act on an unfinished order.

## 4. Java

`BufferedReader.readLine()` does the main lesson's whole buffer: it returns each line without its terminator (and strips a preceding carriage return, which the `\n`-only protocol here does not send, but HTTP's CRLF lines, in [[backend/02-networking-and-protocols/03-http-internals-1/index|HTTP Internals 1]], need). The timeout is `setSoTimeout` in milliseconds and surfaces as a `SocketTimeoutException`, caught with the other `IOException`s so one idle or vanished client cannot kill the listener. As the table says, `readLine()` has no length cap: the check after it, and the hang-up, are the protection this example gives you.

Save as `Tcp2.java`, run with `javac Tcp2.java && java Tcp2`:

```java
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.Map;

public final class Tcp2 {
    static final Map<String, Integer> PRICES = Map.of("jollof", 1500, "suya", 2000, "puff", 300);
    static final int MAX_LINE = 1024;

    static String answer(String line) {
        String[] parts = line.trim().split("\\s+");
        if (parts.length != 3 || !parts[0].equals("ORDER")) return "ERROR unknown command";
        Integer price = PRICES.get(parts[1]);
        if (price == null) return "ERROR unknown dish";
        int qty;
        try {
            qty = Integer.parseInt(parts[2]);
        } catch (NumberFormatException e) {
            return "ERROR bad quantity";
        }
        return qty < 1 ? "ERROR bad quantity" : "OK " + price * qty;
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket listener = new ServerSocket(0, 5, InetAddress.getLoopbackAddress())) {
            int port = listener.getLocalPort();
            Thread server = new Thread(() -> serveOne(listener));
            server.start();

            try (Socket client = new Socket(InetAddress.getLoopbackAddress(), port);
                 var out = new BufferedWriter(new OutputStreamWriter(
                         client.getOutputStream(), StandardCharsets.UTF_8));
                 var in = new BufferedReader(new InputStreamReader(
                         client.getInputStream(), StandardCharsets.UTF_8))) {
                out.write("ORDER jollof 2\nORDER suya 1\n"); // two orders, one write
                out.flush();
                Thread.sleep(20);
                out.write("ORDER pu"); // one order, cut in half
                out.flush();
                Thread.sleep(20);
                out.write("ff 4\n");
                out.flush();

                String[] want = {"OK 3000", "OK 2000", "OK 1200"};
                for (String expected : want) {
                    String got = in.readLine();
                    if (!expected.equals(got)) throw new AssertionError(got);
                    System.out.println(got);
                }
            }
            server.join();
            System.out.println("ok: two orders in one write and one split order all answered");
        }
    }

    static void serveOne(ServerSocket listener) {
        try (Socket conn = listener.accept()) {
            conn.setSoTimeout(30_000); // an idle client is hung up on, not held for ever
            // BufferedReader does the framing: whole lines, however chunks arrive.
            var in = new BufferedReader(new InputStreamReader(
                    conn.getInputStream(), StandardCharsets.UTF_8));
            var out = new BufferedWriter(new OutputStreamWriter(
                    conn.getOutputStream(), StandardCharsets.UTF_8));
            String line;
            while ((line = in.readLine()) != null) {
                if (line.length() > MAX_LINE) {
                    out.write("ERROR line too long\n");
                    out.flush();
                    return;
                }
                out.write(answer(line) + "\n");
                out.flush();
            }
        } catch (IOException ignored) {
            // Timeout, reset or EOF: hang up quietly, keep listening.
        }
    }
}
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Verified here:** `javac Tcp2.java && java Tcp2` — checked with Java 21.0.13.

## 5. Rust

`BufReader::read_line(&mut line)` appends the next line — delimiter included, hence `trim_end_matches('\n')` — to a `String` you clear each round. It is the `LineBuffer` again, with one sharp edge the table flags: `read_line` has **no length limit**, so a client that never sends `\n` grows your `String` until you check it; the check and hang-up are in the loop below. The timeout is `set_read_timeout(Some(Duration::from_secs(30)))` on the stream, after which reads return an error of kind `WouldBlock` or `TimedOut`, and the match arm treats every error as hang-up time. Ownership shows up in the setup: the writer is `stream.try_clone()`, a second handle to the same socket, because the reader owns the original.

Save as `main.rs`, run with `rustc main.rs -o main && ./main`:

```rust
use std::io::{BufRead, BufReader, Write};
use std::net::TcpListener;
use std::thread;
use std::time::Duration;

const MAX_LINE: usize = 1024;

fn answer(line: &str) -> String {
    let prices = [("jollof", 1500), ("suya", 2000), ("puff", 300)];
    let parts: Vec<&str> = line.split_whitespace().collect();
    if parts.len() != 3 || parts[0] != "ORDER" {
        return "ERROR unknown command".to_string();
    }
    let Some(&(_, price)) = prices.iter().find(|&&(dish, _)| dish == parts[1]) else {
        return "ERROR unknown dish".to_string();
    };
    match parts[2].parse::<i64>() {
        Ok(qty) if qty >= 1 => format!("OK {}", price * qty),
        _ => "ERROR bad quantity".to_string(),
    }
}

fn serve_one(listener: TcpListener) {
    let Ok((stream, _addr)) = listener.accept() else {
        return;
    };
    let _ = stream.set_read_timeout(Some(Duration::from_secs(30)));
    let Ok(mut writer) = stream.try_clone() else {
        return;
    };
    // BufReader does the framing: whole lines, however the chunks arrived.
    let mut reader = BufReader::new(stream);
    let mut line = String::new();
    loop {
        line.clear();
        match reader.read_line(&mut line) {
            Ok(0) | Err(_) => return, // EOF, timeout, or a reset: hang up quietly
            Ok(_) => {
                let text = line.trim_end_matches('\n');
                if text.len() > MAX_LINE {
                    let _ = writer.write_all(b"ERROR line too long\n");
                    return;
                }
                let _ = writeln!(writer, "{}", answer(text));
            }
        }
    }
}

fn main() {
    let listener = TcpListener::bind("127.0.0.1:0").expect("bind");
    let addr = listener.local_addr().expect("local addr");
    let server = thread::spawn(move || serve_one(listener));

    let mut client = std::net::TcpStream::connect(addr).expect("connect");
    client
        .write_all(b"ORDER jollof 2\nORDER suya 1\n") // two orders, one write
        .expect("write");
    thread::sleep(Duration::from_millis(20));
    client.write_all(b"ORDER pu").expect("write"); // one order, cut in half
    thread::sleep(Duration::from_millis(20));
    client.write_all(b"ff 4\n").expect("write");

    let mut reader = BufReader::new(client);
    let want = ["OK 3000", "OK 2000", "OK 1200"];
    for expected in want {
        let mut line = String::new();
        reader.read_line(&mut line).expect("read reply");
        let got = line.trim().to_string();
        assert_eq!(got, expected);
        println!("{got}");
    }
    drop(reader);
    let _ = server.join();
    println!("ok: two orders in one write and one split order all answered");
}
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0.

## 6. C

No reader is coming to save you: the buffer below *is* the main lesson's `LineBuffer`, written with `strchr` to find each newline, `memmove` to keep the unfinished end, and a length check that fires while the unfinished end is still small — the one implementation here where the cap genuinely bounds memory. The idle timeout is the `SO_RCVTIMEO` socket option, after which `recv` returns `-1` with `errno` set to `EAGAIN` or `EWOULDBLOCK`, and the code sends `ERROR idle too long`. Everything is sized by hand (a 4096-byte buffer, a 512-byte chunk), which is both the danger and the point: in C you choose the numbers, and the compiler checks none of them.

Save as `main.c`, compile and run with `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main`:

```c
#include <arpa/inet.h>
#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
#include <unistd.h>

static const struct { const char *dish; int price; } PRICES[] = {
    {"jollof", 1500}, {"suya", 2000}, {"puff", 300}
};
#define MAX_LINE 1024

static void answer(const char *line, char *out, size_t out_size) {
    char command[16], dish[16];
    int qty;
    if (sscanf(line, "%15s %15s %d", command, dish, &qty) != 3 || strcmp(command, "ORDER") != 0) {
        snprintf(out, out_size, "ERROR unknown command");
        return;
    }
    for (size_t i = 0; i < sizeof PRICES / sizeof PRICES[0]; i++) {
        if (strcmp(dish, PRICES[i].dish) == 0) {
            if (qty < 1) snprintf(out, out_size, "ERROR bad quantity");
            else snprintf(out, out_size, "OK %d", PRICES[i].price * qty);
            return;
        }
    }
    snprintf(out, out_size, "ERROR unknown dish");
}

static void send_line(int conn, const char *text) {
    char buf[128];
    snprintf(buf, sizeof buf, "%s\n", text);
    send(conn, buf, strlen(buf), 0);
}

/* Framing by hand: keep whatever has no newline yet, hand out complete
 * lines, and refuse a line with no newline after MAX_LINE bytes. */
static void *serve_one(void *arg) {
    int listener = *(int *)arg;
    int conn = accept(listener, NULL, NULL);
    if (conn < 0) return NULL;

    struct timeval idle = {.tv_sec = 30}; /* an idle client is hung up on */
    setsockopt(conn, SOL_SOCKET, SO_RCVTIMEO, &idle, sizeof idle);

    char buffer[4096] = {0};
    size_t length = 0;
    char chunk[512];
    for (;;) {
        ssize_t n = recv(conn, chunk, sizeof chunk, 0);
        if (n == 0) break; /* EOF */
        if (n < 0) {
            if (errno == EAGAIN || errno == EWOULDBLOCK) send_line(conn, "ERROR idle too long");
            break;
        }
        memcpy(buffer + length, chunk, (size_t)n);
        length += (size_t)n;
        buffer[length] = '\0';

        char *newline;
        while ((newline = strchr(buffer, '\n')) != NULL) {
            *newline = '\0';
            char out[64];
            answer(buffer, out, sizeof out);
            send_line(conn, out);
            memmove(buffer, newline + 1, length - (size_t)(newline + 1 - buffer));
            length -= (size_t)(newline + 1 - buffer);
            buffer[length] = '\0';
        }
        if (length > MAX_LINE) {
            send_line(conn, "ERROR line too long");
            break;
        }
    }
    close(conn);
    return NULL;
}

int main(void) {
    int listener = socket(AF_INET, SOCK_STREAM, 0);
    if (listener < 0) { perror("socket"); return 1; }
    int yes = 1;
    setsockopt(listener, SOL_SOCKET, SO_REUSEADDR, &yes, sizeof yes);

    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = 0;
    if (bind(listener, (struct sockaddr *)&addr, sizeof addr) < 0) { perror("bind"); return 1; }
    if (listen(listener, 5) < 0) { perror("listen"); return 1; }
    socklen_t len = sizeof addr;
    getsockname(listener, (struct sockaddr *)&addr, &len);
    int port = ntohs(addr.sin_port);

    pthread_t server;
    if (pthread_create(&server, NULL, serve_one, &listener) != 0) { perror("pthread_create"); return 1; }

    int client = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in target = {0};
    target.sin_family = AF_INET;
    target.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    target.sin_port = htons((unsigned short)port);
    if (connect(client, (struct sockaddr *)&target, sizeof target) < 0) { perror("connect"); return 1; }

    const char *first = "ORDER jollof 2\nORDER suya 1\n"; /* two orders, one write */
    send(client, first, strlen(first), 0);
    struct timespec pause20 = {.tv_sec = 0, .tv_nsec = 20000000};
    nanosleep(&pause20, NULL);
    send(client, "ORDER pu", 8, 0); /* one order, cut in half */
    nanosleep(&pause20, NULL);
    send(client, "ff 4\n", 5, 0);
    shutdown(client, SHUT_WR);

    char got[4096] = {0};
    size_t got_len = 0;
    char chunk[512];
    ssize_t n;
    while ((n = recv(client, chunk, sizeof chunk, 0)) > 0) {
        memcpy(got + got_len, chunk, (size_t)n);
        got_len += (size_t)n;
        got[got_len] = '\0';
    }
    close(client);
    pthread_join(server, NULL);
    close(listener);

    const char *want = "OK 3000\nOK 2000\nOK 1200\n";
    if (strcmp(got, want) != 0) { fprintf(stderr, "reply = %s", got); return 1; }
    fputs(got, stdout);
    puts("ok: two orders in one write and one split order all answered");
    return 0;
}
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Verified here:** `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main` — checked with GCC 16.2.1. `nanosleep` (from `<time.h>`) is the portable pause between the client's split writes; `usleep` is no longer declared under a strict `-std=c17` on this system.

## 7. C#

`StreamReader.ReadLine()` is the framing reader, stripping `\n` or `\r\n`; `ReceiveTimeout` (milliseconds) is the idle timeout, surfacing as an `IOException` when a read times out. Two C# habits are visible in the example: `AutoFlush = true` on the writer, without which replies sit in the writer's buffer while the client waits for them; and one `StreamReader` and one `StreamWriter` over the same stream, used alternately — the reader's internal buffer is exactly the main lesson's leftover, which is why reading and writing must not each open their own reader. The length check is yours, as in Java.

Save as `Program.cs` (any modern .NET project: `dotnet new console`, replace its `Program.cs`, then `dotnet run`):

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Threading;

static class Program
{
    static readonly Dictionary<string, int> Prices = new()
    {
        ["jollof"] = 1500,
        ["suya"] = 2000,
        ["puff"] = 300,
    };

    const int MaxLine = 1024;

    static string Answer(string line)
    {
        string[] parts = line.Trim().Split(' ');
        if (parts.Length != 3 || parts[0] != "ORDER") return "ERROR unknown command";
        if (!Prices.TryGetValue(parts[1], out int price)) return "ERROR unknown dish";
        if (!int.TryParse(parts[2], out int qty) || qty < 1) return "ERROR bad quantity";
        return $"OK {price * qty}";
    }

    static void ServeOne(TcpListener listener)
    {
        try
        {
            using TcpClient conn = listener.AcceptTcpClient();
            conn.ReceiveTimeout = 30_000; // an idle client is hung up on, not held for ever
            NetworkStream stream = conn.GetStream();
            // StreamReader does the framing: whole lines, however chunks arrive.
            using var reader = new StreamReader(stream, Encoding.UTF8);
            var writer = new StreamWriter(stream, Encoding.UTF8) { AutoFlush = true };
            string? line;
            while ((line = reader.ReadLine()) != null)
            {
                if (line.Length > MaxLine)
                {
                    writer.Write("ERROR line too long\n");
                    return;
                }
                writer.Write(Answer(line) + "\n");
            }
        }
        catch (IOException)
        {
            // Timeout, reset or EOF: hang up quietly, keep listening.
        }
    }

    static void Main()
    {
        var listener = new TcpListener(IPAddress.Loopback, 0);
        listener.Start();
        try
        {
            int port = ((IPEndPoint)listener.LocalEndpoint).Port;
            var server = new Thread(() => ServeOne(listener));
            server.Start();

            using (var client = new TcpClient())
            {
                client.Connect(IPAddress.Loopback, port);
                NetworkStream stream = client.GetStream();
                var writer = new StreamWriter(stream, Encoding.UTF8) { AutoFlush = true };
                var reader = new StreamReader(stream, Encoding.UTF8);

                writer.Write("ORDER jollof 2\nORDER suya 1\n"); // two orders, one write
                Thread.Sleep(20);
                writer.Write("ORDER pu"); // one order, cut in half
                Thread.Sleep(20);
                writer.Write("ff 4\n");

                string[] want = { "OK 3000", "OK 2000", "OK 1200" };
                foreach (string expected in want)
                {
                    string? got = reader.ReadLine();
                    if (got != expected) throw new Exception($"reply = {got}");
                    Console.WriteLine(got);
                }
            } // closing the client is the server loop's EOF
            server.Join();
            Console.WriteLine("ok: two orders in one write and one split order all answered");
        }
        finally
        {
            listener.Stop();
        }
    }
}
```

```text
OK 3000
OK 2000
OK 1200
ok: two orders in one write and one split order all answered
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. Its Java and Python twins above produce exactly those four lines. One deliberate detail: the client is closed (its `using` block ends) *before* the test joins the server thread, because the server's read loop is waiting for that client's EOF — close first, then join, in every language.

## Check your understanding

1. A client sends two orders in one write. What does `readLine` (or its equivalent) hand your loop, and in how many iterations?
2. A client sends 100 KB with no newline. In Go with `bufio.Reader`, in Java, and in C as written here, when does the length protection fire, and what has already been spent by then?
3. Why is Go's deadline set inside the read loop rather than once before it?
4. What does the idle timeout protect that the length cap does not?
5. A service opens a fresh connection for each of 5,000 calls a second and closes it immediately. Weeks later calls start failing. What ran out?

<details>
<summary>Answers — after your attempt</summary>

1. Two lines, in two iterations. The buffered reader holds the second order as its leftover after the first `readLine` returns; only the *chunks* were ever glued, never the lines.
2. In Go and Java, after the line finally arrives (or the connection dies): the reader has buffered all 100 KB looking for the newline, and your check only then refuses it. In the C version the check runs while the unfinished end is still in the buffer, so memory stays near the cap. Go's `bufio.Scanner` with `Buffer` set is the other bounded option.
3. `SetReadDeadline` governs the next read. A client who sends one line every 20 seconds is never idle for 30 seconds at a stretch, but a deadline set once at connection start would hang them up mid-conversation anyway.
4. Connections and their file descriptors. The length cap bounds what one client can make you hold; the timeout bounds how long a silent client can hold a slot at all (the Slowloris attack from the main lesson).
5. Local ports, held by connections in TIME_WAIT. At 5,000 a second the roughly 28,000 ephemeral ports are exhausted within a minute of closings; reusing pooled connections is the cure.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild the framed server from memory, feeding it the same three writes (two orders at once, one order in two pieces). Then, in two more runs, send a 5,000-byte line with no newline and a connection that sends nothing at all. Note whether your reader refused the long line *during* or *after* reading it, and how long the idle client was kept.

**Done when:** the three writes answer correctly, the over-long line gets your error (or you can state exactly when your reader would have spent the memory), and the silent connection is hung up by your timeout.

## Before moving on

You can frame a byte stream with your language's reader and say which guard — cap or timeout — each line of your server is really providing.

**Recap.** TCP gives you bytes in order and nothing else; the newline, the cap and the timeout are all decisions above it. Buffered readers in Python, Go, Java, Rust and C# do the buffering, but only Go's `Scanner` (with its buffer set) and hand-written C bound the memory while reading. Timeouts are per-read everywhere, under six different names.

**Next.** Back to the course: [[backend/02-networking-and-protocols/03-http-internals-1/index|HTTP Internals 1: the message on the wire]] — and its companion in other languages is [[backend/02-networking-and-protocols/03-http-internals-1/in-other-languages|HTTP Internals 1 in Other Languages]], written.

## Related
- [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2]] — the main lesson
- [[backend/02-networking-and-protocols/03-http-internals-1/in-other-languages|HTTP Internals 1 in Other Languages]] — the same framing, with HTTP's two framing rules
- [[networking/07-tcp-reliability-and-flow-control|Networking: TCP Reliability and Flow Control]] — how TCP resends and paces bytes
- [[networking/06-tcp-connection-lifecycle|Networking: TCP Connection Lifecycle]] — TIME_WAIT and closing in depth
